# Phase 10: Reviews, Ratings & Customer Engagement

**Project:** Smart Distribution FMCG E-Commerce Platform -- Bangladesh
**Stack:** Odoo 19 Community Edition (Backend) + Next.js 14 (Frontend)
**Duration:** Week 11 (5 days, 40 hours)
**Target Completion:** End of Week 11
**Locale:** Bangla (bn-BD) + English (en) | Mobile-First Design

---

## Phase Overview

### Objective

Build a comprehensive customer engagement ecosystem including product reviews and ratings with moderation, wishlist functionality, email marketing automation, abandoned cart recovery sequences, a customer engagement analytics dashboard, and a loyalty points program foundation -- all designed for the Bangladesh FMCG market with full Bangla language support and mobile-first responsive design.

### Key Deliverables

- [ ] Product review & rating data model with moderation workflow
- [ ] Review submission REST API with spam detection
- [ ] Review display UI on Product Detail Page (PDP)
- [ ] Review moderation admin panel in Odoo
- [ ] Aggregate ratings with product ranking and caching
- [ ] Wishlist feature with guest support and back-in-stock alerts
- [ ] Email marketing integration with double opt-in
- [ ] Abandoned cart recovery with multi-channel (email + SMS)
- [ ] Customer engagement analytics dashboard
- [ ] Loyalty points program with referral foundation

### Architecture Overview

```
+------------------+     +-----------------+     +------------------+
|   Next.js 14     |     |   Odoo 19 CE    |     |   External       |
|   Frontend       |<--->|   Backend API   |<--->|   Services       |
+------------------+     +-----------------+     +------------------+
| ReviewForm       |     | product.review  |     | Brevo API        |
| ReviewList       |     | product.wishlist|     | SSL Wireless SMS |
| WishlistPage     |     | newsletter.sub  |     | Redis DB1 Cache  |
| LoyaltyDashboard |     | loyalty.points  |     | Celery + Redis   |
| NewsletterPopup  |     | abandoned.cart  |     | PostgreSQL 16    |
+------------------+     +-----------------+     +------------------+
```

### Total Hours Breakdown

| Milestone | Topic | Hours |
|-----------|-------|-------|
| 10.1 | Product Review & Rating Data Model | 4h |
| 10.2 | Review Submission API | 3h |
| 10.3 | Review Display on Frontend (PDP) | 4h |
| 10.4 | Review Moderation Admin Panel (Odoo) | 3h |
| 10.5 | Aggregate Rating & Product Ranking | 3h |
| 10.6 | Wishlist Feature | 4h |
| 10.7 | Email Marketing Integration | 4h |
| 10.8 | Abandoned Cart Recovery | 5h |
| 10.9 | Customer Engagement Dashboard | 3h |
| 10.10 | Loyalty Points Program Foundation | 7h |
| **Total** | | **40h** |

---

## Prerequisites

### Before Starting This Phase

- [ ] Phase 4 completed (Frontend functional with PDP and PLP)
- [ ] Phase 5 completed (Orders processing with sale.order flow)
- [ ] Customer database established (res.partner records)
- [ ] Email SMTP configured (SPF/DKIM/DMARC verified)
- [ ] Brevo (Sendinblue) or Mailchimp account created with API key
- [ ] SSL Wireless SMS gateway account with approved Sender ID
- [ ] Redis server running (DB0 for sessions, DB1 for cache)
- [ ] Celery worker configured and running
- [ ] JWT authentication from Phase 3 operational

### Required Packages

```bash
# Python (Odoo side)
pip install redis==5.0.1 celery==5.3.6 brevo-python==1.0.0 Pillow==10.2.0

# Node.js (Next.js side)
npm install zustand@4.5.0 zod@3.22.4 react-star-ratings@2.3.0 @tanstack/react-query@5.17.0
npm install -D @types/react-star-ratings
```

---

## Milestones

---

### Milestone 10.1: Product Review & Rating Data Model

**Objective:** Create the `product.review` Odoo model with full review lifecycle support including ratings, moderation workflow, spam detection, verified purchase tracking, image attachments, and computed aggregate fields on `product.template`.

**Time Estimate:** 4 hours

**Tasks:**

**Task 1: Create product.review model (45 min)**

```python
# addons/sd_reviews/models/product_review.py
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError, UserError
from datetime import timedelta
import re
import logging

_logger = logging.getLogger(__name__)

SPAM_KEYWORDS = [
    'buy now', 'click here', 'free money', 'viagra', 'casino',
    'lottery', 'winner', 'congratulations', 'act now',
]


class ProductReview(models.Model):
    _name = 'product.review'
    _description = 'Product Review'
    _order = 'create_date desc'
    _rec_name = 'title'

    # --- Core Fields ---
    product_id = fields.Many2one(
        'product.template', string='Product',
        required=True, ondelete='cascade', index=True,
    )
    customer_id = fields.Many2one(
        'res.partner', string='Customer',
        required=True, ondelete='cascade', index=True,
    )
    rating = fields.Integer(
        string='Rating', required=True,
        help='Star rating from 1 to 5',
    )
    title = fields.Char(
        string='Review Title', required=True, size=100,
    )
    body = fields.Text(
        string='Review Body', required=True,
    )

    # --- Status & Moderation ---
    status = fields.Selection([
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ], string='Status', default='pending', required=True, index=True)
    moderated_by = fields.Many2one('res.users', string='Moderated By')
    moderated_date = fields.Datetime(string='Moderation Date')
    rejection_reason = fields.Text(string='Rejection Reason')

    # --- Verification ---
    verified_purchase = fields.Boolean(
        string='Verified Purchase',
        compute='_compute_verified_purchase', store=True,
    )
    order_id = fields.Many2one(
        'sale.order', string='Related Order',
        help='Order that verifies this purchase',
    )

    # --- Media ---
    image_ids = fields.Many2many(
        'ir.attachment', 'review_attachment_rel',
        'review_id', 'attachment_id',
        string='Review Images',
    )

    # --- Engagement ---
    helpful_count = fields.Integer(string='Helpful Votes', default=0)
    reported = fields.Boolean(string='Flagged/Reported', default=False)
    report_reason = fields.Text(string='Report Reason')

    # --- Timestamps ---
    created_date = fields.Datetime(
        string='Created Date', default=fields.Datetime.now,
        readonly=True, index=True,
    )

    # --- SQL Constraints ---
    _sql_constraints = [
        (
            'unique_customer_product',
            'UNIQUE(customer_id, product_id)',
            'A customer can only submit one review per product.',
        ),
        (
            'rating_range_check',
            'CHECK(rating >= 1 AND rating <= 5)',
            'Rating must be between 1 and 5.',
        ),
    ]
```

**Task 2: Implement verified purchase computation (20 min)**

```python
    # Inside ProductReview class (continued)

    @api.depends('customer_id', 'product_id')
    def _compute_verified_purchase(self):
        """Check if customer purchased this product within last 90 days."""
        for review in self:
            if not review.customer_id or not review.product_id:
                review.verified_purchase = False
                continue

            cutoff = fields.Datetime.now() - timedelta(days=90)
            order_line = self.env['sale.order.line'].sudo().search([
                ('order_id.partner_id', '=', review.customer_id.id),
                ('product_id.product_tmpl_id', '=', review.product_id.id),
                ('order_id.state', 'in', ['sale', 'done']),
                ('order_id.date_order', '>=', cutoff),
            ], limit=1)

            review.verified_purchase = bool(order_line)
            if order_line:
                review.order_id = order_line.order_id.id
```

**Task 3: Add review body validation and spam detection (30 min)**

```python
    # Inside ProductReview class (continued)

    @api.constrains('body')
    def _check_body_length(self):
        for review in self:
            body_stripped = (review.body or '').strip()
            if len(body_stripped) < 20:
                raise ValidationError(
                    _('Review body must be at least 20 characters long.')
                )
            if len(body_stripped) > 1000:
                raise ValidationError(
                    _('Review body cannot exceed 1000 characters.')
                )

    @api.constrains('title')
    def _check_title_length(self):
        for review in self:
            title_stripped = (review.title or '').strip()
            if len(title_stripped) < 5:
                raise ValidationError(
                    _('Review title must be at least 5 characters long.')
                )

    def _check_spam(self):
        """Check review for spam indicators. Returns True if spam detected."""
        self.ensure_one()
        text = f"{self.title} {self.body}".lower()

        # Keyword blacklist check
        for keyword in SPAM_KEYWORDS:
            if keyword in text:
                _logger.warning(
                    'Spam keyword "%s" detected in review %s',
                    keyword, self.id,
                )
                return True

        # URL pattern check
        url_pattern = r'https?://\S+'
        if len(re.findall(url_pattern, text)) > 1:
            return True

        return False

    def _check_rate_limit(self):
        """Max 5 reviews per customer per day."""
        self.ensure_one()
        today_start = fields.Datetime.now().replace(
            hour=0, minute=0, second=0, microsecond=0
        )
        count = self.search_count([
            ('customer_id', '=', self.customer_id.id),
            ('created_date', '>=', today_start),
        ])
        if count >= 5:
            raise UserError(
                _('You can submit a maximum of 5 reviews per day.')
            )
```

