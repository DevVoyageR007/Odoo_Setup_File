# ODOO-007: Email Templates Configuration

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ODOO-007 |
| **Version** | 1.0 |
| **Status** | Draft |
| **Author** | Smart Distribution ERP Implementation Team |
| **Created Date** | 2025-02-05 |
| **Last Updated** | 2025-02-05 |
| **Classification** | Internal Use |
| **Priority** | Medium (Required Before Go-Live) |

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Email Template Overview](#2-email-template-overview)
3. [Email Templates XML Configuration](#3-email-templates-xml-configuration)
4. [Automated Actions Configuration](#4-automated-actions-configuration)
5. [Email Server Configuration](#5-email-server-configuration)
6. [Implementation Guidelines](#6-implementation-guidelines)
7. [Appendices](#7-appendices)

---

## 1. Executive Summary

### 1.1 Purpose

This document provides the complete email template configuration for Smart Distribution's Odoo 19 ERP implementation, covering transactional emails, alerts, and automated notifications.

### 1.2 Template Categories

| Category | Templates | Purpose |
|----------|-----------|---------|
| Sales | 2 | Order confirmation, Invoice |
| Credit | 2 | Approval request, Decision |
| Inventory | 3 | Low stock, Near-expiry, Delivery |
| LC Management | 2 | LC status, Expiry alert |
| Payment | 2 | Due reminder, Overdue alert |
| **Total** | **11** | - |

### 1.3 Key Features

- **Responsive HTML**: Mobile-friendly email design
- **Company Branding**: Logo, colors, contact info
- **Dynamic Content**: Placeholders for transaction data
- **Multi-language**: Support for English and Bengali
- **Automated Triggers**: Scheduled and event-based

### 1.4 References

| Document ID | Document Name |
|-------------|---------------|
| CFG-001 | Odoo Configuration Templates |
| CFG-004 | System Parameters Configuration Guide |
| ODOO-006 | Sequence Number Configuration |

---

## 2. Email Template Overview

### 2.1 Template List

| Template ID | Name | Trigger | Recipients |
|-------------|------|---------|------------|
| TPL-001 | Sales Order Confirmation | SO Confirmed | Customer |
| TPL-002 | Invoice Notification | Invoice Validated | Customer |
| TPL-003 | Credit Approval Request | Credit Request Created | Credit Manager |
| TPL-004 | Credit Decision Notification | Credit Approved/Rejected | Sales Team |
| TPL-005 | Delivery Confirmation | DO Validated | Customer |
| TPL-006 | Low Stock Alert | Stock Below Threshold | Warehouse Team |
| TPL-007 | Near-Expiry Alert | Products Near Expiry | Warehouse Team |
| TPL-008 | LC Expiry Alert | LC Near Expiry | LC Team |
| TPL-009 | Payment Due Reminder | X Days Before Due | Customer |
| TPL-010 | Overdue Payment Alert | Payment Overdue | Credit Team |
| TPL-011 | LC Status Update | LC Status Change | Requestor |

---

## 3. Email Templates XML Configuration

### 3.1 Sales Order Confirmation Template

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - EMAIL TEMPLATES          -->
        <!-- Document: ODOO-007                            -->
        <!-- Email Templates Configuration                 -->
        <!-- ============================================== -->

        <!-- ========== TPL-001: SALES ORDER CONFIRMATION ========== -->

        <record id="sd_email_template_sale_order" model="mail.template">
            <field name="name">Sales Order Confirmation</field>
            <field name="model_id" ref="sale.model_sale_order"/>
            <field name="subject">Sales Order Confirmation - {{ object.name }}</field>
            <field name="email_from">{{ (object.company_id.email or 'noreply@smartdistribution.com.bd') }}</field>
            <field name="email_to">{{ object.partner_id.email }}</field>
            <field name="lang">{{ object.partner_id.lang }}</field>
            <field name="auto_delete" eval="True"/>
            <field name="body_html" type="html">
<![CDATA[
<div style="margin: 0px; padding: 0px; font-family: Arial, sans-serif;">
    <!-- Header -->
    <table width="100%" style="background-color: #1e3a5f; padding: 20px;">
        <tr>
            <td style="text-align: center;">
                <img src="/web/image/res.company/${object.company_id.id}/logo" style="max-height: 50px;" alt="Smart Distribution"/>
                <h2 style="color: #ffffff; margin: 10px 0 0 0;">Sales Order Confirmation</h2>
            </td>
        </tr>
    </table>

    <!-- Body -->
    <table width="100%" style="padding: 20px; background-color: #f9f9f9;">
        <tr>
            <td>
                <p style="font-size: 16px;">Dear <strong>${object.partner_id.name}</strong>,</p>

                <p>Thank you for your order. We are pleased to confirm your sales order with the following details:</p>

                <!-- Order Details -->
                <table width="100%" style="background-color: #ffffff; border: 1px solid #ddd; border-radius: 5px; margin: 20px 0;">
                    <tr style="background-color: #1e3a5f; color: #ffffff;">
                        <td style="padding: 10px;"><strong>Order Reference</strong></td>
                        <td style="padding: 10px;"><strong>Order Date</strong></td>
                        <td style="padding: 10px;"><strong>Expected Delivery</strong></td>
                    </tr>
                    <tr>
                        <td style="padding: 10px;">${object.name}</td>
                        <td style="padding: 10px;">${object.date_order.strftime('%d-%b-%Y')}</td>
                        <td style="padding: 10px;">${object.commitment_date.strftime('%d-%b-%Y') if object.commitment_date else 'TBD'}</td>
                    </tr>
                </table>

                <!-- Order Lines -->
                <table width="100%" style="background-color: #ffffff; border: 1px solid #ddd; border-radius: 5px;">
                    <tr style="background-color: #f5f5f5;">
                        <th style="padding: 10px; text-align: left; border-bottom: 1px solid #ddd;">Product</th>
                        <th style="padding: 10px; text-align: right; border-bottom: 1px solid #ddd;">Qty</th>
                        <th style="padding: 10px; text-align: right; border-bottom: 1px solid #ddd;">Unit Price</th>
                        <th style="padding: 10px; text-align: right; border-bottom: 1px solid #ddd;">Subtotal</th>
                    </tr>
                    % for line in object.order_line:
                    <tr>
                        <td style="padding: 10px; border-bottom: 1px solid #eee;">${line.product_id.name}</td>
                        <td style="padding: 10px; text-align: right; border-bottom: 1px solid #eee;">${line.product_uom_qty} ${line.product_uom.name}</td>
                        <td style="padding: 10px; text-align: right; border-bottom: 1px solid #eee;">৳ ${'{:,.2f}'.format(line.price_unit)}</td>
                        <td style="padding: 10px; text-align: right; border-bottom: 1px solid #eee;">৳ ${'{:,.2f}'.format(line.price_subtotal)}</td>
                    </tr>
                    % endfor
                    <tr style="background-color: #f9f9f9;">
                        <td colspan="3" style="padding: 10px; text-align: right;"><strong>Subtotal:</strong></td>
                        <td style="padding: 10px; text-align: right;"><strong>৳ ${'{:,.2f}'.format(object.amount_untaxed)}</strong></td>
                    </tr>
                    <tr style="background-color: #f9f9f9;">
                        <td colspan="3" style="padding: 10px; text-align: right;"><strong>VAT (15%):</strong></td>
                        <td style="padding: 10px; text-align: right;"><strong>৳ ${'{:,.2f}'.format(object.amount_tax)}</strong></td>
                    </tr>
                    <tr style="background-color: #1e3a5f; color: #ffffff;">
                        <td colspan="3" style="padding: 10px; text-align: right;"><strong>Total:</strong></td>
                        <td style="padding: 10px; text-align: right;"><strong>৳ ${'{:,.2f}'.format(object.amount_total)}</strong></td>
                    </tr>
                </table>

                <p style="margin-top: 20px;">
                    <strong>Payment Terms:</strong> ${object.payment_term_id.name or 'As per agreement'}
                </p>

                <p>If you have any questions, please contact our sales team.</p>

                <p>Best regards,<br/>
                <strong>Smart Distribution (Pvt.) Ltd</strong></p>
            </td>
        </tr>
    </table>

    <!-- Footer -->
    <table width="100%" style="background-color: #333333; padding: 15px; color: #ffffff; font-size: 12px;">
        <tr>
            <td style="text-align: center;">
                <p style="margin: 5px 0;">Smart Distribution (Pvt.) Ltd | Dhaka, Bangladesh</p>
                <p style="margin: 5px 0;">Phone: +880-2-XXXXXXXX | Email: sales@smartdistribution.com.bd</p>
                <p style="margin: 5px 0;">BIN: 001234567-0101 | TIN: 123456789012</p>
            </td>
        </tr>
    </table>
</div>
]]>
            </field>
            <field name="report_template" ref="sale.action_report_saleorder"/>
            <field name="report_name">${(object.name or 'Sales Order').replace('/','_')}</field>
        </record>

    </data>
</odoo>
```

### 3.2 Invoice Notification Template

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ========== TPL-002: INVOICE NOTIFICATION ========== -->

        <record id="sd_email_template_invoice" model="mail.template">
            <field name="name">Invoice Notification</field>
            <field name="model_id" ref="account.model_account_move"/>
            <field name="subject">Invoice {{ object.name }} - Smart Distribution</field>
            <field name="email_from">{{ (object.company_id.email or 'accounts@smartdistribution.com.bd') }}</field>
            <field name="email_to">{{ object.partner_id.email }}</field>
            <field name="lang">{{ object.partner_id.lang }}</field>
            <field name="auto_delete" eval="True"/>
            <field name="body_html" type="html">
<![CDATA[
<div style="margin: 0px; padding: 0px; font-family: Arial, sans-serif;">
    <!-- Header -->
    <table width="100%" style="background-color: #1e3a5f; padding: 20px;">
        <tr>
            <td style="text-align: center;">
                <img src="/web/image/res.company/${object.company_id.id}/logo" style="max-height: 50px;" alt="Smart Distribution"/>
                <h2 style="color: #ffffff; margin: 10px 0 0 0;">Tax Invoice</h2>
            </td>
        </tr>
    </table>

    <!-- Body -->
    <table width="100%" style="padding: 20px; background-color: #f9f9f9;">
        <tr>
            <td>
                <p style="font-size: 16px;">Dear <strong>${object.partner_id.name}</strong>,</p>

                <p>Please find attached your invoice for recent purchases from Smart Distribution.</p>

                <!-- Invoice Summary -->
                <table width="100%" style="background-color: #ffffff; border: 1px solid #ddd; border-radius: 5px; margin: 20px 0;">
                    <tr>
                        <td style="padding: 15px; width: 50%;">
                            <strong>Invoice Number:</strong> ${object.name}<br/>
                            <strong>Invoice Date:</strong> ${object.invoice_date.strftime('%d-%b-%Y') if object.invoice_date else ''}<br/>
                            <strong>Due Date:</strong> ${object.invoice_date_due.strftime('%d-%b-%Y') if object.invoice_date_due else ''}
                        </td>
                        <td style="padding: 15px; width: 50%; text-align: right;">
                            <span style="font-size: 24px; color: #1e3a5f;"><strong>৳ ${'{:,.2f}'.format(object.amount_total)}</strong></span><br/>
                            <span style="color: #666;">Amount Due</span>
                        </td>
                    </tr>
                </table>

                <!-- Payment Information -->
                <div style="background-color: #e8f4f8; padding: 15px; border-radius: 5px; margin: 20px 0;">
                    <h3 style="margin-top: 0; color: #1e3a5f;">Payment Information</h3>
                    <p><strong>Bank:</strong> BRAC Bank Limited<br/>
                    <strong>Account Name:</strong> Smart Distribution (Pvt.) Ltd<br/>
                    <strong>Account Number:</strong> 1234567890123<br/>
                    <strong>Branch:</strong> Gulshan, Dhaka</p>
                </div>

                <p>Please ensure payment is made by the due date to avoid any service interruption.</p>

                <p>Best regards,<br/>
                <strong>Accounts Department</strong><br/>
                Smart Distribution (Pvt.) Ltd</p>
            </td>
        </tr>
    </table>

    <!-- Footer -->
    <table width="100%" style="background-color: #333333; padding: 15px; color: #ffffff; font-size: 12px;">
        <tr>
            <td style="text-align: center;">
                <p style="margin: 5px 0;">This is a computer-generated invoice. Mushak 6.3 is attached.</p>
                <p style="margin: 5px 0;">BIN: 001234567-0101 | TIN: 123456789012</p>
            </td>
        </tr>
    </table>
</div>
]]>
            </field>
            <field name="report_template" ref="account.account_invoices"/>
            <field name="report_name">${(object.name or 'Invoice').replace('/','_')}</field>
        </record>

    </data>
</odoo>
```

### 3.3 Credit Approval Request Template

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ========== TPL-003: CREDIT APPROVAL REQUEST ========== -->

        <record id="sd_email_template_credit_request" model="mail.template">
            <field name="name">Credit Approval Request</field>
            <field name="model_id" ref="model_sd_credit_approval"/>
            <field name="subject">[Action Required] Credit Limit Request - {{ object.partner_id.name }}</field>
            <field name="email_from">{{ user.email }}</field>
            <field name="email_to">credit@smartdistribution.com.bd</field>
            <field name="auto_delete" eval="False"/>
            <field name="body_html" type="html">
<![CDATA[
<div style="margin: 0px; padding: 0px; font-family: Arial, sans-serif;">
    <!-- Alert Header -->
    <table width="100%" style="background-color: #f39c12; padding: 15px;">
        <tr>
            <td style="text-align: center; color: #ffffff;">
                <h2 style="margin: 0;">⚠️ Credit Approval Required</h2>
            </td>
        </tr>
    </table>

    <!-- Body -->
    <table width="100%" style="padding: 20px; background-color: #f9f9f9;">
        <tr>
            <td>
                <p>A new credit limit request requires your approval:</p>

                <!-- Request Details -->
                <table width="100%" style="background-color: #ffffff; border: 1px solid #ddd; border-radius: 5px; margin: 20px 0;">
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>Request Number:</strong></td>
                        <td style="padding: 10px;">${object.name}</td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>Customer:</strong></td>
                        <td style="padding: 10px;">${object.partner_id.name}</td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>Current Credit Limit:</strong></td>
                        <td style="padding: 10px;">৳ ${'{:,.0f}'.format(object.current_credit_limit)}</td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>Requested Credit Limit:</strong></td>
                        <td style="padding: 10px; color: #e74c3c;"><strong>৳ ${'{:,.0f}'.format(object.requested_credit_limit)}</strong></td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>Requested By:</strong></td>
                        <td style="padding: 10px;">${object.create_uid.name}</td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>Reason:</strong></td>
                        <td style="padding: 10px;">${object.reason or 'Not specified'}</td>
                    </tr>
                </table>

                <!-- Customer Info -->
                <h3>Customer Information</h3>
                <table width="100%" style="background-color: #ffffff; border: 1px solid #ddd; border-radius: 5px;">
                    <tr>
                        <td style="padding: 10px;"><strong>Outstanding Balance:</strong></td>
                        <td style="padding: 10px;">৳ ${'{:,.0f}'.format(object.partner_id.credit)}</td>
                    </tr>
                    <tr>
                        <td style="padding: 10px;"><strong>Overdue Amount:</strong></td>
                        <td style="padding: 10px; color: #e74c3c;">৳ ${'{:,.0f}'.format(object.partner_id.total_overdue or 0)}</td>
                    </tr>
                </table>

                <!-- 
                    v2.0 Note: This email template references model=sd.credit.approval which is deprecated.
                    In v2.0, credit control emails are managed by OCA account_credit_control module's
                    built-in email templates. This template is retained for reference only.
                    See primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md v2.0
                -->
                <!-- Action Button -->
                <div style="text-align: center; margin: 30px 0;">
                    <a href="${object.get_base_url()}/web#id=${object.id}&amp;model=sd.credit.approval&amp;view_type=form"
                       style="background-color: #1e3a5f; color: #ffffff; padding: 12px 30px; text-decoration: none; border-radius: 5px; font-weight: bold;">
                        Review Request
                    </a>
                </div>
            </td>
        </tr>
    </table>
</div>
]]>
            </field>
        </record>

    </data>
</odoo>
```

### 3.4 Low Stock Alert Template

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ========== TPL-006: LOW STOCK ALERT ========== -->

        <record id="sd_email_template_low_stock" model="mail.template">
            <field name="name">Low Stock Alert</field>
            <field name="model_id" ref="product.model_product_product"/>
            <field name="subject">[Alert] Low Stock - {{ object.name }}</field>
            <field name="email_from">system@smartdistribution.com.bd</field>
            <field name="email_to">warehouse@smartdistribution.com.bd</field>
            <field name="auto_delete" eval="False"/>
            <field name="body_html" type="html">
<![CDATA[
<div style="margin: 0px; padding: 0px; font-family: Arial, sans-serif;">
    <!-- Alert Header -->
    <table width="100%" style="background-color: #e74c3c; padding: 15px;">
        <tr>
            <td style="text-align: center; color: #ffffff;">
                <h2 style="margin: 0;">📦 Low Stock Alert</h2>
            </td>
        </tr>
    </table>

    <!-- Body -->
    <table width="100%" style="padding: 20px; background-color: #f9f9f9;">
        <tr>
            <td>
                <p>The following product has fallen below the minimum stock level:</p>

                <!-- Product Details -->
                <table width="100%" style="background-color: #ffffff; border: 1px solid #ddd; border-radius: 5px; margin: 20px 0;">
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5; width: 30%;"><strong>Product:</strong></td>
                        <td style="padding: 10px;">${object.name}</td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>Internal Reference:</strong></td>
                        <td style="padding: 10px;">${object.default_code or 'N/A'}</td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>Current Stock:</strong></td>
                        <td style="padding: 10px; color: #e74c3c;"><strong>${'{:,.0f}'.format(object.qty_available)} ${object.uom_id.name}</strong></td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>Minimum Stock:</strong></td>
                        <td style="padding: 10px;">${'{:,.0f}'.format(object.reordering_min_qty or 0)} ${object.uom_id.name}</td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>Reorder Quantity:</strong></td>
                        <td style="padding: 10px;">${'{:,.0f}'.format(object.reordering_max_qty or 0)} ${object.uom_id.name}</td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>Category:</strong></td>
                        <td style="padding: 10px;">${object.categ_id.name}</td>
                    </tr>
                </table>

                <p><strong>Recommended Action:</strong> Please review and initiate a purchase order or manufacturing order.</p>
            </td>
        </tr>
    </table>
</div>
]]>
            </field>
        </record>

    </data>
</odoo>
```

### 3.5 Near-Expiry Alert Template

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ========== TPL-007: NEAR-EXPIRY ALERT ========== -->

        <record id="sd_email_template_near_expiry" model="mail.template">
            <field name="name">Near-Expiry Product Alert</field>
            <field name="model_id" ref="stock.model_stock_lot"/>
            <field name="subject">[Alert] Product Near Expiry - {{ object.product_id.name }}</field>
            <field name="email_from">system@smartdistribution.com.bd</field>
            <field name="email_to">warehouse@smartdistribution.com.bd</field>
            <field name="auto_delete" eval="False"/>
            <field name="body_html" type="html">
<![CDATA[
<div style="margin: 0px; padding: 0px; font-family: Arial, sans-serif;">
    <!-- Alert Header -->
    <table width="100%" style="background-color: #f39c12; padding: 15px;">
        <tr>
            <td style="text-align: center; color: #ffffff;">
                <h2 style="margin: 0;">⏰ Near-Expiry Alert</h2>
            </td>
        </tr>
    </table>

    <!-- Body -->
    <table width="100%" style="padding: 20px; background-color: #f9f9f9;">
        <tr>
            <td>
                <p>The following batch is approaching its expiry date:</p>

                <!-- Lot Details -->
                <table width="100%" style="background-color: #ffffff; border: 1px solid #ddd; border-radius: 5px; margin: 20px 0;">
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>Product:</strong></td>
                        <td style="padding: 10px;">${object.product_id.name}</td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>Lot/Batch Number:</strong></td>
                        <td style="padding: 10px;">${object.name}</td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>Expiry Date:</strong></td>
                        <td style="padding: 10px; color: #e74c3c;"><strong>${object.expiration_date.strftime('%d-%b-%Y') if object.expiration_date else 'N/A'}</strong></td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>Days Until Expiry:</strong></td>
                        <td style="padding: 10px; color: #f39c12;"><strong>${(object.expiration_date - datetime.date.today()).days if object.expiration_date else 'N/A'} days</strong></td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>Quantity on Hand:</strong></td>
                        <td style="padding: 10px;">${'{:,.0f}'.format(object.product_qty)} ${object.product_id.uom_id.name}</td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>Location:</strong></td>
                        <td style="padding: 10px;">${object.location_id.complete_name if object.location_id else 'N/A'}</td>
                    </tr>
                </table>

                <p><strong>Recommended Actions:</strong></p>
                <ul>
                    <li>Prioritize this batch for immediate sales (FEFO)</li>
                    <li>Consider promotional pricing if needed</li>
                    <li>If unsellable, initiate scrap/write-off process</li>
                </ul>
            </td>
        </tr>
    </table>
</div>
]]>
            </field>
        </record>

    </data>
</odoo>
```

### 3.6 LC Expiry Alert Template

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ========== TPL-008: LC EXPIRY ALERT ========== -->

        <record id="sd_email_template_lc_expiry" model="mail.template">
            <field name="name">LC Expiry Alert</field>
            <field name="model_id" ref="model_sd_lc_management"/>
            <field name="subject">[Urgent] LC Expiring Soon - {{ object.name }}</field>
            <field name="email_from">system@smartdistribution.com.bd</field>
            <field name="email_to">lc@smartdistribution.com.bd,finance@smartdistribution.com.bd</field>
            <field name="auto_delete" eval="False"/>
            <field name="body_html" type="html">
<![CDATA[
<div style="margin: 0px; padding: 0px; font-family: Arial, sans-serif;">
    <!-- Alert Header -->
    <table width="100%" style="background-color: #9b59b6; padding: 15px;">
        <tr>
            <td style="text-align: center; color: #ffffff;">
                <h2 style="margin: 0;">📋 LC Expiry Alert</h2>
            </td>
        </tr>
    </table>

    <!-- Body -->
    <table width="100%" style="padding: 20px; background-color: #f9f9f9;">
        <tr>
            <td>
                <p>The following Letter of Credit is expiring soon:</p>

                <!-- LC Details -->
                <table width="100%" style="background-color: #ffffff; border: 1px solid #ddd; border-radius: 5px; margin: 20px 0;">
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>LC Number:</strong></td>
                        <td style="padding: 10px;">${object.name}</td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>Supplier:</strong></td>
                        <td style="padding: 10px;">${object.supplier_id.name}</td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>LC Value:</strong></td>
                        <td style="padding: 10px;">USD ${'{:,.2f}'.format(object.amount)}</td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>Expiry Date:</strong></td>
                        <td style="padding: 10px; color: #e74c3c;"><strong>${object.expiry_date.strftime('%d-%b-%Y') if object.expiry_date else 'N/A'}</strong></td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>Days Until Expiry:</strong></td>
                        <td style="padding: 10px; color: #f39c12;"><strong>${(object.expiry_date - datetime.date.today()).days if object.expiry_date else 'N/A'} days</strong></td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; background-color: #f5f5f5;"><strong>Status:</strong></td>
                        <td style="padding: 10px;">${object.state}</td>
                    </tr>
                </table>

                <p><strong>Required Actions:</strong></p>
                <ul>
                    <li>Review shipment status with supplier</li>
                    <li>If shipment delayed, request LC amendment</li>
                    <li>Coordinate with issuing bank if extension needed</li>
                </ul>
            </td>
        </tr>
    </table>
</div>
]]>
            </field>
        </record>

    </data>
</odoo>
```

### 3.7 Payment Due Reminder Template

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ========== TPL-009: PAYMENT DUE REMINDER ========== -->

        <record id="sd_email_template_payment_reminder" model="mail.template">
            <field name="name">Payment Due Reminder</field>
            <field name="model_id" ref="account.model_account_move"/>
            <field name="subject">Payment Reminder - Invoice {{ object.name }}</field>
            <field name="email_from">accounts@smartdistribution.com.bd</field>
            <field name="email_to">{{ object.partner_id.email }}</field>
            <field name="auto_delete" eval="True"/>
            <field name="body_html" type="html">
<![CDATA[
<div style="margin: 0px; padding: 0px; font-family: Arial, sans-serif;">
    <!-- Header -->
    <table width="100%" style="background-color: #3498db; padding: 15px;">
        <tr>
            <td style="text-align: center; color: #ffffff;">
                <h2 style="margin: 0;">💳 Payment Reminder</h2>
            </td>
        </tr>
    </table>

    <!-- Body -->
    <table width="100%" style="padding: 20px; background-color: #f9f9f9;">
        <tr>
            <td>
                <p>Dear <strong>${object.partner_id.name}</strong>,</p>

                <p>This is a friendly reminder that your payment for the following invoice is due soon:</p>

                <!-- Invoice Summary -->
                <table width="100%" style="background-color: #ffffff; border: 1px solid #ddd; border-radius: 5px; margin: 20px 0; text-align: center;">
                    <tr>
                        <td style="padding: 20px;">
                            <p style="margin: 0; color: #666;">Invoice Number</p>
                            <p style="margin: 5px 0; font-size: 20px;"><strong>${object.name}</strong></p>
                        </td>
                        <td style="padding: 20px; border-left: 1px solid #ddd;">
                            <p style="margin: 0; color: #666;">Amount Due</p>
                            <p style="margin: 5px 0; font-size: 24px; color: #1e3a5f;"><strong>৳ ${'{:,.2f}'.format(object.amount_residual)}</strong></p>
                        </td>
                        <td style="padding: 20px; border-left: 1px solid #ddd;">
                            <p style="margin: 0; color: #666;">Due Date</p>
                            <p style="margin: 5px 0; font-size: 20px; color: #e74c3c;"><strong>${object.invoice_date_due.strftime('%d-%b-%Y') if object.invoice_date_due else ''}</strong></p>
                        </td>
                    </tr>
                </table>

                <p>Please arrange payment at your earliest convenience to avoid any late payment charges.</p>

                <p>If you have already made the payment, please disregard this reminder.</p>

                <p>Best regards,<br/>
                <strong>Accounts Department</strong><br/>
                Smart Distribution (Pvt.) Ltd</p>
            </td>
        </tr>
    </table>
</div>
]]>
            </field>
        </record>

    </data>
</odoo>
```

---

## 4. Automated Actions Configuration

### 4.1 Scheduled Actions for Alerts

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- AUTOMATED ACTIONS FOR EMAIL TRIGGERS          -->
        <!-- ============================================== -->

        <!-- ========== LOW STOCK ALERT SCHEDULER ========== -->

        <record id="sd_cron_low_stock_alert" model="ir.cron">
            <field name="name">SD: Low Stock Alert Check</field>
            <field name="model_id" ref="product.model_product_product"/>
            <field name="state">code</field>
            <field name="code">model.action_send_low_stock_alerts()</field>
            <field name="interval_number">1</field>
            <field name="interval_type">days</field>
            <field name="numbercall">-1</field>
            <field name="active" eval="True"/>
            <field name="nextcall" eval="(datetime.now() + relativedelta(days=1)).strftime('%Y-%m-%d 06:00:00')"/>
        </record>

        <!-- ========== NEAR-EXPIRY ALERT SCHEDULER ========== -->

        <record id="sd_cron_near_expiry_alert" model="ir.cron">
            <field name="name">SD: Near-Expiry Product Alert</field>
            <field name="model_id" ref="stock.model_stock_lot"/>
            <field name="state">code</field>
            <field name="code">model.action_send_expiry_alerts()</field>
            <field name="interval_number">1</field>
            <field name="interval_type">days</field>
            <field name="numbercall">-1</field>
            <field name="active" eval="True"/>
            <field name="nextcall" eval="(datetime.now() + relativedelta(days=1)).strftime('%Y-%m-%d 07:00:00')"/>
        </record>

        <!-- ========== LC EXPIRY ALERT SCHEDULER ========== -->

        <record id="sd_cron_lc_expiry_alert" model="ir.cron">
            <field name="name">SD: LC Expiry Alert</field>
            <field name="model_id" ref="model_sd_lc_management"/>
            <field name="state">code</field>
            <field name="code">model.action_send_lc_expiry_alerts()</field>
            <field name="interval_number">1</field>
            <field name="interval_type">days</field>
            <field name="numbercall">-1</field>
            <field name="active" eval="True"/>
            <field name="nextcall" eval="(datetime.now() + relativedelta(days=1)).strftime('%Y-%m-%d 08:00:00')"/>
        </record>

        <!-- ========== PAYMENT REMINDER SCHEDULER ========== -->

        <record id="sd_cron_payment_reminder" model="ir.cron">
            <field name="name">SD: Payment Due Reminder</field>
            <field name="model_id" ref="account.model_account_move"/>
            <field name="state">code</field>
            <field name="code">model.action_send_payment_reminders()</field>
            <field name="interval_number">1</field>
            <field name="interval_type">days</field>
            <field name="numbercall">-1</field>
            <field name="active" eval="True"/>
            <field name="nextcall" eval="(datetime.now() + relativedelta(days=1)).strftime('%Y-%m-%d 09:00:00')"/>
        </record>

        <!-- ========== OVERDUE ALERT SCHEDULER ========== -->

        <record id="sd_cron_overdue_alert" model="ir.cron">
            <field name="name">SD: Overdue Payment Alert</field>
            <field name="model_id" ref="account.model_account_move"/>
            <field name="state">code</field>
            <field name="code">model.action_send_overdue_alerts()</field>
            <field name="interval_number">1</field>
            <field name="interval_type">days</field>
            <field name="numbercall">-1</field>
            <field name="active" eval="True"/>
            <field name="nextcall" eval="(datetime.now() + relativedelta(days=1)).strftime('%Y-%m-%d 09:30:00')"/>
        </record>

    </data>
</odoo>
```

---

## 5. Email Server Configuration

### 5.1 Outgoing Mail Server

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- EMAIL SERVER CONFIGURATION                    -->
        <!-- ============================================== -->

        <!-- SMTP Server Configuration -->
        <record id="sd_smtp_server" model="ir.mail_server">
            <field name="name">Smart Distribution SMTP</field>
            <field name="smtp_host">smtp.smartdistribution.com.bd</field>
            <field name="smtp_port">587</field>
            <field name="smtp_encryption">starttls</field>
            <field name="smtp_user">noreply@smartdistribution.com.bd</field>
            <field name="smtp_pass">REPLACE_WITH_PASSWORD</field>
            <field name="sequence">10</field>
            <field name="active" eval="True"/>
        </record>

    </data>
</odoo>
```

---

## 6. Implementation Guidelines

### 6.1 Installation Steps

1. **Create Module Structure**
   ```
   smart_distribution_addons/sd_email_templates/
   ├── __manifest__.py
   ├── __init__.py
   ├── models/
   │   ├── __init__.py
   │   └── email_helpers.py
   └── data/
       ├── email_templates_sales.xml
       ├── email_templates_credit.xml
       ├── email_templates_inventory.xml
       ├── email_templates_lc.xml
       ├── email_templates_payment.xml
       ├── automated_actions.xml
       └── mail_server.xml
   ```

2. **Install Module**
   ```bash
   ./odoo-bin -c /etc/odoo/odoo.conf -u sd_email_templates -d smart_distribution
   ```

### 6.2 Verification Checklist

| Check | Expected |
|-------|----------|
| Templates Count | 11 templates |
| Scheduled Actions | 5 crons |
| SMTP Server | Configured |
| Test Send | Successful |

---

## 7. Appendices

### Appendix A: Template Quick Reference

| ID | Name | Trigger |
|----|------|---------|
| TPL-001 | SO Confirmation | SO Confirm |
| TPL-002 | Invoice | Invoice Post |
| TPL-003 | Credit Request | Credit Create |
| TPL-006 | Low Stock | Daily Cron |
| TPL-007 | Near Expiry | Daily Cron |
| TPL-008 | LC Expiry | Daily Cron |
| TPL-009 | Payment Due | Daily Cron |

### Appendix B: Related Documents

| Document ID | Document Name |
|-------------|---------------|
| CFG-001 | Odoo Configuration |
| CFG-004 | System Parameters |
| ODOO-006 | Sequences |

---

## Document Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-02-05 | SD ERP Team | Initial document creation |

---

*End of Document - ODOO-007: Email Templates Configuration*
