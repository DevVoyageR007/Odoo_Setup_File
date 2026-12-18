# Part of UniSoft. See LICENSE file for full copyright and licensing details.
"""Executor of the dynamic query layer (see ai_query_spec.py).

Takes a VALIDATED Query (whitelisted dataset/fields/ops only) and runs it
with plain ORM `search` / `search_count` AS THE CALLING USER:
  * no elevated privileges (sudo), no create/write/unlink, no raw SQL, no raw domains from the
    LLM — the domain is built here from typed, coerced values;
  * access rights + record rules decide what is returned; an AccessError
    propagates to the orchestrator's safe-message handler;
  * every list is capped (FULL_ROWS) and every aggregate reads at most
    AGG_LIMIT records.
"""
import logging
from collections import OrderedDict

from odoo import api, fields, models

from . import ai_query_spec as S
from .ai_tools import _local_day_bounds, _user_tz

import pytz

_logger = logging.getLogger(__name__)

DEFAULT_ROWS = 15
FULL_ROWS = 100       # "all" is capped: a chat bubble is not an export tool
AGG_LIMIT = 5000
_CMP_OP = {"is": "=", "not": "!=", "gt": ">", "ge": ">=", "lt": "<", "le": "<="}
_FLIP = {"gt": "lt", "ge": "le", "lt": "gt", "le": "ge"}
_EMPTY_WORDS = {"none", "empty", "blank", "open", "null", "unset"}