**Task 4: Implement moderation workflow actions (25 min)**

```python
    # Inside ProductReview class (continued)

    @api.model_create_multi
    def create(self, vals_list):
        reviews = super().create(vals_list)
        for review in reviews:
            review._check_rate_limit()

            # Auto-approve if verified purchase, rating >= 3, no spam
            if (review.verified_purchase
                    and review.rating >= 3
                    and not review._check_spam()):
                review.sudo().write({
                    'status': 'approved',
                    'moderated_by': self.env.ref('base.user_root').id,
                    'moderated_date': fields.Datetime.now(),
                })
                review.product_id._compute_rating_fields()
            else:
                review._send_moderation_notification()

        return reviews

    def action_approve(self):
        """Approve selected reviews."""
        for review in self:
            review.write({
                'status': 'approved',
                'moderated_by': self.env.user.id,
                'moderated_date': fields.Datetime.now(),
            })
            review.product_id._compute_rating_fields()
        return True

    def action_reject(self):
        """Reject selected reviews -- opens wizard for reason."""
        return {
            'type': 'ir.actions.act_window',
            'name': _('Rejection Reason'),
            'res_model': 'review.reject.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {'active_ids': self.ids},
        }

    def _send_moderation_notification(self):
        """Email the moderator group about a new pending review."""
        template = self.env.ref(
            'sd_reviews.email_template_review_moderation',
            raise_if_not_found=False,
        )
        if template:
            template.send_mail(self.id, force_send=False)
```

**Task 5: Add computed aggregate fields on product.template (30 min)**

```python
# addons/sd_reviews/models/product_template.py
from odoo import models, fields, api


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    review_ids = fields.One2many(
        'product.review', 'product_id', string='Reviews',
    )
    rating_avg = fields.Float(
        string='Average Rating',
        compute='_compute_rating_fields', store=True,
        digits=(3, 2),
    )
    review_count = fields.Integer(
        string='Review Count',
        compute='_compute_rating_fields', store=True,
    )
    rating_1 = fields.Integer(
        string='1 Star Count',
        compute='_compute_rating_fields', store=True,
    )
    rating_2 = fields.Integer(
        string='2 Star Count',
        compute='_compute_rating_fields', store=True,
    )
    rating_3 = fields.Integer(
        string='3 Star Count',
        compute='_compute_rating_fields', store=True,
    )
    rating_4 = fields.Integer(
        string='4 Star Count',
        compute='_compute_rating_fields', store=True,
    )
    rating_5 = fields.Integer(
        string='5 Star Count',
        compute='_compute_rating_fields', store=True,
    )

    @api.depends(
        'review_ids.rating',
        'review_ids.status',
    )
    def _compute_rating_fields(self):
        for product in self:
            approved = product.review_ids.filtered(
                lambda r: r.status == 'approved'
            )
            product.review_count = len(approved)
            if approved:
                ratings = approved.mapped('rating')
                product.rating_avg = sum(ratings) / len(ratings)
                for star in range(1, 6):
                    setattr(
                        product,
                        f'rating_{star}',
                        len([r for r in ratings if r == star]),
                    )
            else:
                product.rating_avg = 0.0
                for star in range(1, 6):
                    setattr(product, f'rating_{star}', 0)
```

**Task 6: Create review image attachment support (20 min)**

```python
# addons/sd_reviews/models/review_image.py
from odoo import models, api, _
from odoo.exceptions import ValidationError

MAX_IMAGES_PER_REVIEW = 3
MAX_IMAGE_SIZE_BYTES = 5 * 1024 * 1024  # 5 MB


class IrAttachment(models.Model):
    _inherit = 'ir.attachment'

    @api.constrains('file_size')
    def _check_review_image_size(self):
        for attachment in self:
            # Only validate attachments linked to reviews
            review_link = self.env['product.review'].search([
                ('image_ids', 'in', attachment.id),
            ], limit=1)
            if review_link and attachment.file_size > MAX_IMAGE_SIZE_BYTES:
                raise ValidationError(
                    _('Review image must be smaller than 5 MB.')
                )


class ProductReviewImageCheck(models.Model):
    _inherit = 'product.review'

    @api.constrains('image_ids')
    def _check_max_images(self):
        for review in self:
            if len(review.image_ids) > MAX_IMAGES_PER_REVIEW:
                raise ValidationError(
                    _('Maximum %d images allowed per review.')
                    % MAX_IMAGES_PER_REVIEW
                )
```

**Task 7: Add database indexes for performance (15 min)**

```python
# addons/sd_reviews/__init__.py
from . import models

# addons/sd_reviews/models/__init__.py
from . import product_review
from . import product_template
from . import review_image
```

```xml
<!-- addons/sd_reviews/data/review_indexes.xml -->
<odoo>
    <!-- Run via post_init_hook or manually -->
    <function model="ir.actions.server" name="create">
        <value eval="{
            'name': 'Create Review Indexes',
            'model_id': ref('model_product_review'),
            'state': 'code',
            'code': '''
env.cr.execute(\"\"\"
    CREATE INDEX IF NOT EXISTS idx_product_review_product_status
    ON product_review (product_id, status);

    CREATE INDEX IF NOT EXISTS idx_product_review_customer
    ON product_review (customer_id);

    CREATE INDEX IF NOT EXISTS idx_product_review_created
    ON product_review (created_date DESC);

    CREATE INDEX IF NOT EXISTS idx_product_review_rating
    ON product_review (rating);
\"\"\")
            ''',
        }"/>
    </function>
</odoo>
```

**Task 8: Create module manifest (15 min)**

```python
# addons/sd_reviews/__manifest__.py
{
    'name': 'Smart Distribution - Reviews & Ratings',
    'version': '19.0.1.0.0',
    'category': 'Website/E-commerce',
    'summary': 'Product reviews, ratings, and moderation for SD e-commerce',
    'description': """
        Product review and rating system with:
        - Star ratings (1-5)
        - Review moderation workflow
        - Verified purchase badges
        - Spam detection
        - Aggregate rating computation
        - Review image attachments
    """,
    'author': 'Smart Distribution',
    'depends': ['sale', 'product', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'security/review_security.xml',
        'data/review_indexes.xml',
        'data/email_templates.xml',
        'views/product_review_views.xml',
        'views/product_template_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
```

```csv
# addons/sd_reviews/security/ir.model.access.csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
access_product_review_user,product.review.user,model_product_review,base.group_user,1,0,0,0
access_product_review_portal,product.review.portal,model_product_review,base.group_portal,1,0,1,0
access_product_review_manager,product.review.manager,model_product_review,base.group_system,1,1,1,1
```

**Technologies:**

| Technology | Version | Purpose |
|-----------|---------|---------|
| Odoo 19 CE | 19.0 | ORM models, moderation workflow |
| PostgreSQL | 16 | Database, indexes, constraints |
| Python | 3.12 | Business logic, spam detection |
| ir.attachment | Odoo built-in | Review image storage |

**Dependencies:**

- `sale` module (for verified purchase check via `sale.order.line`)
- `product` module (for `product.template` inheritance)
- `mail` module (for moderation email notifications)

**Time Estimate:** 4 hours
- Task 1 (model): 45 min
- Task 2 (verified purchase): 20 min
- Task 3 (validation/spam): 30 min
- Task 4 (moderation actions): 25 min
- Task 5 (aggregate fields): 30 min
- Task 6 (image support): 20 min
- Task 7 (indexes): 15 min
- Task 8 (manifest/security): 15 min
- Testing & debugging: 40 min

**Success Criteria:**

- [x] `product.review` model created with all fields
- [x] SQL constraint enforces one review per customer per product
- [x] Rating constrained to 1-5 range at database level
- [x] Verified purchase computed correctly (90-day window)
- [x] Spam detection catches blacklisted keywords and excessive URLs
- [x] Rate limiting prevents > 5 reviews/day per customer
- [x] Auto-approve works for verified + rating >= 3 + no spam
- [x] `rating_avg`, `review_count`, `rating_1..5` computed on product.template
- [x] Review images limited to 3 per review, 5 MB each
- [x] Database indexes created for product_id+status, customer_id, created_date

**Validation Steps:**

