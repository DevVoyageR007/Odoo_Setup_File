/** @odoo-module **/

import { Component, onWillStart, useState } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";
import { user } from "@web/core/user";

/**
 * UniERP AI Assistant — systray icon at the FAR LEFT of the systray
 * group (before the messaging/notification icons and Activities). The
 * navbar renders registry entries in REVERSED sequence order (higher
 * sequence = further left; web.user_menu avatar is sequence 0 and ends
 * up far right), so a high sequence pins us first.
 *
 * Talks to the module's own /ai/chat JSON-RPC endpoint (auth="user" —
 * the backend session is the auth), which routes through the
 * deterministic tool router → qwen. Answers can take 15-60 s on CPU,
 * so the panel shows a typing indicator and disables the input while
 * a request is in flight.
 *
 * NOTE: the module-level rpc() from @web/core/network/rpc — neither
 * useService("rpc") nor this.env.services.rpc work in bare systray
 * registry items (they crashed the whole navbar); this import is the
 * framework's designed escape hatch.
 *
 * Visibility is permission-gated (same hr_attendance recipe): the
 * component renders NOTHING unless the user has
 * usl_chatbot.group_usl_chatbot_user (assigned per user in
 * Settings → Users). user.hasGroup is async and cached; it must run
 * inside onWillStart — a top-level await would break the minified
 * bundle, and a bare (un-awaited) Promise in t-if is always truthy.
 * The endpoints re-check the group server-side; this only hides the
 * icon.
 */

export class AiChatMenu extends Component {
    static template = "usl_chatbot.AiChatMenu";
    static props = {};

    setup() {
        this.state = useState({
            canUse: false,         // group check resolves before first render
            open: false,
            messages: [],          // {role: 'user'|'assistant', content}
            busy: false,
            draft: "",
            conversationId: null,
            error: null,
        });
        this._warmed = false;
        onWillStart(async () => {
            this.state.canUse = await user.hasGroup(
                "usl_chatbot.group_usl_chatbot_user");
        });
        this.checkStatus();
        this._greet();
    }

    _greet() {
        this.state.messages = [{
            role: "assistant",
            content: "👋 Hello! How can I help you today?\n\nAsk me anything about your projects & tasks, attendance, leave, payslip, sales, invoices or how to use UniERP — in English, বাংলা or Banglish. Type freely; the buttons below are just examples.",
        }];
    }

    quickAsk(ev) {
        if (this.state.busy) return;
        this.state.draft = ev.currentTarget.textContent.trim();
        this.send();
    }

    async checkStatus() {
        try {
            const r = await rpc("/ai/status", {});
            const up = r && r.ollama === "up" && r.model_available !== false;
            const sub = document.querySelector(
                ".o_ai_chat_panel .o_ai_chat_sub");
            if (sub) {
                sub.classList.toggle("off", !up);
                const txt = sub.querySelector(".o_ai_chat_text");
                if (txt) txt.textContent = up ? "Online" : "Offline";
            }
        } catch (e) { /* panel not open yet — next open retries */ }
    }

    toggle() {
        this.state.open = !this.state.open;
        if (this.state.open) {
            this.checkStatus();
            if (!this._warmed) {
                // prime the model + prompt cache; never awaited, never fatal
                this._warmed = true;
                rpc("/ai/warmup", {}).catch(() => {});
            }
            setTimeout(() => {
                const el = document.querySelector(
                    ".o_ai_chat_panel .o_ai_chat_input input");
                if (el) el.focus();
            }, 50);
        }
    }

    async send() {
        const text = (this.state.draft || "").trim();
        if (!text || this.state.busy) return;
        this.state.messages.push({ role: "user", content: text });
        this.state.draft = "";
        this.state.busy = true;
        this.state.error = null;
        this._scroll();
        try {
            const res = await rpc("/ai/chat", {
                message: text,
                conversation_id: this.state.conversationId,
            });
            if (res && res.answer) {
                this.state.conversationId = res.conversation_id || null;
                this.state.messages.push({
                    role: "assistant",
                    content: res.answer,
                });
            } else {
                this.state.error = (res && res.error)
                    || "The assistant could not answer.";
            }
        } catch (e) {
            this.state.error = "The assistant is temporarily unavailable.";
        } finally {
            this.state.busy = false;
            this._scroll();
        }
    }

    onKeydown(ev) {
        if (ev.key === "Enter" && !ev.shiftKey) {
            ev.preventDefault();
            this.send();
        }
    }

    clear() {
        this.state.conversationId = null;
        this._greet();
    }


    _scroll() {
        setTimeout(() => {
            const body = document.querySelector(
                ".o_ai_chat_panel .o_ai_chat_body");
            if (body) body.scrollTop = body.scrollHeight;
        }, 30);
    }
}

registry
    .category("systray")
    .add("usl_chatbot.AiChatMenu", { Component: AiChatMenu }, { sequence: 5000 });