class AiQuery(models.AbstractModel):
    _name = "usl_chatbot.ai_query"
    _description = "Safe declarative read-only queries for the AI assistant"

    # ── availability (version/module tolerant) ─────────────────────────
    @api.model
    def _dataset(self, name):
        """(Model, definition, usable_field_map) or (None, None, None) when
        the model/fields are not present in this database."""
        d = S.DATASETS.get(name)
        if not d or d["model"] not in self.env:
            return None, None, None
        Model = self.env[d["model"]]
        flds = Model._fields
        for dom in d["base"]:
            if dom[0] not in flds:
                return None, None, None
        usable = OrderedDict(
            (f.name, f) for f in d["fields"]
            if f.path.split(".")[0] in flds)
        if not usable:
            return None, None, None
        return Model, d, usable

    @api.model
    def available_datasets(self):
        return [n for n in S.DATASET_NAMES if self._dataset(n)[0] is not None]

    # ── value coercion ─────────────────────────────────────────────────
    @api.model
    def _selection(self, Model, f):
        root = f.path.split(".")[0]
        fld = Model._fields[root]
        try:
            return list(fld._description_selection(self.env))
        except Exception:  # noqa: BLE001
            sel = fld.selection
            return list(sel) if isinstance(sel, (list, tuple)) else []

    @api.model
    def _term(self, ds_name, d, Model, f, flt):
        """filter → list of domain terms, or (None, reason)."""
        cmp_, val = flt["cmp"], flt["value"]
        path, t = f.path, f.type
        if t in S.TEXT_TYPES:
            if cmp_ == "not":
                return [(path, "not ilike", val)], None
            return [(path, "ilike", val)], None
        if t == "sel":
            syn = S.SEL_SYNONYMS.get((ds_name, f.name), {})
            key = val.strip().lower().replace(" ", "_")
            if key in syn:
                op, keys = syn[key]
                if cmp_ == "not":
                    op = "in" if op == "not in" else "not in"
                return [(path, op, keys)], None
            options = self._selection(Model, f)
            wanted = {w.strip().lower().replace(" ", "_")
                      for w in val.split(",")}
            keys = [k for k, lab in options
                    if str(k).lower() in wanted
                    or str(lab).lower().replace(" ", "_") in wanted
                    or any(w and w in str(lab).lower() for w in wanted)]
            if not keys:
                return None, "no such value (" + ", ".join(
                    str(lab) for _, lab in options[:8]) + ")"
            return [(path, "not in" if cmp_ == "not" else "in", keys)], None
        if t in S.NUM_TYPES:
            num = S.parse_number(val)
            if num is None:
                return None, "not a number"
            if ds_name == "bill" and f.name in d.get("money", ()):
                num = -num          # *_signed amounts are negative on bills
                cmp_ = _FLIP.get(cmp_, cmp_)
            return [(path, _CMP_OP.get(cmp_, "="), num)], None
        if t == "bool":
            return [(path, "=", S.parse_bool(val))], None
        if t in S.DATE_TYPES:
            if val.strip().lower() in _EMPTY_WORDS:
                return [(path, "=" if cmp_ != "not" else "!=", False)], None
            today = _local_day_bounds(self.env)[2]
            rng = S.resolve_date_token(val, today)
            if not rng:
                return None, "not a date"
            s, e = rng
            if t == "dt":
                s_v = _local_day_bounds(self.env, s)[0]
                e_v = _local_day_bounds(self.env, e)[0]
            else:
                s_v, e_v = s.isoformat(), e.isoformat()
            if cmp_ in ("is", "in"):
                return [(path, ">=", s_v), (path, "<", e_v)], None
            if cmp_ == "not":
                return ["|", (path, "<", s_v), (path, ">=", e_v)], None
            if cmp_ == "gt":
                return [(path, ">=", e_v)], None
            if cmp_ == "ge":
                return [(path, ">=", s_v)], None
            if cmp_ == "lt":
                return [(path, "<", s_v)], None
            if cmp_ == "le":
                return [(path, "<", e_v)], None
        return None, "unsupported"

    # ── cell formatting ─────────────────────────────────────────────────
    @api.model
    def _value(self, rec, f):
        val = rec
        for part in f.path.split("."):
            val = val[part] if val else val
            if val is False:
                break
        return val

    @api.model
    def _cell(self, rec, f, Model, sel_cache):
        val = self._value(rec, f)
        t = f.type
        if t == "m2o":
            return val.display_name if val else ""
        if t == "m2m":
            names = val.mapped("display_name") if val else []
            return ", ".join(names[:3]) + ("…" if len(names) > 3 else "")
        if t == "sel":
            if f.name not in sel_cache:
                sel_cache[f.name] = dict(self._selection(Model, f))
            return str(sel_cache[f.name].get(val, val or ""))
        if t == "dt":
            if not val:
                return ""
            return pytz.utc.localize(val).astimezone(
                _user_tz(self.env)).strftime("%d %b %H:%M")
        if t == "date":
            return str(val) if val else ""
        if t == "float":
            return round(abs(val) if rec._name == "account.move" else (val or 0.0), 2)
        if t == "int":
            return val or 0
        if t == "bool":
            return "yes" if val else "no"
        return val or ""

    # ── run ─────────────────────────────────────────────────────────────
    @api.model
    def run(self, q, user_message=""):
        """q: ai_query_spec.Query. Returns a compact tool-result dict."""
        Model, d, usable = self._dataset(q.dataset)
        if Model is None:
            return {"tool": "query_data", "ok": False,
                    "error": "dataset_unavailable",
                    "scope": {"dataset": q.dataset}}
        ignored = list(q.ignored)
        domain = list(d["base"])
        if d["company_path"] and d["company_path"].split(".")[0] in Model._fields:
            domain.append((d["company_path"], "in", [self.env.company.id, False]))
        shown_filters = []
        used_fields = []
        for flt in q.filters:
            f = usable.get(flt["field"])
            if not f:
                ignored.append(f"{flt['field']} {flt['cmp']} {flt['value']}")
                continue
            terms, why = self._term(q.dataset, d, Model, f, flt)
            if terms is None:
                ignored.append(f"{flt['field']} {flt['cmp']} {flt['value']} ({why})")
                continue
            domain += terms
            shown_filters.append(S.describe_filter(flt, q.dataset))
            used_fields.append(f.name)

        scope = {"dataset": q.dataset, "company": self.env.company.name,
                 "filters": shown_filters}
        if ignored:
            scope["ignored"] = ignored
        cap = FULL_ROWS if q.limit == "all" else int(q.limit or DEFAULT_ROWS)
        out = {"tool": "query_data", "op": q.op, "scope": scope,
               "definition": f"{d['plural'][0]} ({d['model']}), as you may see them",
               "full": cap > DEFAULT_ROWS}

        total = Model.search_count(domain)

        if q.op == "count":
            out["counts"] = {"total": total}
            out["rows"] = []
            return out

        if q.op in ("sum", "group"):
            recs = Model.search(domain, limit=AGG_LIMIT)
            out["counts"] = {"total": total}
            if total > AGG_LIMIT:
                out["note"] = (f"aggregate computed over the first {AGG_LIMIT} "
                               f"of {total} records")
            sum_f = usable.get(q.sum_field) if q.sum_field else None
            if q.op == "sum":
                out["sum_field"] = q.sum_field
                out["counts"]["sum"] = round(self._sum(recs, d, q.dataset, sum_f), 2)
                out["rows"] = []
                return out
            gf = usable.get(q.group_by)
            if not gf:
                out["ok"] = False
                out["error"] = "bad_group"
                return out
            sel_cache = {}
            groups = OrderedDict()
            for r in recs:
                key = self._cell(r, gf, Model, sel_cache)
                if gf.type in S.DATE_TYPES and key:
                    key = str(self._value(r, gf))[:7]
                key = str(key) if key not in ("", None) else "—"
                g = groups.setdefault(key, [0, 0.0])
                g[0] += 1
                if sum_f:
                    g[1] += self._sum(r, d, q.dataset, sum_f)
            ordered = sorted(groups.items(), key=lambda kv: -kv[1][0])
            out["group_by"] = q.group_by
            out["sum_field"] = q.sum_field
            out["counts"]["groups"] = len(ordered)
            out["rows"] = [
                ({"group": k, "count": v[0], "sum": round(v[1], 2)} if sum_f
                 else {"group": k, "count": v[0]}) for k, v in ordered[:cap]]
            out["truncated"] = len(ordered) > cap
            return out

        # list
        order = d["order"]
        of = usable.get(q.order_by) if q.order_by else None
        if (of and "." not in of.path and of.type != "m2m"
                and Model._fields[of.path].store):
            order = f"{of.path} {q.direction or 'asc'}, id desc"
        recs = Model.search(domain, order=order, limit=cap + 1)
        cols = [c for c in d["default"] if c in usable]
        for c in used_fields:
            if c not in cols and len(cols) < 6:
                cols.append(c)
        sel_cache = {}
        out["columns"] = cols
        out["rows"] = [
            OrderedDict((c, self._cell(r, usable[c], Model, sel_cache))
                        for c in cols)
            for r in recs[:cap]]
        out["counts"] = {"total": total, "shown": len(out["rows"])}
        out["truncated"] = total > len(out["rows"])
        if (len(recs) == 1 and q.dataset in ("employee", "project")):
            rec = recs[0]
            out["entity"] = {"model": rec._name, "id": rec.id,
                             "name": rec.display_name,
                             "kind": rec._name.split(".")[-1]}
        return out

    @api.model
    def _sum(self, recs, d, ds_name, f):
        if not f:
            return 0.0
        money = f.name in d.get("money", ())
        total = 0.0
        for r in recs:
            v = self._value(r, f) or 0.0
            if ds_name == "sale_order" and f.name == "total":
                v = r.currency_id._convert(
                    v, self.env.company.currency_id,
                    r.company_id or self.env.company,
                    fields.Date.to_date(r.date_order) or fields.Date.today())
            total += abs(v) if money else v
        return total