```bash
# 1. Install the module
cd /opt/odoo19
./odoo-bin -c odoo.conf -u sd_reviews --stop-after-init

# 2. Verify table structure
psql -d smart_distribution -c "\d product_review"

# 3. Verify indexes
psql -d smart_distribution -c "SELECT indexname FROM pg_indexes WHERE tablename = 'product_review';"

# 4. Test constraint -- duplicate review (should fail)
psql -d smart_distribution -c "
INSERT INTO product_review (product_id, customer_id, rating, title, body, status, created_date)
VALUES (1, 1, 5, 'Test1', 'This is a test review body text.', 'pending', NOW());
INSERT INTO product_review (product_id, customer_id, rating, title, body, status, created_date)
VALUES (1, 1, 4, 'Test2', 'This is another test body text.', 'pending', NOW());
"

# 5. Test rating constraint (should fail)
psql -d smart_distribution -c "
INSERT INTO product_review (product_id, customer_id, rating, title, body, status, created_date)
VALUES (1, 2, 6, 'Bad Rating', 'This should fail validation check.', 'pending', NOW());
"

# 6. Verify computed fields via Odoo shell
./odoo-bin shell -c odoo.conf <<'EOF'
product = env['product.template'].browse(1)
print(f"Avg: {product.rating_avg}, Count: {product.review_count}")
print(f"Distribution: 1={product.rating_1} 2={product.rating_2} 3={product.rating_3} 4={product.rating_4} 5={product.rating_5}")
EOF
```

**Troubleshooting Tips:**

| Issue | Cause | Solution |
|-------|-------|----------|
| `UNIQUE constraint violated` on create | Customer already reviewed this product | Check existing review before creating; show "Edit Review" instead |
| `rating_avg` not updating | Computed field not triggered | Call `product._compute_rating_fields()` manually or check `depends` decorator |
| Images not saving | `ir.attachment` permissions | Verify portal user has create access on `ir.attachment` |
| Slow review queries | Missing indexes | Run the index creation XML or execute SQL directly |
| Spam filter too aggressive | Bangla text matching English keywords | Ensure spam keywords list is English-only; add Bangla-specific list separately |

---

### Milestone 10.2: Review Submission API

**Objective:** Build secure REST API endpoints for submitting and retrieving product reviews, with JWT authentication, verified purchase checks, input validation, image upload support, spam detection middleware, and admin notification on new reviews.

**Time Estimate:** 3 hours

**Tasks:**

**Task 1: Create review submission endpoint -- POST (30 min)**

```python
# addons/sd_reviews/controllers/review_api.py
from odoo import http
from odoo.http import request, Response
import json
import base64
import logging

_logger = logging.getLogger(__name__)


class ReviewAPI(http.Controller):

    def _verify_jwt(self):
        """Extract and verify JWT token from Authorization header."""
        auth_header = request.httprequest.headers.get('Authorization', '')
        if not auth_header.startswith('Bearer '):
            return None
        token = auth_header[7:]
        # Delegate to existing JWT auth utility from Phase 3
        partner = request.env['sd.jwt.utils'].sudo().verify_token(token)
        return partner

    @http.route(
        '/api/v1/products/<int:product_id>/reviews',
        type='http', auth='public', methods=['POST'],
        csrf=False, cors='*',
    )
    def submit_review(self, product_id, **kwargs):
        """Submit a new product review. Requires JWT authentication."""
        # --- Auth Check ---
        partner = self._verify_jwt()
        if not partner:
            return Response(
                json.dumps({'error': 'Authentication required'}),
                status=401, content_type='application/json',
            )

        try:
            data = json.loads(request.httprequest.data)
        except (json.JSONDecodeError, TypeError):
            return Response(
                json.dumps({'error': 'Invalid JSON body'}),
                status=400, content_type='application/json',
            )

        # --- Input Validation ---
        errors = self._validate_review_input(data)
        if errors:
            return Response(
                json.dumps({'errors': errors}),
                status=422, content_type='application/json',
            )

        # --- Check Product Exists ---
        product = request.env['product.template'].sudo().browse(product_id)
        if not product.exists():
            return Response(
                json.dumps({'error': 'Product not found'}),
                status=404, content_type='application/json',
            )

        # --- Check Duplicate ---
        existing = request.env['product.review'].sudo().search([
            ('customer_id', '=', partner.id),
            ('product_id', '=', product_id),
        ], limit=1)
        if existing:
            return Response(
                json.dumps({
                    'error': 'You have already reviewed this product',
                }),
                status=409, content_type='application/json',
            )

        # --- Create Review ---
        try:
            review_vals = {
                'product_id': product_id,
                'customer_id': partner.id,
                'rating': int(data['rating']),
                'title': data['title'].strip(),
                'body': data['body'].strip(),
            }
            review = request.env['product.review'].sudo().create(review_vals)

            return Response(
                json.dumps({
                    'success': True,
                    'review_id': review.id,
                    'status': review.status,
                    'message': 'Review submitted successfully. It will appear after moderation.'
                        if review.status == 'pending'
                        else 'Review published!',
                }),
                status=201, content_type='application/json',
            )
        except Exception as e:
            _logger.exception('Review creation failed: %s', str(e))
            return Response(
                json.dumps({'error': str(e)}),
                status=400, content_type='application/json',
            )

    def _validate_review_input(self, data):
        """Server-side validation mirroring Zod schema."""
        errors = []
        rating = data.get('rating')
        if rating is None or not isinstance(rating, (int, float)):
            errors.append('rating: Required, must be integer 1-5')
        elif int(rating) < 1 or int(rating) > 5:
            errors.append('rating: Must be between 1 and 5')

        title = data.get('title', '')
        if len(title.strip()) < 5:
            errors.append('title: Minimum 5 characters')
        elif len(title.strip()) > 100:
            errors.append('title: Maximum 100 characters')

        body = data.get('body', '')
        if len(body.strip()) < 20:
            errors.append('body: Minimum 20 characters')
        elif len(body.strip()) > 1000:
            errors.append('body: Maximum 1000 characters')

        return errors
```

**Task 2: Verified purchase check endpoint helper (15 min)**

```python
    # Inside ReviewAPI class (continued)

    @http.route(
        '/api/v1/products/<int:product_id>/can-review',
        type='http', auth='public', methods=['GET'],
        csrf=False, cors='*',
    )
    def can_review(self, product_id, **kwargs):
        """Check if current user can review this product."""
        partner = self._verify_jwt()
        if not partner:
            return Response(
                json.dumps({'can_review': False, 'reason': 'not_authenticated'}),
                status=200, content_type='application/json',
            )

        # Check existing review
        existing = request.env['product.review'].sudo().search([
            ('customer_id', '=', partner.id),
            ('product_id', '=', product_id),
        ], limit=1)
        if existing:
            return Response(
                json.dumps({'can_review': False, 'reason': 'already_reviewed'}),
                status=200, content_type='application/json',
            )

        # Check verified purchase (90 days)
        from datetime import timedelta
        cutoff = fields.Datetime.now() - timedelta(days=90)
        has_purchase = request.env['sale.order.line'].sudo().search_count([
            ('order_id.partner_id', '=', partner.id),
            ('product_id.product_tmpl_id', '=', product_id),
            ('order_id.state', 'in', ['sale', 'done']),
            ('order_id.date_order', '>=', cutoff),
        ])

        return Response(
            json.dumps({
                'can_review': True,
                'verified_purchase': bool(has_purchase),
            }),
            status=200, content_type='application/json',
        )
```

**Task 3: Image upload support for reviews (20 min)**

```python
    # Inside ReviewAPI class (continued)

    @http.route(
        '/api/v1/reviews/<int:review_id>/images',
        type='http', auth='public', methods=['POST'],
        csrf=False, cors='*',
    )
    def upload_review_images(self, review_id, **kwargs):
        """Upload images for a review. Max 3 images, max 5MB each."""
        partner = self._verify_jwt()
        if not partner:
            return Response(
                json.dumps({'error': 'Authentication required'}),
                status=401, content_type='application/json',
            )

        review = request.env['product.review'].sudo().browse(review_id)
        if not review.exists() or review.customer_id.id != partner.id:
            return Response(
                json.dumps({'error': 'Review not found or access denied'}),
                status=404, content_type='application/json',
            )

        files = request.httprequest.files.getlist('images')
        if not files:
            return Response(
                json.dumps({'error': 'No images provided'}),
                status=400, content_type='application/json',
            )

        current_count = len(review.image_ids)
        if current_count + len(files) > 3:
            return Response(
                json.dumps({'error': f'Maximum 3 images. You have {current_count}.'}),
                status=400, content_type='application/json',
            )

        attachment_ids = []
        MAX_SIZE = 5 * 1024 * 1024  # 5 MB

        for file in files:
            file_data = file.read()
            if len(file_data) > MAX_SIZE:
                return Response(
                    json.dumps({'error': f'File {file.filename} exceeds 5MB'}),
                    status=400, content_type='application/json',
                )

            allowed_types = ['image/jpeg', 'image/png', 'image/webp']
            if file.content_type not in allowed_types:
                return Response(
                    json.dumps({'error': f'Invalid file type: {file.content_type}'}),
                    status=400, content_type='application/json',
                )

            attachment = request.env['ir.attachment'].sudo().create({
                'name': file.filename,
                'type': 'binary',
                'datas': base64.b64encode(file_data).decode('utf-8'),
                'res_model': 'product.review',
                'res_id': review.id,
                'mimetype': file.content_type,
            })
            attachment_ids.append(attachment.id)

        review.sudo().write({
            'image_ids': [(4, aid) for aid in attachment_ids],
        })

        return Response(
            json.dumps({
                'success': True,
                'uploaded': len(attachment_ids),
                'total_images': len(review.image_ids),
            }),
            status=200, content_type='application/json',
        )
```

**Task 4: GET reviews endpoint with pagination and sorting (25 min)**

```python
    # Inside ReviewAPI class (continued)

    @http.route(
        '/api/v1/products/<int:product_id>/reviews',
        type='http', auth='public', methods=['GET'],
        csrf=False, cors='*',
    )
    def get_reviews(self, product_id, page=1, per_page=10, sort='newest', **kwargs):
        """Get paginated reviews for a product."""
        page = max(1, int(page))
        per_page = min(50, max(1, int(per_page)))
        offset = (page - 1) * per_page

        # Sort mapping
        sort_map = {
            'newest': 'created_date desc',
            'oldest': 'created_date asc',
            'highest': 'rating desc, created_date desc',
            'lowest': 'rating asc, created_date desc',
            'helpful': 'helpful_count desc, created_date desc',
        }
        order = sort_map.get(sort, 'created_date desc')

        domain = [
            ('product_id', '=', product_id),
            ('status', '=', 'approved'),
        ]

        Review = request.env['product.review'].sudo()
        total = Review.search_count(domain)
        reviews = Review.search(domain, limit=per_page, offset=offset, order=order)

        # Product aggregate data
        product = request.env['product.template'].sudo().browse(product_id)

        result = {
            'reviews': [{
                'id': r.id,
                'rating': r.rating,
                'title': r.title,
                'body': r.body,
                'customer_name': r.customer_id.name,
                'verified_purchase': r.verified_purchase,
                'helpful_count': r.helpful_count,
                'created_date': r.created_date.isoformat() if r.created_date else None,
                'images': [
                    {
                        'id': img.id,
                        'url': f'/web/image/{img.id}',
                        'name': img.name,
                    }
                    for img in r.image_ids
                ],
            } for r in reviews],
            'summary': {
                'average_rating': round(product.rating_avg, 2),
                'total_reviews': product.review_count,
                'distribution': {
                    '5': product.rating_5,
                    '4': product.rating_4,
                    '3': product.rating_3,
                    '2': product.rating_2,
                    '1': product.rating_1,
                },
            },
            'pagination': {
                'page': page,
                'per_page': per_page,
                'total': total,
                'total_pages': -(-total // per_page),  # Ceiling division
            },
        }

        return Response(
            json.dumps(result, default=str),
            status=200, content_type='application/json',
        )
```

**Task 5: Zod validation schema on frontend (20 min)**

```typescript
// src/lib/validations/review.ts
import { z } from 'zod';

export const reviewSchema = z.object({
  rating: z
    .number()
    .int()
    .min(1, 'রেটিং দিতে হবে (১-৫)')  // "Rating required (1-5)"
    .max(5, 'সর্বোচ্চ ৫ তারা'),       // "Maximum 5 stars"
  title: z
    .string()
    .trim()
    .min(5, 'শিরোনাম কমপক্ষে ৫ অক্ষর হতে হবে')    // "Title min 5 chars"
    .max(100, 'শিরোনাম সর্বোচ্চ ১০০ অক্ষর'),        // "Title max 100 chars"
  body: z
    .string()
    .trim()
    .min(20, 'রিভিউ কমপক্ষে ২০ অক্ষর হতে হবে')     // "Review min 20 chars"
    .max(1000, 'রিভিউ সর্বোচ্চ ১,০০০ অক্ষর'),       // "Review max 1000 chars"
});

export type ReviewFormData = z.infer<typeof reviewSchema>;

// Validation helper
export function validateReviewForm(data: unknown): {
  success: boolean;
  data?: ReviewFormData;
  errors?: Record<string, string>;
} {
  const result = reviewSchema.safeParse(data);
  if (result.success) {
    return { success: true, data: result.data };
  }

  const errors: Record<string, string> = {};
  result.error.issues.forEach((issue) => {
    const path = issue.path.join('.');
    errors[path] = issue.message;
  });
  return { success: false, errors };
}
```

**Task 6: Frontend API service for reviews (20 min)**

```typescript
// src/services/reviewService.ts
import { api } from '@/lib/api';
import type { ReviewFormData } from '@/lib/validations/review';

export interface Review {
  id: number;
  rating: number;
  title: string;
  body: string;
  customer_name: string;
  verified_purchase: boolean;
  helpful_count: number;
  created_date: string;
  images: { id: number; url: string; name: string }[];
}

export interface ReviewSummary {
  average_rating: number;
  total_reviews: number;
  distribution: Record<string, number>;
}

export interface ReviewsResponse {
  reviews: Review[];
  summary: ReviewSummary;
  pagination: {
    page: number;
    per_page: number;
    total: number;
    total_pages: number;
  };
}

type SortOption = 'newest' | 'oldest' | 'highest' | 'lowest' | 'helpful';

export const reviewService = {
  async getReviews(
    productId: number,
    page = 1,
    sort: SortOption = 'newest',
  ): Promise<ReviewsResponse> {
    const res = await api.get(
      `/api/v1/products/${productId}/reviews?page=${page}&sort=${sort}`,
    );
    return res.data;
  },

  async submitReview(
    productId: number,
    data: ReviewFormData,
    token: string,
  ): Promise<{ success: boolean; review_id: number; status: string }> {
    const res = await api.post(
      `/api/v1/products/${productId}/reviews`,
      data,
      { headers: { Authorization: `Bearer ${token}` } },
    );
    return res.data;
  },

  async uploadImages(
    reviewId: number,
    files: File[],
    token: string,
  ): Promise<{ success: boolean; uploaded: number }> {
    const formData = new FormData();
    files.forEach((file) => formData.append('images', file));

    const res = await api.post(
      `/api/v1/reviews/${reviewId}/images`,
      formData,
      {
        headers: {
          Authorization: `Bearer ${token}`,
          'Content-Type': 'multipart/form-data',
        },
      },
    );
    return res.data;
  },

  async canReview(
    productId: number,
    token: string,
  ): Promise<{ can_review: boolean; reason?: string; verified_purchase?: boolean }> {
    const res = await api.get(
      `/api/v1/products/${productId}/can-review`,
      { headers: { Authorization: `Bearer ${token}` } },
    );
    return res.data;
  },
};
```

**Task 7: Spam detection middleware (15 min)**

```python
# addons/sd_reviews/controllers/spam_middleware.py
from odoo import http
from odoo.http import request, Response
import json
import time
import logging

_logger = logging.getLogger(__name__)

# In-memory rate limiter (use Redis in production)
_rate_limit_cache: dict[str, list[float]] = {}


def check_review_spam(func):
    """Decorator for spam detection on review submission."""
    def wrapper(self, *args, **kwargs):
        partner = self._verify_jwt()
        if not partner:
            return func(self, *args, **kwargs)  # Auth check inside

        partner_key = f"review_rate_{partner.id}"
        now = time.time()

        # Rate limiting: max 5 submissions per hour
        if partner_key not in _rate_limit_cache:
            _rate_limit_cache[partner_key] = []

        # Clean old entries (older than 1 hour)
        _rate_limit_cache[partner_key] = [
            t for t in _rate_limit_cache[partner_key]
            if now - t < 3600
        ]

        if len(_rate_limit_cache[partner_key]) >= 5:
            return Response(
                json.dumps({
                    'error': 'Rate limit exceeded. Max 5 reviews per hour.',
                }),
                status=429, content_type='application/json',
            )

        _rate_limit_cache[partner_key].append(now)
        return func(self, *args, **kwargs)

    return wrapper
```

**Task 8: Admin notification email template (15 min)**

```xml
<!-- addons/sd_reviews/data/email_templates.xml -->
<odoo>
    <data noupdate="1">
        <record id="email_template_review_moderation" model="mail.template">
            <field name="name">Review: New Pending Review</field>
            <field name="model_id" ref="model_product_review"/>
            <field name="email_from">noreply@smartdistribution.com.bd</field>
            <field name="email_to">moderator@smartdistribution.com.bd</field>
            <field name="subject">New Review Pending: {{ object.product_id.name }}</field>
            <field name="body_html"><![CDATA[
<div style="font-family: Arial, sans-serif; max-width: 600px;">
    <h2>New Product Review Requires Moderation</h2>
    <table style="width: 100%; border-collapse: collapse;">
        <tr>
            <td style="padding: 8px; font-weight: bold;">Product:</td>
            <td style="padding: 8px;">{{ object.product_id.name }}</td>
        </tr>
        <tr>
            <td style="padding: 8px; font-weight: bold;">Customer:</td>
            <td style="padding: 8px;">{{ object.customer_id.name }}</td>
        </tr>
        <tr>
            <td style="padding: 8px; font-weight: bold;">Rating:</td>
            <td style="padding: 8px;">{{ object.rating }} / 5</td>
        </tr>
        <tr>
            <td style="padding: 8px; font-weight: bold;">Title:</td>
            <td style="padding: 8px;">{{ object.title }}</td>
        </tr>
        <tr>
            <td style="padding: 8px; font-weight: bold;">Verified:</td>
            <td style="padding: 8px;">{{ 'Yes' if object.verified_purchase else 'No' }}</td>
        </tr>
    </table>
    <p style="margin-top: 16px;">
        <a href="{{ ctx.get('web_base_url', '') }}/web#id={{ object.id }}&model=product.review&view_type=form"
           style="background: #007bff; color: #fff; padding: 10px 20px; text-decoration: none; border-radius: 4px;">
            Review in Odoo
        </a>
    </p>
</div>
            ]]></field>
        </record>
    </data>
</odoo>
```

**Technologies:**

| Technology | Version | Purpose |
|-----------|---------|---------|
| Odoo 19 CE HTTP Controllers | 19.0 | REST API endpoints |
| JWT (PyJWT) | 2.8.0 | Authentication tokens |
| Zod | 3.22.4 | Frontend input validation |
| Python json/base64 | stdlib | Request parsing, image encoding |
| TypeScript | 5.3 | Type-safe API service layer |

**Dependencies:**

- Milestone 10.1 (product.review model must exist)
- Phase 3 JWT authentication (sd.jwt.utils)
- Phase 5 sale.order data (for verified purchase check)

**Time Estimate:** 3 hours
- Task 1 (POST endpoint): 30 min
- Task 2 (can-review check): 15 min
- Task 3 (image upload): 20 min
- Task 4 (GET with pagination): 25 min
- Task 5 (Zod schema): 20 min
- Task 6 (frontend service): 20 min
- Task 7 (spam middleware): 15 min
- Task 8 (email template): 15 min
- Testing & debugging: 20 min

**Success Criteria:**

- [x] POST endpoint creates reviews with proper validation
- [x] JWT authentication enforced on write endpoints
- [x] Verified purchase status checked within 90-day window
- [x] Input validation rejects invalid rating, short title/body
- [x] Image upload accepts max 3 images, rejects > 5 MB files
- [x] GET endpoint returns paginated reviews with sorting options
- [x] Spam detection middleware rate-limits submissions
- [x] Admin receives email notification for pending reviews

**Validation Steps:**

```bash
# 1. Submit a review (authenticated)
curl -X POST http://localhost:8069/api/v1/products/1/reviews \
  -H "Authorization: Bearer <JWT_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "rating": 5,
    "title": "Excellent FMCG Product",
    "body": "This product is amazing quality. Great value for money in Bangladesh market."
  }'
# Expected: 201 with review_id

# 2. Submit without auth (should fail)
curl -X POST http://localhost:8069/api/v1/products/1/reviews \
  -H "Content-Type: application/json" \
  -d '{"rating": 5, "title": "Test", "body": "Test body"}'
# Expected: 401

# 3. Submit duplicate (should fail)
curl -X POST http://localhost:8069/api/v1/products/1/reviews \
  -H "Authorization: Bearer <JWT_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"rating": 4, "title": "Second review attempt", "body": "Trying to review the same product again."}'
# Expected: 409

# 4. Get reviews with pagination
curl "http://localhost:8069/api/v1/products/1/reviews?page=1&sort=newest"
# Expected: 200 with reviews array, summary, pagination

# 5. Check can-review
curl -H "Authorization: Bearer <JWT_TOKEN>" \
  "http://localhost:8069/api/v1/products/1/can-review"
# Expected: 200 with can_review boolean

# 6. Upload images
curl -X POST http://localhost:8069/api/v1/reviews/1/images \
  -H "Authorization: Bearer <JWT_TOKEN>" \
  -F "images=@photo1.jpg" \
  -F "images=@photo2.jpg"
# Expected: 200 with uploaded count
```

**Troubleshooting Tips:**

| Issue | Cause | Solution |
|-------|-------|----------|
| 401 on every request | JWT token expired or malformed | Check token expiry; regenerate via login endpoint |
| 409 conflict on first review | Stale test data | Clear `product_review` table or check `customer_id` mapping |
| Image upload returns 400 | File exceeds 5 MB or wrong MIME type | Compress image; ensure JPEG/PNG/WebP format |
| CORS errors from frontend | Missing CORS headers | Add `cors='*'` to route decorator; verify Odoo proxy config |
| Rate limit hit during testing | In-memory cache persists | Restart Odoo server to clear `_rate_limit_cache` |
| Pagination returns empty | No approved reviews | Approve reviews in Odoo admin first |

---

### Milestone 10.3: Review Display on Frontend (PDP)

**Objective:** Build the complete review display UI on the Product Detail Page including rating summary with distribution bar chart, review list with verified purchase badges, pagination with "Load More", sorting controls, review submission modal form with star rating selector and image upload, and full Bangla language support.

**Time Estimate:** 4 hours

**Tasks:**

**Task 1: Rating summary component with distribution bars (30 min)**

```tsx
// src/components/reviews/RatingSummary.tsx
'use client';

import React from 'react';
import type { ReviewSummary } from '@/services/reviewService';

interface RatingSummaryProps {
  summary: ReviewSummary;
  locale?: 'bn' | 'en';
}

const STAR_LABELS: Record<string, Record<number, string>> = {
  bn: { 5: '৫ তারা', 4: '৪ তারা', 3: '৩ তারা', 2: '২ তারা', 1: '১ তারা' },
  en: { 5: '5 Stars', 4: '4 Stars', 3: '3 Stars', 2: '2 Stars', 1: '1 Star' },
};

function toBanglaNum(n: number): string {
  const banglaDigits = ['০', '১', '২', '৩', '৪', '৫', '৬', '৭', '৮', '৯'];
  return n.toString().split('').map((d) => {
    if (d === '.') return '.';
    return banglaDigits[parseInt(d)] || d;
  }).join('');
}

export function RatingSummary({ summary, locale = 'bn' }: RatingSummaryProps) {
  const { average_rating, total_reviews, distribution } = summary;
  const maxCount = Math.max(...Object.values(distribution), 1);

  return (
    <div className="flex flex-col md:flex-row gap-6 p-4 bg-white rounded-lg border">
      {/* Average Rating */}
      <div className="flex flex-col items-center justify-center min-w-[140px]">
        <span className="text-5xl font-bold text-gray-900">
          {locale === 'bn' ? toBanglaNum(average_rating) : average_rating.toFixed(1)}
        </span>
        <StarDisplay rating={average_rating} size={24} />
        <span className="text-sm text-gray-500 mt-1">
          {locale === 'bn'
            ? `${toBanglaNum(total_reviews)} টি রিভিউ`
            : `${total_reviews} reviews`}
        </span>
      </div>

      {/* Distribution Bars */}
      <div className="flex-1 space-y-2">
        {[5, 4, 3, 2, 1].map((star) => {
          const count = distribution[String(star)] || 0;
          const pct = total_reviews > 0 ? (count / total_reviews) * 100 : 0;

          return (
            <div key={star} className="flex items-center gap-3">
              <span className="text-sm w-14 text-right whitespace-nowrap">
                {STAR_LABELS[locale][star]}
              </span>
              <div className="flex-1 h-3 bg-gray-200 rounded-full overflow-hidden">
                <div
                  className="h-full bg-yellow-400 rounded-full transition-all"
                  style={{ width: `${pct}%` }}
                />
              </div>
              <span className="text-sm text-gray-600 w-10">
                {locale === 'bn' ? toBanglaNum(count) : count}
              </span>
            </div>
          );
        })}
      </div>
    </div>
  );
}

// Reusable Star Display
export function StarDisplay({ rating, size = 16 }: { rating: number; size?: number }) {
  return (
    <div className="flex gap-0.5" aria-label={`${rating} out of 5 stars`}>
      {[1, 2, 3, 4, 5].map((star) => (
        <svg
          key={star}
          width={size}
          height={size}
          viewBox="0 0 24 24"
          fill={star <= Math.round(rating) ? '#FBBF24' : '#D1D5DB'}
        >
          <path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z" />
        </svg>
      ))}
    </div>
  );
}
```

**Task 2: Review list item component (25 min)**

```tsx
// src/components/reviews/ReviewItem.tsx
'use client';

import React from 'react';
import Image from 'next/image';
import { StarDisplay } from './RatingSummary';
import type { Review } from '@/services/reviewService';
import { formatDistanceToNow } from 'date-fns';
import { bn } from 'date-fns/locale';

interface ReviewItemProps {
  review: Review;
  locale?: 'bn' | 'en';
}

export function ReviewItem({ review, locale = 'bn' }: ReviewItemProps) {
  const dateStr = formatDistanceToNow(new Date(review.created_date), {
    addSuffix: true,
    locale: locale === 'bn' ? bn : undefined,
  });

  return (
    <article className="border-b border-gray-200 py-4 last:border-b-0">
      <div className="flex items-start justify-between">
        <div className="flex items-center gap-3">
          {/* Avatar */}
          <div className="w-10 h-10 bg-blue-100 rounded-full flex items-center justify-center">
            <span className="text-blue-600 font-semibold text-sm">
              {review.customer_name.charAt(0).toUpperCase()}
            </span>
          </div>
          <div>
            <div className="flex items-center gap-2">
              <span className="font-medium text-gray-900">
                {review.customer_name}
              </span>
              {review.verified_purchase && (
                <span className="inline-flex items-center gap-1 px-2 py-0.5 bg-green-50 text-green-700 text-xs rounded-full border border-green-200">
                  <svg className="w-3 h-3" fill="currentColor" viewBox="0 0 20 20">
                    <path
                      fillRule="evenodd"
                      d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z"
                      clipRule="evenodd"
                    />
                  </svg>
                  {locale === 'bn' ? 'যাচাইকৃত ক্রয়' : 'Verified Purchase'}
                </span>
              )}
            </div>
            <span className="text-xs text-gray-500">{dateStr}</span>
          </div>
        </div>
        <StarDisplay rating={review.rating} size={16} />
      </div>

      {/* Title & Body */}
      <h4 className="font-semibold text-gray-800 mt-3">{review.title}</h4>
      <p className="text-gray-600 mt-1 text-sm leading-relaxed">{review.body}</p>

      {/* Images */}
      {review.images.length > 0 && (
        <div className="flex gap-2 mt-3 overflow-x-auto">
          {review.images.map((img) => (
            <div key={img.id} className="relative w-20 h-20 flex-shrink-0 rounded-lg overflow-hidden border">
              <Image
                src={`${process.env.NEXT_PUBLIC_ODOO_URL}${img.url}`}
                alt={img.name}
                fill
                className="object-cover"
                sizes="80px"
              />
            </div>
          ))}
        </div>
      )}

      {/* Helpful */}
      <div className="flex items-center gap-4 mt-3">
        <button className="text-xs text-gray-500 hover:text-gray-700 flex items-center gap-1">
          <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M14 10h4.764a2 2 0 011.789 2.894l-3.5 7A2 2 0 0115.263 21h-4.017c-.163 0-.326-.02-.485-.06L7 20m7-10V5a2 2 0 00-2-2h-.095c-.5 0-.905.405-.905.905 0 .714-.211 1.412-.608 2.006L7 11v9m7-10h-2M7 20H5a2 2 0 01-2-2v-6a2 2 0 012-2h2.5" />
          </svg>
          {locale === 'bn' ? `সহায়ক (${review.helpful_count})` : `Helpful (${review.helpful_count})`}
        </button>
      </div>
    </article>
  );
}
```

**Task 3: Review list with Load More pagination and sorting (30 min)**

```tsx
// src/components/reviews/ReviewSection.tsx
'use client';

import React, { useState, useCallback } from 'react';
import { useQuery, useInfiniteQuery } from '@tanstack/react-query';
import { reviewService, type ReviewsResponse } from '@/services/reviewService';
import { RatingSummary } from './RatingSummary';
import { ReviewItem } from './ReviewItem';
import { ReviewFormModal } from './ReviewFormModal';
import { useAuth } from '@/hooks/useAuth';

interface ReviewSectionProps {
  productId: number;
  locale?: 'bn' | 'en';
}

type SortOption = 'newest' | 'highest' | 'lowest' | 'helpful';

const SORT_LABELS: Record<string, Record<SortOption, string>> = {
  bn: {
    newest: 'সাম্প্রতিক',
    highest: 'সর্বোচ্চ রেটিং',
    lowest: 'সর্বনিম্ন রেটিং',
    helpful: 'সবচেয়ে সহায়ক',
  },
  en: {
    newest: 'Most Recent',
    highest: 'Highest Rating',
    lowest: 'Lowest Rating',
    helpful: 'Most Helpful',
  },
};

export function ReviewSection({ productId, locale = 'bn' }: ReviewSectionProps) {
  const [sort, setSort] = useState<SortOption>('newest');
  const [showForm, setShowForm] = useState(false);
  const { user, token } = useAuth();

  const {
    data,
    fetchNextPage,
    hasNextPage,
    isFetchingNextPage,
    isLoading,
    refetch,
  } = useInfiniteQuery({
    queryKey: ['reviews', productId, sort],
    queryFn: ({ pageParam = 1 }) =>
      reviewService.getReviews(productId, pageParam, sort),
    getNextPageParam: (lastPage) => {
      const { page, total_pages } = lastPage.pagination;
      return page < total_pages ? page + 1 : undefined;
    },
    initialPageParam: 1,
  });

  const allReviews = data?.pages.flatMap((p) => p.reviews) || [];
  const summary = data?.pages[0]?.summary;

  const handleReviewSubmitted = useCallback(() => {
    setShowForm(false);
    refetch();
  }, [refetch]);

  if (isLoading) {
    return (
      <div className="animate-pulse space-y-4 p-4">
        <div className="h-32 bg-gray-200 rounded-lg" />
        <div className="h-24 bg-gray-200 rounded-lg" />
        <div className="h-24 bg-gray-200 rounded-lg" />
      </div>
    );
  }

  return (
    <section className="mt-8" id="reviews">
      <h2 className="text-2xl font-bold text-gray-900 mb-4">
        {locale === 'bn' ? 'গ্রাহক রিভিউ' : 'Customer Reviews'}
      </h2>

      {/* Summary */}
      {summary && <RatingSummary summary={summary} locale={locale} />}

      {/* Controls Bar */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between mt-6 gap-3">
        {/* Sort */}
        <div className="flex items-center gap-2">
          <label className="text-sm text-gray-600">
            {locale === 'bn' ? 'সাজান:' : 'Sort by:'}
          </label>
          <select
            value={sort}
            onChange={(e) => setSort(e.target.value as SortOption)}
            className="border rounded-lg px-3 py-1.5 text-sm bg-white"
          >
            {Object.entries(SORT_LABELS[locale]).map(([key, label]) => (
              <option key={key} value={key}>{label}</option>
            ))}
          </select>
        </div>

        {/* Write Review Button */}
        {user && (
          <button
            onClick={() => setShowForm(true)}
            className="bg-blue-600 text-white px-5 py-2 rounded-lg text-sm font-medium hover:bg-blue-700 transition-colors"
          >
            {locale === 'bn' ? 'রিভিউ লিখুন' : 'Write a Review'}
          </button>
        )}
      </div>

      {/* Review List */}
      <div className="mt-4">
        {allReviews.length === 0 ? (
          <div className="text-center py-12 text-gray-500">
            <svg className="w-16 h-16 mx-auto mb-4 text-gray-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z" />
            </svg>
            <p className="text-lg font-medium">
              {locale === 'bn'
                ? 'এখনো কোনো রিভিউ নেই।'
                : 'No reviews yet.'}
            </p>
            <p className="text-sm mt-1">
              {locale === 'bn'
                ? 'প্রথম রিভিউ দিন!'
                : 'Be the first to review!'}
            </p>
          </div>
        ) : (
          <>
            {allReviews.map((review) => (
              <ReviewItem key={review.id} review={review} locale={locale} />
            ))}

            {/* Load More */}
            {hasNextPage && (
              <div className="text-center mt-6">
                <button
                  onClick={() => fetchNextPage()}
                  disabled={isFetchingNextPage}
                  className="px-6 py-2 border border-gray-300 rounded-lg text-sm hover:bg-gray-50 transition-colors disabled:opacity-50"
                >
                  {isFetchingNextPage
                    ? (locale === 'bn' ? 'লোড হচ্ছে...' : 'Loading...')
                    : (locale === 'bn' ? 'আরো দেখুন' : 'Load More')}
                </button>
              </div>
            )}
          </>
        )}
      </div>

      {/* Review Form Modal */}
      {showForm && token && (
        <ReviewFormModal
          productId={productId}
          token={token}
          locale={locale}
          onClose={() => setShowForm(false)}
          onSubmitted={handleReviewSubmitted}
        />
      )}
    </section>
  );
}
```

**Task 4: Review submission form modal (35 min)**

```tsx
// src/components/reviews/ReviewFormModal.tsx
'use client';

import React, { useState, useRef } from 'react';
import { reviewService } from '@/services/reviewService';
import { validateReviewForm } from '@/lib/validations/review';

interface ReviewFormModalProps {
  productId: number;
  token: string;
  locale?: 'bn' | 'en';
  onClose: () => void;
  onSubmitted: () => void;
}

export function ReviewFormModal({
  productId, token, locale = 'bn', onClose, onSubmitted,
}: ReviewFormModalProps) {
  const [rating, setRating] = useState(0);
  const [hoverRating, setHoverRating] = useState(0);
  const [title, setTitle] = useState('');
  const [body, setBody] = useState('');
  const [images, setImages] = useState<File[]>([]);
  const [errors, setErrors] = useState<Record<string, string>>({});
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [submitError, setSubmitError] = useState('');
  const fileInputRef = useRef<HTMLInputElement>(null);

  const handleImageSelect = (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = Array.from(e.target.files || []);
    const validFiles = files.filter((f) => {
      if (f.size > 5 * 1024 * 1024) return false;
      if (!['image/jpeg', 'image/png', 'image/webp'].includes(f.type)) return false;
      return true;
    });
    setImages((prev) => [...prev, ...validFiles].slice(0, 3));
  };

  const removeImage = (index: number) => {
    setImages((prev) => prev.filter((_, i) => i !== index));
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setErrors({});
    setSubmitError('');

    // Validate
    const validation = validateReviewForm({ rating, title, body });
    if (!validation.success) {
      setErrors(validation.errors || {});
      return;
    }

    setIsSubmitting(true);
    try {
      // Submit review
      const result = await reviewService.submitReview(
        productId,
        { rating, title, body },
        token,
      );

      // Upload images if any
      if (images.length > 0 && result.review_id) {
        await reviewService.uploadImages(result.review_id, images, token);
      }

      onSubmitted();
    } catch (err: any) {
      setSubmitError(
        err?.response?.data?.error ||
        (locale === 'bn' ? 'জমা দিতে সমস্যা হয়েছে' : 'Failed to submit review'),
      );
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="fixed inset-0 bg-black/50 z-50 flex items-end sm:items-center justify-center">
      <div className="bg-white w-full sm:w-[500px] sm:rounded-xl rounded-t-xl max-h-[90vh] overflow-y-auto">
        {/* Header */}
        <div className="flex items-center justify-between p-4 border-b sticky top-0 bg-white">
          <h3 className="text-lg font-bold">
            {locale === 'bn' ? 'রিভিউ লিখুন' : 'Write a Review'}
          </h3>
          <button onClick={onClose} className="p-2 hover:bg-gray-100 rounded-full">
            <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>

        <form onSubmit={handleSubmit} className="p-4 space-y-4">
          {/* Star Rating Selector */}
          <div>
            <label className="block text-sm font-medium mb-2">
              {locale === 'bn' ? 'রেটিং' : 'Rating'} *
            </label>
            <div className="flex gap-1">
              {[1, 2, 3, 4, 5].map((star) => (
                <button
                  key={star}
                  type="button"
                  onMouseEnter={() => setHoverRating(star)}
                  onMouseLeave={() => setHoverRating(0)}
                  onClick={() => setRating(star)}
                  className="p-1 transition-transform hover:scale-110"
                >
                  <svg
                    className="w-8 h-8"
                    fill={star <= (hoverRating || rating) ? '#FBBF24' : '#D1D5DB'}
                    viewBox="0 0 24 24"
                  >
                    <path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z" />
                  </svg>
                </button>
              ))}
            </div>
            {errors.rating && <p className="text-red-500 text-xs mt-1">{errors.rating}</p>}
          </div>

          {/* Title */}
          <div>
            <label className="block text-sm font-medium mb-1">
              {locale === 'bn' ? 'শিরোনাম' : 'Title'} *
            </label>
            <input
              type="text"
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              placeholder={locale === 'bn' ? 'সংক্ষেপে আপনার অভিজ্ঞতা' : 'Summarize your experience'}
              className="w-full border rounded-lg px-3 py-2 text-sm focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              maxLength={100}
            />
            <div className="flex justify-between mt-1">
              {errors.title && <p className="text-red-500 text-xs">{errors.title}</p>}
              <span className="text-xs text-gray-400 ml-auto">{title.length}/100</span>
            </div>
          </div>

          {/* Body */}
          <div>
            <label className="block text-sm font-medium mb-1">
              {locale === 'bn' ? 'বিস্তারিত রিভিউ' : 'Your Review'} *
            </label>
            <textarea
              value={body}
              onChange={(e) => setBody(e.target.value)}
              placeholder={locale === 'bn' ? 'পণ্য সম্পর্কে আপনার বিস্তারিত মতামত লিখুন...' : 'Share your detailed experience with this product...'}
              className="w-full border rounded-lg px-3 py-2 text-sm h-28 resize-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              maxLength={1000}
            />
            <div className="flex justify-between mt-1">
              {errors.body && <p className="text-red-500 text-xs">{errors.body}</p>}
              <span className="text-xs text-gray-400 ml-auto">{body.length}/1000</span>
            </div>
          </div>

          {/* Image Upload */}
          <div>
            <label className="block text-sm font-medium mb-2">
              {locale === 'bn' ? 'ছবি যোগ করুন (ঐচ্ছিক)' : 'Add Photos (optional)'}
            </label>
            <div className="flex gap-2 flex-wrap">
              {images.map((img, idx) => (
                <div key={idx} className="relative w-20 h-20 rounded-lg overflow-hidden border">
                  <img
                    src={URL.createObjectURL(img)}
                    alt=""
                    className="w-full h-full object-cover"
                  />
                  <button
                    type="button"
                    onClick={() => removeImage(idx)}
                    className="absolute top-0 right-0 bg-red-500 text-white rounded-bl p-0.5"
                  >
                    <svg className="w-3 h-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                    </svg>
                  </button>
                </div>
              ))}
              {images.length < 3 && (
                <button
                  type="button"
                  onClick={() => fileInputRef.current?.click()}
                  className="w-20 h-20 border-2 border-dashed border-gray-300 rounded-lg flex items-center justify-center text-gray-400 hover:border-blue-400 hover:text-blue-400 transition-colors"
                >
                  <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 4v16m8-8H4" />
                  </svg>
                </button>
              )}
            </div>
            <input
              ref={fileInputRef}
              type="file"
              accept="image/jpeg,image/png,image/webp"
              multiple
              onChange={handleImageSelect}
              className="hidden"
            />
            <p className="text-xs text-gray-400 mt-1">
              {locale === 'bn' ? 'সর্বোচ্চ ৩টি ছবি, প্রতিটি ৫ MB-এর কম' : 'Max 3 images, under 5MB each'}
            </p>
          </div>

          {/* Submit Error */}
          {submitError && (
            <div className="bg-red-50 text-red-700 p-3 rounded-lg text-sm">
              {submitError}
            </div>
          )}

          {/* Submit Button */}
          <button
            type="submit"
            disabled={isSubmitting || rating === 0}
            className="w-full bg-blue-600 text-white py-3 rounded-lg font-medium hover:bg-blue-700 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {isSubmitting
              ? (locale === 'bn' ? 'জমা হচ্ছে...' : 'Submitting...')
              : (locale === 'bn' ? 'রিভিউ জমা দিন' : 'Submit Review')}
          </button>
        </form>
      </div>
    </div>
  );
}
```

**Task 5: Star rating selector component (15 min)**

```tsx
// src/components/reviews/StarRatingInput.tsx
'use client';

import React, { useState } from 'react';

interface StarRatingInputProps {
  value: number;
  onChange: (rating: number) => void;
  size?: number;
  disabled?: boolean;
}

const STAR_TOOLTIPS_BN = ['খুবই খারাপ', 'খারাপ', 'মোটামুটি', 'ভালো', 'চমৎকার'];
const STAR_TOOLTIPS_EN = ['Terrible', 'Bad', 'Average', 'Good', 'Excellent'];

export function StarRatingInput({
  value, onChange, size = 32, disabled = false,
}: StarRatingInputProps) {
  const [hover, setHover] = useState(0);

  return (
    <div className="flex items-center gap-1" role="radiogroup" aria-label="Rating">
      {[1, 2, 3, 4, 5].map((star) => (
        <button
          key={star}
          type="button"
          role="radio"
          aria-checked={value === star}
          aria-label={`${star} star`}
          disabled={disabled}
          title={STAR_TOOLTIPS_BN[star - 1]}
          onMouseEnter={() => !disabled && setHover(star)}
          onMouseLeave={() => setHover(0)}
          onClick={() => !disabled && onChange(star)}
          className="focus:outline-none focus:ring-2 focus:ring-yellow-400 rounded transition-transform hover:scale-110 disabled:cursor-not-allowed"
        >
          <svg
            width={size}
            height={size}
            viewBox="0 0 24 24"
            fill={star <= (hover || value) ? '#FBBF24' : '#E5E7EB'}
            stroke={star <= (hover || value) ? '#F59E0B' : '#D1D5DB'}
            strokeWidth={1}
          >
            <path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z" />
          </svg>
        </button>
      ))}
      {(hover || value) > 0 && (
        <span className="text-sm text-gray-600 ml-2">
          {STAR_TOOLTIPS_BN[(hover || value) - 1]}
        </span>
      )}
    </div>
  );
}
```

**Task 6: Integrate ReviewSection into PDP page (20 min)**

```tsx
// src/app/products/[slug]/page.tsx (partial -- add ReviewSection)
import { ReviewSection } from '@/components/reviews/ReviewSection';
import { Suspense } from 'react';

// Inside the ProductDetailPage component, after product info sections:
export default async function ProductDetailPage({
  params,
}: {
  params: { slug: string };
}) {
  const product = await getProduct(params.slug);

  return (
    <main className="max-w-7xl mx-auto px-4 pb-12">
      {/* ... existing PDP sections (images, info, add to cart) ... */}

      {/* Reviews Section */}
      <Suspense fallback={<ReviewSectionSkeleton />}>
        <ReviewSection productId={product.id} locale="bn" />
      </Suspense>
    </main>
  );
}

function ReviewSectionSkeleton() {
  return (
    <div className="mt-8 animate-pulse space-y-4">
      <div className="h-8 w-48 bg-gray-200 rounded" />
      <div className="h-36 bg-gray-200 rounded-lg" />
      <div className="h-24 bg-gray-200 rounded-lg" />
      <div className="h-24 bg-gray-200 rounded-lg" />
    </div>
  );
}
```

**Task 7: Bangla review text support and RTL handling (15 min)**

```typescript
// src/lib/i18n/reviewStrings.ts
export const reviewStrings = {
  bn: {
    customerReviews: 'গ্রাহক রিভিউ',
    writeReview: 'রিভিউ লিখুন',
    noReviews: 'এখনো কোনো রিভিউ নেই।',
    beFirst: 'প্রথম রিভিউ দিন!',
    verifiedPurchase: 'যাচাইকৃত ক্রয়',
    helpful: 'সহায়ক',
    sortBy: 'সাজান',
    mostRecent: 'সাম্প্রতিক',
    highestRating: 'সর্বোচ্চ রেটিং',
    lowestRating: 'সর্বনিম্ন রেটিং',
    mostHelpful: 'সবচেয়ে সহায়ক',
    loadMore: 'আরো দেখুন',
    loading: 'লোড হচ্ছে...',
    submitReview: 'রিভিউ জমা দিন',
    submitting: 'জমা হচ্ছে...',
    reviewTitle: 'শিরোনাম',
    reviewBody: 'বিস্তারিত রিভিউ',
    rating: 'রেটিং',
    addPhotos: 'ছবি যোগ করুন (ঐচ্ছিক)',
    maxPhotos: 'সর্বোচ্চ ৩টি ছবি, প্রতিটি ৫ MB-এর কম',
    reviewSubmitted: 'রিভিউ জমা হয়েছে! মডারেশনের পর প্রকাশিত হবে।',
    stars: 'তারা',
    reviews: 'রিভিউ',
  },
  en: {
    customerReviews: 'Customer Reviews',
    writeReview: 'Write a Review',
    noReviews: 'No reviews yet.',
    beFirst: 'Be the first to review!',
    verifiedPurchase: 'Verified Purchase',
    helpful: 'Helpful',
    sortBy: 'Sort by',
    mostRecent: 'Most Recent',
    highestRating: 'Highest Rating',
    lowestRating: 'Lowest Rating',
    mostHelpful: 'Most Helpful',
    loadMore: 'Load More',
    loading: 'Loading...',
    submitReview: 'Submit Review',
    submitting: 'Submitting...',
    reviewTitle: 'Title',
    reviewBody: 'Your Review',
    rating: 'Rating',
    addPhotos: 'Add Photos (optional)',
    maxPhotos: 'Max 3 images, under 5MB each',
    reviewSubmitted: 'Review submitted! It will appear after moderation.',
    stars: 'stars',
    reviews: 'reviews',
  },
} as const;

export type ReviewLocale = keyof typeof reviewStrings;
```

**Task 8: Empty state and loading skeleton components (10 min)**

```tsx
// src/components/reviews/ReviewSkeleton.tsx
export function ReviewItemSkeleton() {
  return (
    <div className="border-b border-gray-200 py-4 animate-pulse">
      <div className="flex items-center gap-3">
        <div className="w-10 h-10 bg-gray-200 rounded-full" />
        <div className="space-y-2">
          <div className="h-4 w-24 bg-gray-200 rounded" />
          <div className="h-3 w-16 bg-gray-200 rounded" />
        </div>
      </div>
      <div className="mt-3 h-4 w-3/4 bg-gray-200 rounded" />
      <div className="mt-2 h-3 w-full bg-gray-200 rounded" />
      <div className="mt-1 h-3 w-5/6 bg-gray-200 rounded" />
    </div>
  );
}

export function ReviewListSkeleton({ count = 3 }: { count?: number }) {
  return (
    <div>
      {Array.from({ length: count }).map((_, i) => (
        <ReviewItemSkeleton key={i} />
      ))}
    </div>
  );
}
```

**Technologies:**

| Technology | Version | Purpose |
|-----------|---------|---------|
| Next.js | 14.1 | App Router, Server Components, Suspense |
| React | 18.2 | Component UI, hooks, refs |
| TypeScript | 5.3 | Type-safe component props |
| TanStack React Query | 5.17.0 | Infinite query pagination, caching |
| date-fns | 3.2.0 | Bangla date formatting |
| Tailwind CSS | 3.4 | Mobile-first responsive styling |
| Zod | 3.22.4 | Client-side form validation |

**Dependencies:**

- Milestone 10.1 (product.review model)
- Milestone 10.2 (review API endpoints)
- Phase 3 authentication hooks (`useAuth`)
- Phase 4 PDP page structure

**Time Estimate:** 4 hours
- Task 1 (RatingSummary): 30 min
- Task 2 (ReviewItem): 25 min
- Task 3 (ReviewSection): 30 min
- Task 4 (ReviewFormModal): 35 min
- Task 5 (StarRatingInput): 15 min
- Task 6 (PDP integration): 20 min
- Task 7 (Bangla strings): 15 min
- Task 8 (Skeletons): 10 min
- Testing & debugging: 20 min

**Success Criteria:**

- [x] Rating summary displays average, count, and distribution bars
- [x] Review list shows stars, title, body, reviewer name, date, verified badge
- [x] Pagination with "Load More" loads 10 reviews per page
- [x] Sort options work: Most Recent, Highest, Lowest, Most Helpful
- [x] "Write a Review" button only visible for logged-in users
- [x] Review form modal has star selector, title, body, image upload
- [x] Empty state shows "No reviews yet. Be the first!" message
- [x] All strings available in Bangla and English

**Validation Steps:**

```bash
# 1. Build frontend
cd /opt/smart-distribution-frontend
npm run build

# 2. Verify component renders (run dev server)
npm run dev
# Navigate to http://localhost:3000/products/test-product
# Scroll to Reviews section

# 3. Test with no reviews (empty state)
# Verify "No reviews yet" message displays

# 4. Test review submission (logged in)
# Click "Write a Review" -> fill form -> submit
# Verify success message appears

# 5. Test pagination
# Add 15+ approved reviews via Odoo admin
# Verify "Load More" button appears after 10 reviews
# Click "Load More" and verify next batch loads

# 6. Test sort options
# Switch between sort options and verify order changes

# 7. Mobile responsiveness
# Open Chrome DevTools -> Toggle device toolbar
# Verify review section works on 375px width
```

**Troubleshooting Tips:**

| Issue | Cause | Solution |
|-------|-------|----------|
| Reviews not loading | API CORS blocked | Check Odoo nginx proxy CORS headers |
| "Write a Review" not showing | User not authenticated | Verify `useAuth` hook returns user; check JWT in localStorage |
| Star selector not clickable on mobile | Touch target too small | Increase button padding to min 44x44px |
| Bangla text not rendering | Font missing Bangla glyphs | Add `Hind Siliguri` or `Noto Sans Bengali` to Tailwind fontFamily config |
| Infinite scroll triggers multiple times | Missing `isFetchingNextPage` guard | Ensure button is disabled while fetching |
| Images not displaying | Odoo attachment URL wrong | Verify `NEXT_PUBLIC_ODOO_URL` env variable; check `/web/image/` access |

---
