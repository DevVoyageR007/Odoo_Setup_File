# TRAIN-002: Video Training Scripts

## Smart Distribution UniERP Ver 19.00 Implementation

---

**Document Information**

| Field | Value |
|-------|-------|
| **Document ID** | TRAIN-002 |
| **Document Title** | Video Training Scripts |
| **Phase** | Phase 6 - Training & Knowledge Transfer |
| **Version** | 1.0 |
| **Status** | Draft |
| **Date** | February 2026 |

---

**Document History**

| Version | Date | Author | Description |
|---------|------|--------|-------------|
| 1.0 | 2026-02-04 | Unisoft Solutions | Initial creation of video training scripts |

> **v2.0 Note:** References to "credit control" in these scripts refer to functionality now provided by OCA `account_credit_control` + `partner_credit_limit` modules (not a custom `sd_credit_control` module). Approval workflows use OCA `base_tier_validation`. Product expiry tracking uses native Odoo 19 `product_expiry`. Video producers should ensure on-screen module names reflect the OCA modules.

---

**Table of Contents**

1. [Video Production Guidelines](#1-video-production-guidelines)
2. [Sales Module Videos](#2-sales-module-videos)
3. [Purchase Module Videos](#3-purchase-module-videos)
4. [LC Management Videos](#4-lc-management-videos)
5. [Landing Cost Videos](#5-landing-cost-videos)
6. [Inventory Videos](#6-inventory-videos)
7. [Manufacturing Videos](#7-manufacturing-videos)
8. [Accounting Videos](#8-accounting-videos)
9. [HR Videos](#9-hr-videos)
10. [Mobile App Videos](#10-mobile-app-videos)
11. [General Videos](#11-general-videos)

---

# 1. VIDEO PRODUCTION GUIDELINES

## 1.1 Overview

This section establishes the standards and guidelines for producing high-quality video training content for the Smart Distribution ERP implementation. Following these guidelines ensures consistency, professionalism, and optimal learning outcomes across all training videos.

## 1.2 Recording Tools

### 1.2.1 Recommended Software

**Primary: OBS Studio (Free)**
- Version: 30.0 or later
- Platform: Windows 11 / Ubuntu 24.04 LTS
- Download: https://obsproject.com

**OBS Configuration Settings:**
```
Output Mode: Advanced
Recording Format: MKV (remux to MP4 after recording)
Video Bitrate: 8000 Kbps (1080p)
Audio Bitrate: 320 Kbps
Encoder: x264 (CPU) or NVENC (NVIDIA GPU)
Keyframe Interval: 2 seconds
```

**Secondary: Camtasia Studio (Licensed)**
- Version: 2024 or later
- Use for: Advanced editing, annotations, quizzes
- Recommended for: LC Management and complex workflow videos

### 1.2.2 Hardware Requirements

| Component | Minimum Specification | Recommended |
|-----------|---------------------|-------------|
| CPU | Intel i5 / Ryzen 5 | Intel i7 / Ryzen 7 |
| RAM | 16 GB | 32 GB |
| Storage | 500 GB SSD | 1 TB NVMe SSD |
| Microphone | USB Headset | Condenser Microphone |
| Webcam | 720p | 1080p |
| Second Monitor | Optional | Recommended |

### 1.2.3 Audio Equipment

**Microphone Options:**
1. **Entry Level:** Logitech H390 USB Headset (BDT 3,500)
2. **Professional:** Audio-Technica AT2020USB+ (BDT 25,000)
3. **Premium:** Shure SM7B with Audio Interface (BDT 75,000)

**Audio Settings:**
- Sample Rate: 48 kHz
- Bit Depth: 24-bit
- Noise Floor: Below -60 dB
- Peak Levels: -6 dB to -3 dB
- Room Treatment: Minimal echo, soft furnishings

## 1.3 Video Format Specifications

### 1.3.1 Technical Specifications

| Parameter | Standard Setting |
|-----------|------------------|
| **Resolution** | 1920x1080 (Full HD) |
| **Frame Rate** | 30 fps (constant) |
| **Aspect Ratio** | 16:9 |
| **Color Space** | Rec. 709 |
| **Video Codec** | H.264 |
| **Audio Codec** | AAC |
| **Container** | MP4 |
| **File Naming** | SD_ERP_Video_XX_Module_Title_v1.0.mp4 |

### 1.3.2 Recording Environment

**Screen Setup:**
- Browser: Google Chrome or Firefox (latest version)
- Browser Zoom: 100% (no scaling)
- Odoo Interface: Default theme
- Resolution: 1920x1080 @ 100% scaling
- Hide desktop icons during recording
- Close notifications and pop-ups

**Sample Data:**
- Use consistent demo database
- Pre-populate with realistic Bangladesh business data
- Use fictitious but realistic company names
- All amounts in BDT (৳)

## 1.4 Audio Quality Standards

### 1.4.1 Voice Recording Guidelines

**Before Recording:**
- [ ] Test microphone levels
- [ ] Record in quiet environment
- [ ] Turn off fans, AC, or other noise sources
- [ ] Have water nearby
- [ ] Prepare script and practice

**During Recording:**
- Maintain consistent distance from microphone (15-20 cm)
- Speak clearly at moderate pace (130-150 words per minute)
- Use natural, conversational tone
- Pause 2-3 seconds between major sections
- Re-record sections with mistakes immediately

**Post-Recording:**
- Normalize audio to -3 dB peak
- Apply noise reduction (if needed)
- Remove long pauses (>3 seconds)
- Ensure consistent volume across all videos

### 1.4.2 Script Writing Style

**Tone Guidelines:**
- Friendly and professional
- Use "you" and "we" (inclusive language)
- Avoid jargon without explanation
- Use active voice
- Keep sentences short and clear

**Example:**
```
❌ "The user shall navigate to the Sales module interface."
✅ "Let's click on Sales in the main menu."

❌ "It is important that data be entered accurately."
✅ "Make sure to enter accurate data - this helps avoid errors later."
```

## 1.5 Branding Guidelines

### 1.5.1 Video Intro/Outro

**Standard Intro (5 seconds):**
- Background: Smart Distribution brand colors (#1E3A5F - Navy Blue)
- Logo: Smart Distribution logo (centered, 3 seconds)
- Music: Upbeat instrumental (3 seconds, fade out)
- Text: "Smart Distribution ERP Training Series"

**Standard Outro (5 seconds):**
- Background: Gradient from Navy Blue to Light Blue
- Text: "Thank you for watching"
- Next video suggestion thumbnail
- Website: www.smartdistributionbd.com

### 1.5.2 Logo Placement

**During Video:**
- Position: Bottom-right corner
- Size: 150px width
- Opacity: 80%
- Safe margin: 20px from edges

**Watermark:**
- Subtle "SMART DISTRIBUTION" text
- Opacity: 10%
- Position: Diagonal across screen

### 1.5.3 Color Palette

| Element | Color | Hex Code |
|---------|-------|----------|
| Primary Brand | Navy Blue | #1E3A5F |
| Secondary | Light Blue | #4A90D9 |
| Accent | Orange | #E67E22 |
| Success | Green | #27AE60 |
| Warning | Yellow | #F1C40F |
| Error | Red | #E74C3C |
| Text | Dark Gray | #2C3E50 |
| Background | White | #FFFFFF |

## 1.6 Screen Annotation Guidelines

### 1.6.1 Visual Highlighting

**Mouse Cursor:**
- Use large, visible cursor (32px or larger)
- Highlight color: Orange (#E67E22)
- Click animations: Brief pulse on click
- Recommended tool: Mouse Pointer Highlight

**Click Indications:**
- Left Click: Brief red circle
- Right Click: Brief blue circle
- Double Click: Two rapid circles

### 1.6.2 Text Annotations

**Callout Boxes:**
- Font: Arial or Segoe UI, 24pt
- Background: Semi-transparent black (80% opacity)
- Text color: White
- Border radius: 8px
- Padding: 10px

**Arrow Indicators:**
- Color: Orange (#E67E22)
- Thickness: 3px
- Style: Solid with arrowhead
- Animation: Draw on effect

### 1.6.3 Zoom Guidelines

**When to Zoom:**
- Form fields requiring detailed input
- Small buttons or icons
- Data tables with important values
- Error messages or warnings

**Zoom Settings:**
- Zoom level: 150-200%
- Duration: 3-5 seconds
- Smooth transition in/out
- Return to full view after focus action

## 1.7 Caption/Subtitle Requirements

### 1.7.1 Caption Standards

**Technical Requirements:**
- Format: SRT (SubRip Subtitle)
- File naming: Same as video + .srt extension
- Encoding: UTF-8 (supports Bangla)
- Position: Bottom center
- Font: Arial, 24pt
- Background: Semi-transparent black box

**Content Guidelines:**
- Maximum 2 lines per caption
- Maximum 42 characters per line
- Display for minimum 1 second, maximum 7 seconds
- Sync with audio (±0.5 seconds acceptable)
- Include speaker identification when multiple speakers

### 1.7.2 Bangla Subtitles

For videos targeting Bangladesh users:
- Provide Bangla translation for all videos
- Use Unicode Bangla (UTF-8)
- Font: Kalpurush or Noto Sans Bengali
- Text direction: Left-to-right

## 1.8 Video Hosting Platforms

### 1.8.1 Primary: YouTube (Public Videos)

**Channel Setup:**
- Channel Name: Smart Distribution ERP Training
- Categories: Education, Science & Technology
- Privacy: Unlisted (accessible via link only)

**YouTube Settings:**
```
Visibility: Unlisted
Category: Education
Language: English (Bangla subtitles available)
License: Standard YouTube License
Comments: Disabled
Age Restriction: None
```

**SEO Optimization:**
- Title: "Smart Distribution ERP | Video XX: [Title]"
- Description: Include learning objectives and timestamps
- Tags: Odoo, ERP, Smart Distribution, Bangladesh, [Module Name]
- Thumbnail: Custom thumbnail with video number

### 1.8.2 Secondary: Internal LMS

**Platform:** Odoo eLearning Module
- Access: Restricted to Smart Distribution employees
- Authentication: Single Sign-On (SSO)
- Progress Tracking: Enabled
- Quizzes: Post-video assessments

**Features:**
- Video chapters for navigation
- Downloadable resources (PDF guides)
- Discussion forum per video
- Certificate of completion tracking

### 1.8.3 Backup Storage

**Google Drive:**
- Folder: Smart Distribution ERP Training Videos
- Sharing: Organization-only access
- Quality: Original files (not YouTube compressed)

**Local Server:**
- Path: \\server\training\videos\
- Backup: Daily incremental, weekly full
- Retention: 1 year

## 1.9 Video Production Workflow

### 1.9.1 Pre-Production Checklist

- [ ] Script finalized and approved
- [ ] Demo data prepared and tested
- [ ] Test environment configured
- [ ] Recording equipment tested
- [ ] Script printed or visible during recording
- [ ] Timer set for target duration

### 1.9.2 Production Checklist

- [ ] Screen resolution set to 1920x1080
- [ ] All notifications disabled
- [ ] OBS settings verified
- [ ] Audio levels tested
- [ ] Recording started
- [ ] Intro played
- [ ] Content recorded following script
- [ ] Outro played
- [ ] Recording stopped
- [ ] File saved with correct naming

### 1.9.3 Post-Production Checklist

- [ ] Raw video reviewed
- [ ] Unnecessary sections trimmed
- [ ] Audio normalized
- [ ] Annotations added
- [ ] Zoom effects applied
- [ ] Intro/outro added
- [ ] Subtitles created
- [ ] Final review completed
- [ ] Video exported in MP4 format
- [ ] Uploaded to YouTube and LMS

## 1.10 Quality Standards

### 1.10.1 Video Quality Checklist

**Visual Quality:**
- [ ] Resolution is 1080p
- [ ] Frame rate is consistent (30fps)
- [ ] No pixelation or compression artifacts
- [ ] Text is readable (minimum 12pt)
- [ ] Colors are accurate to brand
- [ ] No visual distractions (desktop icons, notifications)

**Audio Quality:**
- [ ] Clear narration without background noise
- [ ] Consistent volume throughout
- [ ] No audio clipping or distortion
- [ ] Background music (if any) doesn't overpower voice
- [ ] Sync between audio and video

**Content Quality:**
- [ ] Script followed accurately
- [ ] All steps demonstrated clearly
- [ ] No missing or skipped content
- [ ] Duration within target range (±1 minute)
- [ ] Call to action included

### 1.10.2 Review Process

**First Review:** Technical editor checks quality
**Second Review:** Subject matter expert verifies accuracy
**Final Review:** Project manager approves for release

---


# 2. SALES MODULE VIDEOS

---

## Video 1: Introduction to Sales Module

**Duration:** 10 minutes
**Target Audience:** Sales team, Sales managers, New users
**Prerequisites:** None (first video in series)
**Learning Objectives:**
1. Understand the purpose and scope of the Sales module
2. Navigate the Sales module interface
3. Identify key features and components
4. Understand the sales workflow in the system

### NARRATION SCRIPT

[00:00-00:30] Introduction
"Welcome to the Smart Distribution ERP Training Series. I'm your trainer, and in this video, we'll explore the Sales module - one of the most important modules for our business. Whether you're a salesperson creating quotations or a manager reviewing performance, this module is essential for your daily work."

[00:30-01:30] What is the Sales Module?
"The Sales module in our ERP system is a comprehensive tool designed to manage our entire sales process - from the first contact with a potential customer to receiving payment and beyond. Think of it as your digital command center for everything related to sales at Smart Distribution.

Our system is built on Odoo 19 Community Edition, customized specifically for our FMCG import and distribution business here in Bangladesh. This means it handles our unique requirements like Area-Block-Territory management, credit control, and integration with our import operations."

[01:30-03:00] Dashboard Overview
"Let's start by looking at the main Sales dashboard. When you click on 'Sales' in the main menu, you'll see this overview screen. Let me walk you through each section.

At the top, we have the KPI cards showing key metrics - Quotations to Send, Quotations to Confirm, Orders to Invoice, and Orders to Upsell. These numbers update in real-time, giving you a quick snapshot of your priorities.

Below that, you'll see various graphs and charts. The sales revenue graph shows your performance over time. You can filter this by date range, salesperson, or team using the filters at the top.

On the right side, we have the 'My Activities' panel showing your upcoming calls, meetings, and tasks. This integrates with the CRM module, so all your customer interactions are in one place."

[03:00-05:00] Main Menu Navigation
"Now let's explore the main menu items under Sales. I'll click on each one to show you what they do.

First, we have 'Orders' - this is where you'll spend most of your time. Under Orders, you'll find Quotations, Orders, and Customers. Quotations are draft proposals you're preparing for customers. Once a quotation is confirmed, it becomes a Sales Order. And of course, Customers is your customer database.

Next is 'To Invoice' - this shows all orders that are ready to be billed. This helps ensure no delivered orders are left uninvoiced.

The 'Products' section lets you browse our product catalog, manage prices, and check stock availability. As a salesperson, you can view products but only managers can edit prices.

'Reporting' gives you access to various sales reports - sales analysis, salesperson performance, product sales, and more. We'll cover reporting in detail in a later video."

[05:00-07:00] The Sales Workflow
"Let me explain the typical sales workflow in our system. Understanding this flow will help you know where you are in the process at any time.

Step 1: Lead or Opportunity - This comes from the CRM module. When a potential customer shows interest, they're recorded as a lead.

Step 2: Quotation - You create a formal price quote for the customer. This includes products, quantities, prices, and terms.

Step 3: Follow-up - You send the quotation to the customer and follow up. Our system can send emails directly.

Step 4: Order Confirmation - When the customer accepts, you confirm the quotation, which creates a Sales Order.

Step 5: Delivery - The warehouse team processes the delivery based on the sales order.

Step 6: Invoicing - After delivery, you create an invoice and send it to the customer.

Step 7: Payment - The customer makes payment, which is recorded in the system.

Step 8: Follow-up - You continue to manage the relationship for repeat business.

Our system tracks each step automatically, so you always know the status of every deal."

[07:00-08:30] Key Features for Smart Distribution
"Now, let me highlight some features specifically designed for our business.

Area-Block-Territory System: Our customers are organized by geography - Areas contain Blocks, Blocks contain Territories. This helps with sales planning and territory management.

Credit Control: The system automatically checks customer credit limits before confirming orders. This protects us from bad debts.

Multi-Price Lists: We have different prices for different customer categories - distributors, retailers, supermarkets, etc. The system applies the correct price automatically.

Product Availability: Before confirming an order, you can check real-time stock across all three of our warehouses.

Mobile App Integration: Our field sales team can create orders on their phones, which sync with the main system.

These features work together to make your sales work more efficient and accurate."

[08:30-09:30] User Interface Tips
"Before we finish, let me share some interface tips that will help you work faster.

The search bar at the top of every list view lets you quickly find records. You can search by name, reference number, or any visible field.

The Filters button lets you narrow down what you're viewing. For example, you can filter quotations by status, date, or salesperson.

The Group By option organizes your data. Try grouping quotations by status to see what's in draft versus what's sent.

The Favorites menu lets you save your commonly used filters and views.

Use the breadcrumb navigation at the top to move back to previous screens.

And remember - whenever you see a question mark icon, you can click it for help about that specific field."

[09:30-10:00] Call to Action and Next Steps
"Great! You now have an overview of the Sales module. In our next video, we'll dive deeper and learn how to create a new customer in the system. That's an essential skill since every sale starts with a customer record.

Before watching the next video, take a moment to explore the Sales dashboard yourself. Click around, look at the different menu options, and get familiar with the layout. Don't worry about making changes - your user account is set up with appropriate permissions.

Thank you for watching, and I'll see you in Video 2!"

### SCREEN ACTIONS

[00:30] Click on "Sales" in main menu
[00:45] Hover over KPI cards at top of dashboard
[01:15] Scroll down to show graphs and charts
[01:45] Click on "Quotations" under Orders menu
[02:15] Click back to Dashboard
[02:30] Click on "Customers" under Orders menu
[02:50] Return to Dashboard
[03:00] Click on "Orders" in submenu
[03:30] Click on "To Invoice"
[03:50] Click on "Products"
[04:15] Click on "Reporting" section
[04:45] Return to Dashboard
[05:00] Open a sample quotation to show workflow
[05:30] Show status bar on quotation form
[06:00] Demonstrate email sending feature
[06:30] Show delivery order linked to sales order
[07:00] Click on a customer record to show Area/Block/Territory
[07:30] Show credit limit field on customer form
[07:50] Show price list field
[08:15] Demonstrate product availability check
[08:30] Type "ABC" in search bar
[08:45] Click Filters button and show options
[08:55] Click Group By button
[09:00] Save a filter to Favorites

### VISUAL CUES

- [00:35] Highlight Sales menu item with orange box
- [00:50] Use zoom effect on KPI cards
- [01:45] Red arrow pointing to Quotations link
- [05:15] Highlight status bar with green box
- [07:10] Zoom on Area/Block/Territory fields
- [07:35] Circle credit limit amount in red
- [08:35] Highlight search bar with pulsing effect

### KEY POINTS TO EMPHASIZE

1. The Sales module integrates with CRM, Inventory, and Accounting
2. Real-time data helps you make informed decisions
3. The Area-Block-Territory system is unique to Smart Distribution
4. Credit control protects the company from bad debts
5. Always check product availability before promising delivery

### COMMON MISTAKES TO WARN

- Don't confuse Quotations with Sales Orders
- Remember that changes to confirmed orders require manager approval
- Always verify customer details before sending quotations

### CALL TO ACTION

"Watch Video 2 to learn how to create a new customer. Practice navigating the Sales module in the demo environment before proceeding."

### RESOURCES

- Related videos: Video 2 (Creating Customers)
- User manual reference: Chapter 3 - Sales Module Overview
- Practice exercise: Navigate to each menu item and identify 3 features
- Demo environment: https://demo.smartdistributionbd.com

---

## Video 2: Creating a New Customer

**Duration:** 8 minutes
**Target Audience:** Sales team, Sales administrators
**Prerequisites:** Video 1 - Introduction to Sales Module
**Learning Objectives:**
1. Create a new customer record accurately
2. Understand required vs. optional fields
3. Configure Area, Block, and Territory correctly
4. Set appropriate credit limits

### NARRATION SCRIPT

[00:00-00:30] Introduction
"Hello and welcome back to the Smart Distribution ERP Training Series. In this video, we'll learn how to create a new customer in our system. Creating accurate customer records is crucial - it ensures smooth order processing, proper credit control, and correct delivery routing. Let's get started!"

[00:30-01:30] Accessing the Customer Form
"To create a new customer, we navigate to Sales → Orders → Customers. This opens the customer list view. You'll see all our existing customers here.

Now, to create a new one, click the 'Create' button in the top-left corner. This opens a blank customer form. Notice the form is organized into several tabs - we'll go through each one.

Before we start filling in information, let me mention that our system has automatic duplicate checking. If you enter a company name or phone number that already exists, the system will warn you. This prevents duplicate customer records."

[01:30-03:00] Filling in Basic Information
"Let's start with the basic information at the top of the form.

First, we have the customer Name. This should be the official business name as it appears on trade license or VAT registration. For individuals, use their full name.

Below that is the Company Type. Select 'Company' for businesses, 'Individual' for personal customers. Most of our customers are companies.

The Address section is very important. Enter the full street address, including house/building number, road name, area, and city. This address will be used for deliveries, so accuracy is critical.

For Bangladesh customers, the system has separate fields for Area, Block, and Territory. These are dropdown menus - you must select from the predefined list. Don't type free text here, as this affects our delivery routing and sales reporting.

Let me show you how to select these. First, click on the Area dropdown. You'll see options like Dhaka North, Dhaka South, Chattogram, etc. Select the appropriate one. Then the Block dropdown will show blocks within that area. Finally, select the Territory. This hierarchy ensures proper sales territory assignment."

[03:00-04:30] Contact Information
"Now let's move to contact information. The main fields are:

Phone - Enter the primary contact number. This should be a mobile number for SMS notifications. Include the country code: +880 for Bangladesh.

Mobile - If different from phone, enter the mobile number here.

Email - This is crucial as quotations and invoices can be sent directly from the system to this email. Make sure it's accurate.

Website - Optional field for the customer's website.

Under the Contacts & Addresses tab, you can add multiple contacts for the same company. This is useful when you need to record different people - like the owner, the purchase manager, and the accounts payable contact. Click 'Add' to create additional contacts, and specify their role - Invoice Address, Delivery Address, or Contact.

You can also add multiple delivery addresses if the customer has multiple stores or branches. This is common for chain stores and supermarkets."

[04:30-05:45] Sales & Purchase Tab
"Click on the 'Sales & Purchase' tab. This contains important settings for how we do business with this customer.

Salesperson - This dropdown assigns the customer to a salesperson. Select the salesperson responsible for this customer. This assignment affects commission calculations and sales reporting.

Sales Team - Select the appropriate team, such as 'Dhaka Retail' or 'Corporate Sales.'

Company - If this customer belongs to a corporate group with multiple entities, you can link them here.

Payment Terms - This is critical. It determines when payment is due. Common options include:
- Immediate Payment
- 15 Days
- 30 Days
- 45 Days
- End of Following Month

Select the terms agreed with the customer. If you don't see the right terms, contact the finance team.

Price List - This determines the pricing level for this customer. Options include:
- Distributor Price
- Retail Price
- Supermarket Price
- Corporate Price

Select the appropriate price list. If unsure, check with your manager.

Currency - Usually BDT for local customers. For export customers, you might select USD or other currencies.

Fiscal Position - This handles tax settings. For most customers, leave this as 'Default.'"

[05:45-07:00] Credit Limit Configuration
"Now, the most important part for salespeople - the Credit Limit. This is found in the 'Accounting' tab.

Credit Limit - This is the maximum amount this customer can owe us at any time. It's set by the finance team based on credit checks and payment history. As a salesperson, you can view this but cannot change it without manager approval.

Total Receivable - This shows how much the customer currently owes us.

Available Credit - This is calculated automatically as Credit Limit minus Total Receivable. If this number is low or negative, you cannot create new orders until payment is received.

The system will automatically check credit limits when you try to confirm a sales order. If the order would exceed the available credit, you'll get a warning and the order will require manager approval.

Always check the Available Credit before visiting a customer or promising delivery. You can see this in the customer form or in the customer list view by adding the field to your view."

[07:00-08:00] Saving and Verification
"Before saving, let's review what we've entered. The system will validate some fields automatically:

- Email format must be correct
- Phone numbers should have proper format
- Required fields must be filled

Click 'Save' to create the customer record. The system will assign a customer code automatically, following our format: CUST-XXXX where XXXX is a sequential number.

After saving, I recommend you do two things:
1. Click the 'Smart Distribution' link to see how this customer appears in the system
2. Send a test email to verify the email address is correct

If you discover any errors after saving, you can edit the record by clicking 'Edit.'"

[08:00-08:30] Call to Action
"Excellent! You now know how to create a customer record. In the next video, we'll learn how to create a quotation for this customer - the first step in the sales process.

Before moving on, try creating a test customer in the demo environment. Use your own details or make up a fictitious company. This hands-on practice will help you remember the steps.

Thanks for watching, and see you in Video 3!"

### SCREEN ACTIONS

[00:35] Click Sales → Orders → Customers
[00:50] Click Create button
[01:15] Type customer name "ABC Trading Limited"
[01:30] Select Company Type = Company
[01:45] Enter address: House 45, Road 12, Banani
[02:00] Click Area dropdown, select "Dhaka North"
[02:15] Click Block dropdown, select "Banani"
[02:30] Click Territory dropdown, select "Banani Commercial"
[02:50] Enter phone: +8801712345678
[03:00] Enter email: abc@example.com
[03:15] Click Contacts & Addresses tab
[03:30] Click Add to add a contact
[03:50] Enter contact name and designation
[04:00] Click Sales & Purchase tab
[04:15] Select Salesperson from dropdown
[04:30] Select Payment Terms = 30 Days
[04:45] Select Price List = Retail Price
[05:00] Click Accounting tab
[05:15] Show Credit Limit field (read-only)
[05:30] Show Total Receivable and Available Credit
[05:45] Click Save button
[06:00] Show the saved customer record with assigned code
[06:15] Click Edit to show fields can be modified

### VISUAL CUES

- [00:55] Highlight Create button with orange pulse
- [01:20] Red arrow pointing to Name field
- [02:05] Zoom on Area/Block/Territory fields
- [02:50] Highlight phone number field
- [04:00] Highlight Salesperson dropdown
- [04:35] Highlight Payment Terms field
- [05:15] Zoom on Credit Limit section
- [05:50] Circle Save button with green

### KEY POINTS TO EMPHASIZE

1. Always use official business names
2. Area/Block/Territory must be selected from dropdown - no free text
3. Email addresses must be accurate for automated communications
4. Credit limits are controlled by finance - sales cannot modify
5. Available Credit = Credit Limit - Total Receivable

### COMMON MISTAKES TO WARN

- Don't create duplicate customers - check search first
- Don't enter free text in Area/Block/Territory fields
- Don't promise orders if Available Credit is insufficient
- Don't forget to assign a salesperson

### CALL TO ACTION

"Watch Video 3 to learn how to create quotations. Create a practice customer record before proceeding."

### RESOURCES

- Related videos: Video 3 (Creating Quotations), Video 1 (Introduction)
- User manual reference: Chapter 4 - Customer Management
- Practice exercise: Create 3 test customers in demo environment
- Support contact: sales-support@smartdistributionbd.com

---

## Video 3: Creating a Quotation

**Duration:** 12 minutes
**Target Audience:** Sales team
**Prerequisites:** Video 2 - Creating a New Customer
**Learning Objectives:**
1. Create accurate quotations quickly
2. Add products with correct quantities and prices
3. Apply discounts appropriately
4. Set validity dates and payment terms

### NARRATION SCRIPT

[00:00-00:30] Introduction
"Welcome back! In this video, we'll learn how to create a quotation - one of the most common tasks for our sales team. A quotation is a formal price proposal you send to customers. Getting this right is essential for winning business and ensuring smooth order processing. Let's dive in!"

[00:30-01:30] Starting a New Quotation
"To create a quotation, go to Sales → Orders → Quotations. This shows all quotations in the system. Now click the 'Create' button.

The quotation form opens with several sections. Let me walk you through each one from top to bottom.

At the very top, you'll see the quotation reference number - something like SO/2026/0001. This is automatically generated by the system. The 'Order Date' defaults to today, but you can change it if needed.

The most important field is the Customer. Click the dropdown and select the customer you're creating this quotation for. You can type part of the name to search quickly. Once you select the customer, many fields will auto-populate based on their master data."

[01:30-03:00] Customer Details and Terms
"When you select a customer, watch what happens. The system automatically fills in:

- Invoice Address - Pulled from the customer's accounting contact
- Delivery Address - Pulled from the customer's delivery address
- Payment Terms - From the customer's master record
- Price List - Applied automatically
- Salesperson - Assigned based on customer record

Review these fields to ensure they're correct. If the delivery address needs to be different for this specific order - perhaps the customer wants delivery to a different branch - you can change it using the dropdown.

Next, set the Expiration Date. This is the date until which your quotation is valid. For most products, we use 15-30 days. For products with volatile prices, you might set a shorter validity. The customer must confirm the order before this date.

The Quotation Template field lets you choose from pre-designed templates. For now, leave it as the default."

[03:00-06:00] Adding Products to the Quotation
"Now let's add products. This is done in the 'Order Lines' section. Click 'Add a product' to start.

A new line appears with several columns. Let me explain each one:

Product - Click this field and start typing the product name or code. The system will suggest matching products. For example, type ' wipes' and you'll see our SmartCare wet wipes products. Select the correct one.

Description - This auto-populates from the product master but you can edit it. Add any specific details the customer needs to know.

Quantity - Enter the quantity the customer wants. You can use the up/down arrows or type directly.

Unit of Measure (UoM) - This defaults to the product's default UOM. For most FMCG products, this will be 'Units' or 'Cartons.' Make sure you select the right one - selling by unit when you meant carton will cause major problems!

Unit Price - This auto-populates based on the customer's price list. However, you can override this if negotiated. Be careful - any price below the minimum margin will require manager approval.

Taxes - VAT and other taxes are calculated automatically based on product and customer settings.

Disc.% - If you're offering a discount, enter the percentage here. For example, enter 5 for a 5% discount. The system will calculate the discounted price.

Subtotal - This shows the line total (Quantity × Unit Price × (1 - Discount%)).

Let me add a few products to demonstrate. First, I'll add SmartCare Baby Wipes - 80 pcs pack, quantity 100 cartons. The unit price auto-fills based on the customer's retail price list. Then I'll add SmartCare Antibacterial Wipes, quantity 50 cartons."

[06:00-07:30] Discounts and Pricing
"Let's talk about discounts. Our discount policy has several levels:

Standard Discounts (0-5%) - Salespeople can apply up to 5% discount without approval. This covers normal volume discounts and competitive pricing.

Manager Approval (5-10%) - Discounts between 5% and 10% require your sales manager's approval. When you enter a discount in this range, the system will flag it for approval.

Executive Approval (10%+) - Discounts above 10% require approval from the Sales Director.

To apply a discount, simply enter the percentage in the 'Disc.%' column. The system will immediately recalculate the subtotal.

You can also apply discounts to the entire order. Look for the 'Discount' button at the bottom of the order lines section. Click it and you can apply a global discount percentage to the whole quotation."

[07:30-09:00] Additional Information
"Scroll down to see the additional sections. Click on 'Other Information' to expand it.

Here you'll find:

Salesperson - Confirm this is correct. It affects your sales statistics.

Sales Team - Confirms which team gets credit for this sale.

Company - For internal accounting.

Shipping Policy - This affects how deliveries are handled:
- Direct: Deliver in one shipment
- When all products are ready: Wait until everything is available
- Advanced: Custom rules

For FMCG, we usually use 'Direct' for fastest delivery.

Delivery Date - If the customer needs delivery by a specific date, enter it here. The warehouse team will prioritize accordingly.

Tags - You can add tags for internal organization. For example, 'Hot Lead' or 'Year-End Promotion.'

Terms and Conditions - This is important. It contains the legal terms that apply to this sale. The default terms are set company-wide, but you can add customer-specific terms here."

[09:00-10:30] Optional Products and Notes
"Let me show you two useful features. First, the 'Optional Products' tab. This lets you suggest additional products to the customer without including them in the main quotation total.

For example, if the customer is buying wet wipes, you might suggest adding air fresheners as an optional add-on. The customer can choose to include them or not.

Second, the 'Terms & Conditions' tab at the bottom lets you add custom terms for this specific quotation. Our standard terms are already included, but if you negotiated something special - like extended payment terms - add it here.

There's also a 'Customer Notes' field where you can record internal notes about this quotation. These notes don't appear on the printed quotation sent to the customer."

[10:30-11:30] Review and Save
"Before saving, let's review the quotation. Click the 'Preview' button to see how the quotation will look when sent to the customer.

The preview shows the formatted quotation with our company logo, all the products, quantities, prices, and total amount. Check that everything looks correct.

Click back to edit mode. Review these key points:
- Are all products correct?
- Are quantities accurate?
- Are prices correct with any discounts applied?
- Is the delivery address right?
- Is the expiration date appropriate?

When you're satisfied, click 'Save.' The system will save the quotation in 'Draft' status. You can come back and edit it as many times as needed before sending it to the customer."

[11:30-12:00] Call to Action
"Excellent work! You now know how to create a complete quotation. In the next video, we'll learn how to send this quotation to the customer and convert it to a sales order when they confirm.

Your homework: Create a practice quotation in the demo environment. Add at least 3 products, apply a small discount, and preview how it looks. This hands-on practice will make you confident when working with real customers.

See you in Video 4!"

### SCREEN ACTIONS

[00:35] Navigate to Sales → Orders → Quotations
[00:45] Click Create button
[01:00] Show auto-generated quotation number
[01:15] Click Customer dropdown, type "ABC", select customer
[01:30] Show auto-populated fields
[01:50] Change delivery address dropdown
[02:10] Set Expiration Date to 30 days from today
[02:30] Click Add a product in Order Lines
[02:45] Type "wipes" in product field, select product
[03:00] Show auto-populated description
[03:15] Change quantity to 100
[03:30] Show UoM dropdown options
[03:45] Show auto-populated unit price
[04:00] Add second product line
[04:30] Add third product line
[05:00] Show Order Lines table with multiple products
[05:30] Enter 5 in Disc.% field for first product
[05:45] Show recalculated subtotal
[06:00] Click Discount button for global discount
[06:30] Click Other Information tab
[06:45] Show Salesperson and Sales Team fields
[07:00] Show Shipping Policy dropdown
[07:15] Set Delivery Date
[07:45] Click Optional Products tab
[08:00] Add an optional product
[08:30] Click Terms & Conditions tab
[08:45] Add a customer note
[09:00] Click Preview button
[09:30] Show formatted quotation preview
[10:00] Click back to form
[10:15] Click Save button
[10:45] Show saved quotation in Draft status

### VISUAL CUES

- [00:50] Highlight Create button with green pulse
- [01:20] Red box around Customer field
- [01:35] Arrows showing auto-populated fields
- [02:50] Zoom on product dropdown search
- [03:15] Highlight quantity field
- [05:35] Circle discount field in orange
- [06:15] Show discount calculation formula popup
- [09:15] Highlight Preview button
- [09:45] Zoom on total amount in preview
- [10:25] Highlight Save button

### KEY POINTS TO EMPHASIZE

1. Customer details auto-populate but always verify
2. Check the delivery address - it might need to be different
3. Always set an expiration date
4. Discounts above 5% require manager approval
5. Preview before saving to catch errors

### COMMON MISTAKES TO WARN

- Don't forget to set the expiration date
- Check unit of measure - unit vs carton makes a big difference
- Verify prices auto-populated correctly for customer's price list
- Don't promise delivery dates without checking stock availability
- Remember that discounts above 5% need approval

### CALL TO ACTION

"Watch Video 4 to learn about converting quotations to sales orders. Practice creating quotations in the demo system."

### RESOURCES

- Related videos: Video 4 (Converting Quotations), Video 2 (Customers)
- User manual reference: Chapter 5 - Quotations and Sales Orders
- Practice exercise: Create 3 quotations with different products and discounts
- Price list reference: Available in shared drive

---

## Video 4: Converting Quotation to Sales Order

**Duration:** 8 minutes
**Target Audience:** Sales team
**Prerequisites:** Video 3 - Creating a Quotation
**Learning Objectives:**
1. Send quotations to customers via email
2. Process customer confirmations
3. Convert quotations to sales orders
4. Understand credit check process

### NARRATION SCRIPT

[00:00-00:30] Introduction
"Welcome back! In this video, we'll cover the next step in our sales process - converting a quotation into a confirmed sales order. This happens when the customer accepts our quotation and wants to proceed. Let's learn how to handle this smoothly."

[00:30-01:30] Sending Quotation to Customer
"Once you've created a quotation and saved it, the next step is to send it to the customer. There are two ways to do this:

First, you can send it by email directly from the system. Click the 'Send by Email' button. This opens an email composition window with the quotation automatically attached as a PDF.

The email template is pre-filled with a professional message, but you should personalize it. Add the customer's name, mention any specific points you discussed, and include your contact information for questions.

The quotation PDF includes our company letterhead, all the product details, pricing, terms, and validity date. It looks very professional and helps build trust.

After composing the email, click 'Send.' The system will email the quotation to the customer's email address on record. You'll see a confirmation that the email was sent.

Second, you can print the quotation if the customer wants a physical copy. Click the 'Print' button and select 'Quotation / Order.' This generates a PDF you can print or save.

Once sent, the quotation status automatically changes to 'Quotation Sent,' which helps you track follow-up activities."

[01:30-02:30] Following Up on Quotations
"After sending a quotation, it's important to follow up. Our system helps you track this.

In the quotation list view, you can filter by 'Quotation Sent' status to see all quotations waiting for customer response. The system also shows how many days have passed since sending.

When you follow up with the customer - whether by phone, email, or visit - record this activity. Click the 'Log activities' button at the top right of the quotation. Select the activity type - call, meeting, or email - and record what happened.

This creates a history of all interactions, which is valuable for future reference and for other team members who might need to follow up.

If the customer asks for changes to the quotation - different quantities, different products, or price negotiation - simply click 'Edit,' make the changes, and send the updated quotation again."

[02:30-04:00] Receiving Customer Confirmation
"When the customer decides to proceed with the order, you'll need to record their confirmation. In our system, there are several ways a quotation can be confirmed:

If the customer emails their purchase order or confirmation, you can attach it to the quotation record. Click the attachment icon at the top of the form and upload the file. This creates a permanent record of the confirmation.

If the customer calls to confirm, record this in the activities log with all the details - who confirmed, when, and what was agreed.

For some customers with established relationships, you might have standing approval to confirm orders up to certain amounts without explicit confirmation each time. Check with your manager about your authorization levels.

Once you have confirmation, it's time to convert the quotation to a sales order. This is a significant step because it commits inventory and triggers downstream processes."

[04:00-05:30] Converting to Sales Order - Credit Check
"Now let's convert this quotation to a sales order. Click the 'Confirm' button at the top of the quotation.

Here's where something important happens - the credit check. Our system automatically checks the customer's credit status before confirming the order.

The system calculates: Current outstanding amount + This order value = Total exposure

If this total is within the customer's approved credit limit, the order confirms immediately and the status changes to 'Sales Order.'

However, if the order would exceed the credit limit, you'll see a warning message. The system will tell you exactly how much credit is available and how much this order exceeds it.

In this case, you have a few options:
1. Contact the customer to request partial payment to free up credit
2. Request manager override if there's a valid business reason
3. Split the order into smaller deliveries spread over time
4. Cancel the order if credit cannot be extended

Credit control is crucial for our business health, so always take credit warnings seriously."

[05:30-06:30] What Happens After Confirmation
"Once the order is confirmed, several things happen automatically:

First, the status changes from 'Quotation' to 'Sales Order.' The reference number stays the same, but now it's a committed order, not just a proposal.

Second, the system checks inventory availability. It looks at current stock in all warehouses and determines if the ordered products are available. You'll see availability indicators on each order line - green for available, yellow for partially available, red for not available.

Third, the order appears in the warehouse team's dashboard as a delivery to process. They can see all confirmed orders and prioritize them based on delivery dates and customer importance.

Fourth, the customer's outstanding balance is updated to include this order amount. This affects their available credit for future orders.

Finally, if the order has products that need to be procured or manufactured, the system may create automatic purchase orders or manufacturing orders. This ensures we can fulfill the order even if stock isn't currently available."

[06:30-07:30] Managing Confirmed Orders
"After confirmation, you can still make certain changes to the order, but with restrictions.

Click 'Edit' to see what can be modified. Generally, you can:
- Change delivery date (if warehouse hasn't started processing)
- Add internal notes
- Update delivery address (if goods haven't shipped)

You cannot:
- Change products or quantities (requires cancel and recreate)
- Change pricing (requires manager approval)
- Change customer

If you need to cancel a confirmed order, click the 'Cancel' button. This reverses all the actions taken at confirmation - releasing inventory reservations and updating the customer's balance. However, cancellation should be done carefully and only with good reason.

There's also an 'Unlock' button that allows managers to make changes that are normally restricted. This requires special permissions."

[07:30-08:00] Call to Action
"Great! You now understand how to convert quotations to sales orders and the importance of credit control. In the next video, we'll learn about the delivery process - how goods move from our warehouses to the customer.

Practice exercise: Find a test quotation in the demo system and practice the confirmation process. Notice what happens to the status and availability indicators.

Thanks for watching, and see you in Video 5!"

### SCREEN ACTIONS

[00:45] Click Send by Email button
[01:00] Show email composition window
[01:15] Show attached PDF quotation
[01:30] Click Send button
[01:50] Show status change to "Quotation Sent"
[02:00] Navigate to quotation list view
[02:15] Filter by "Quotation Sent" status
[02:30] Click Log activities button
[02:45] Select "Call" activity type
[03:00] Click attachment icon to upload file
[03:30] Click Confirm button
[03:45] Show credit check calculation popup
[04:00] Show warning for credit limit exceeded
[04:30] Show order confirmation success
[04:50] Show status change to "Sales Order"
[05:10] Show availability indicators (green/yellow/red)
[05:40] Show order in warehouse dashboard
[06:00] Click Edit to show editable fields
[06:30] Click Cancel button (don't confirm cancellation)
[06:50] Show Unlock button for managers

### VISUAL CUES

- [00:50] Highlight Send by Email button
- [01:20] Circle attachment icon
- [02:00] Highlight status change indicator
- [03:40] Zoom on credit check popup
- [04:05] Highlight warning message in red
- [04:55] Show status badge changing color
- [05:15] Highlight availability indicators with color coding
- [06:10] Highlight editable vs non-editable fields

### KEY POINTS TO EMPHASIZE

1. Always send quotations professionally via email or print
2. Record all follow-up activities for tracking
3. Credit check happens automatically at confirmation
4. Confirmed orders commit inventory and affect customer balance
5. Changes to confirmed orders are restricted

### COMMON MISTAKES TO WARN

- Don't confirm orders without verifying customer credit status
- Don't ignore credit limit warnings without following proper procedure
- Remember that confirming an order commits company resources
- Document customer confirmations for dispute resolution

### CALL TO ACTION

"Watch Video 5 to learn about processing deliveries. Practice confirming quotations in the demo environment."

### RESOURCES

- Related videos: Video 5 (Processing Deliveries), Video 3 (Quotations)
- User manual reference: Chapter 5 - Order Confirmation
- Practice exercise: Confirm 2 test quotations and observe the changes
- Credit policy document: Available on company portal

---

## Video 5: Processing a Delivery

**Duration:** 10 minutes
**Target Audience:** Sales team, Warehouse team
**Prerequisites:** Video 4 - Converting Quotation to Sales Order
**Learning Objectives:**
1. Understand the delivery workflow
2. Create and manage delivery orders
3. Handle partial deliveries and backorders
4. Track delivery status

### NARRATION SCRIPT

[00:00-00:30] Introduction
"Hello and welcome! In this video, we'll explore the delivery process - how products move from our warehouses to our customers. Understanding this process helps salespeople set accurate delivery expectations and warehouse staff process orders efficiently. Let's begin!"

[00:30-02:00] The Delivery Workflow Overview
"Once a sales order is confirmed, the delivery process begins. Let me explain the workflow.

Step 1: Sales Order Confirmed - When you confirm a sales order, the system automatically creates a Delivery Order. This is an internal document that tells the warehouse what to pick and ship.

Step 2: Delivery Order Created - The delivery order appears in the warehouse dashboard with all the details: which products, how many, from which warehouse, and delivery address.

Step 3: Picking - Warehouse staff pick the products from the shelves. They scan barcodes or manually confirm each item.

Step 4: Packing - Products are packed appropriately for transport - cartons, pallets, etc.

Step 5: Dispatch - The delivery is loaded onto the vehicle and dispatched to the customer.

Step 6: Delivery - The customer receives the goods and signs the delivery note.

Step 7: Completion - The delivery order is validated in the system, completing the process.

Throughout this process, the system tracks the status so salespeople can answer customer questions about delivery status."

[02:00-03:30] Viewing Delivery Orders
"Let's see how to access and view delivery orders. There are two main ways:

First, from the sales order. Open any confirmed sales order and look for the 'Delivery' smart button at the top. It shows how many delivery orders are linked to this order. Click it to see the delivery details.

Second, go to the Inventory module and select Operations → Deliveries. This shows all delivery orders in the system, regardless of which sales order they came from.

The delivery order form shows:
- Source Document - The sales order number
- Delivery Address - Where goods are going
- Scheduled Date - When delivery is planned
- Operation Type - Usually 'Delivery Orders'
- Products to Deliver - List with quantities

The status bar at the top shows the current stage: Draft → Waiting → Ready → Done

'Waiting' means we're waiting for products to be available. 'Ready' means products are picked and ready to go. 'Done' means delivery is complete."

[03:30-05:00] Processing the Delivery (Warehouse View)
"Now let's see how warehouse staff process a delivery. This is typically done using barcode scanners or the mobile interface.

First, the warehouse manager reviews pending deliveries and assigns them to pickers. They consider factors like delivery priority, route optimization, and product availability.

When a picker starts working on a delivery, they open the delivery order and click 'Check Availability.' This confirms that the requested products are actually in stock.

Then they click 'Validate' to start the picking process. The system generates a picking list - either printed or displayed on a mobile device.

The picker goes to each location, finds the product, and confirms the quantity. If using barcodes, they scan each item. If manual, they enter the quantity picked.

Let me demonstrate. I'll click 'Edit' on a delivery line and enter the quantity actually picked. If we can fulfill the full quantity, I enter the full amount. If there's a shortage, I enter what's actually available."

[05:00-06:30] Partial Deliveries and Backorders
"Sometimes, we can't deliver the full quantity at once. This could be due to stock shortages or the customer requesting partial delivery. Here's how to handle it.

When validating the delivery, if the picked quantity is less than the ordered quantity, the system will ask what to do.

Option 1: Create Backorder - This delivers what you have now and creates a new delivery order for the remaining quantity. Use this when the rest will be available soon.

Option 2: No Backorder - This delivers what you have and cancels the remaining quantity. Use this when the customer agreed to take what was available.

Let's say we ordered 100 cartons but only have 80 in stock. I'd enter 80 as the done quantity. When I validate, I select 'Create Backorder.' The system delivers 80 now and creates a new delivery for the remaining 20.

The sales order will show both deliveries, and the customer invoice will reflect the actual delivered quantities."

[06:30-07:30] Delivery Validation and Completion
"Once all products are picked and loaded, the delivery is ready to be validated.

In the delivery order form, review all the lines to ensure quantities are correct. Check that the delivery address is correct and any special instructions are noted.

Click the 'Validate' button. This completes the delivery in the system and triggers several actions:

1. Stock levels are reduced in the warehouse
2. The sales order status updates to show delivery is complete
3. The system marks the order as 'Ready to Invoice'
4. If partial delivery, backorders are created

The system generates a Delivery Note (also called Delivery Challan in Bangladesh) which accompanies the goods. This document shows what was delivered and requires the customer's signature as proof of receipt.

After physical delivery, the signed delivery note should be scanned and attached to the delivery order record for future reference."

[07:30-08:30] Tracking Delivery Status
"As a salesperson, customers will often ask about their delivery status. Here's how to check:

From the sales order, click the Delivery smart button. The delivery order shows the current status:
- Draft: Not yet started
- Waiting: Awaiting stock availability
- Ready: Picked and ready for dispatch
- Done: Delivered

You can also see the scheduled delivery date. If there's a delay, this might need to be updated.

In the Inventory module, the Warehouse Analysis reports show delivery performance metrics - on-time delivery rates, average delivery times, etc.

If a customer reports missing or damaged items, this should be recorded immediately. Create a return or note the issue in the delivery record so it can be investigated and resolved."

[08:30-09:30] Integration with Invoicing
"Deliveries and invoicing are closely linked in our system.

By default, our policy is 'Delivered Quantities' - we invoice only what was actually delivered. This is standard for FMCG distribution in Bangladesh.

When a delivery is validated, the sales order becomes available for invoicing. The salesperson or accounting team can then create the invoice based on the delivered quantities.

If there were partial deliveries, the system tracks what's been delivered and what's still pending. You can create invoices for each partial delivery or wait and invoice everything together - this depends on your agreement with the customer.

The system also supports 'Ordered Quantities' invoicing for special cases where we invoice before delivery, but this requires special configuration and approval.

In the next video, we'll learn about creating invoices in detail."

[09:30-10:00] Call to Action
"Excellent! You now understand the complete delivery workflow. This knowledge helps you set accurate customer expectations and track order progress effectively.

In the next video, we'll learn about creating and sending invoices - the final step in completing a sale.

Practice exercise: In the demo system, find a confirmed sales order and trace it through to delivery. Check the delivery order status and see how it connects to the sales order.

Thanks for watching, and see you in Video 6!"

### SCREEN ACTIONS

[00:45] Open a confirmed sales order
[00:55] Click Delivery smart button
[01:10] Show delivery order form
[01:30] Navigate to Inventory → Operations → Deliveries
[01:50] Show list of all delivery orders
[02:20] Click on a delivery order to open
[02:45] Show status bar (Draft → Waiting → Ready → Done)
[03:15] Click Check Availability button
[03:30] Click Validate button
[03:50] Show picking list view
[04:15] Edit a delivery line to enter picked quantity
[04:45] Enter partial quantity (80 instead of 100)
[05:00] Click Validate with partial quantity
[05:15] Show backorder creation dialog
[05:30] Select "Create Backorder"
[05:45] Show original and backorder delivery orders
[06:15] Click Validate to complete delivery
[06:30] Show stock reduction notification
[06:45] Generate and show Delivery Note PDF
[07:00] Return to sales order, show Ready to Invoice status
[07:30] Show Warehouse Analysis reports
[07:50] Click Create Invoice button preview

### VISUAL CUES

- [00:55] Highlight Delivery smart button
- [01:15] Zoom on delivery order number
- [02:30] Highlight status bar progression
- [03:25] Circle Check Availability button
- [04:25] Highlight quantity field being edited
- [05:15] Zoom on backorder dialog
- [05:50] Show split between two delivery orders
- [06:50] Highlight Ready to Invoice badge

### KEY POINTS TO EMPHASIZE

1. Delivery orders are created automatically from confirmed sales orders
2. Always validate actual picked quantities
3. Handle partial deliveries by creating backorders
4. Signed delivery notes are proof of delivery
5. Invoicing is based on delivered quantities

### COMMON MISTAKES TO WARN

- Don't validate deliveries without confirming actual quantities picked
- Remember to handle backorders for partial deliveries
- Don't forget to get signed delivery notes from customers
- Always check delivery address before dispatch

### CALL TO ACTION

"Watch Video 6 to learn about invoicing. Practice tracking deliveries in the demo system."

### RESOURCES

- Related videos: Video 6 (Invoicing), Video 4 (Sales Orders)
- User manual reference: Chapter 6 - Delivery Management
- Practice exercise: Process a complete delivery from sales order to validation
- Warehouse procedures: Available from warehouse manager

---

## Video 6: Creating and Sending Invoices

**Duration:** 10 minutes
**Target Audience:** Sales team, Accounting team
**Prerequisites:** Video 5 - Processing a Delivery
**Learning Objectives:**
1. Create accurate invoices from sales orders
2. Understand invoice terms and due dates
3. Send invoices to customers professionally
4. Track invoice status

### NARRATION SCRIPT

[00:00-00:30] Introduction
"Welcome back to our training series! In this video, we'll cover invoicing - creating bills for our customers and ensuring we get paid for our sales. This is a critical step that bridges sales and accounting. Let's learn how to do it right!"

[00:30-02:00] Understanding the Invoicing Process
"In our business, we follow the standard practice of invoicing based on delivered quantities. This means we only bill customers for what they actually received.

The invoicing process starts after delivery is complete. When warehouse staff validate a delivery order, the sales order status changes to 'To Invoice,' indicating it's ready for billing.

There are several ways to create invoices:

1. From the Sales Order - Open the delivered sales order and click 'Create Invoice.' This is the most common method for salespeople.

2. Batch Invoicing - Accounting staff can create invoices for multiple orders at once using the 'To Invoice' filter in the sales order list.

3. Automatic Invoicing - For some regular customers, invoices can be generated automatically on a schedule (weekly or monthly).

In this video, we'll focus on the standard method - creating an invoice from a sales order."

[02:00-03:30] Creating an Invoice
"Let's create an invoice. I'll start from a sales order that has been delivered.

Open the sales order and look at the top. You'll see an 'Create Invoice' button. Before clicking it, review the order to ensure delivery is complete and all details are correct.

Click 'Create Invoice.' A dialog appears asking what you want to invoice. The options are:

- Regular Invoice - This is the standard option. It creates a standard customer invoice for the delivered quantities.
- Down Payment - Use this when the customer paid a deposit upfront and you need to deduct it.
- Deduction - For applying credits or adjustments.

Select 'Regular Invoice' and click 'Create and View Invoice.'

The system generates the invoice and opens it. Notice the invoice has:
- A new invoice number (different from the sales order number)
- Customer details copied from the sales order
- Invoice lines based on delivered quantities
- Taxes calculated automatically
- Total amount due

Review the invoice carefully before sending it to the customer."

[03:30-05:00] Understanding Invoice Details
"Let me explain the key fields on an invoice:

Customer - The company being billed. This comes from the sales order.

Invoice Date - Defaults to today but can be changed. This affects payment due date calculation.

Due Date - Calculated automatically based on the payment terms from the sales order. For example, if terms are '30 Days' and invoice date is January 1st, due date will be January 31st.

Reference/Description - Shows the source sales order number. Helps customers match invoices to their purchase orders.

Invoice Lines - Each product delivered appears as a line with:
  - Description: Product name and any custom description
  - Quantity: Delivered quantity
  - Unit Price: Price from sales order
  - Taxes: VAT (if applicable)
  - Subtotal: Line total

Untaxed Amount - Sum of all line subtotals before tax.

Tax - Total VAT amount.

Total - The full amount the customer must pay.

If any of these details are wrong, you can edit the invoice while it's in 'Draft' status. Once validated, changes are restricted."

[05:00-06:30] Validating the Invoice
"Before sending to the customer, the invoice needs to be validated. This confirms the invoice is accurate and ready for the customer.

Click the 'Confirm' button to validate the invoice. When you do this:

1. The invoice status changes from 'Draft' to 'Posted'
2. An accounting entry is created (debit Accounts Receivable, credit Sales Revenue)
3. The invoice appears in the customer's account statement
4. The invoice becomes available for payment recording

Important: Once confirmed, the invoice cannot be deleted. If you discover an error after confirmation, you need to create a credit note (refund invoice) rather than editing the original.

If you notice an error before confirming, simply click 'Edit,' make the correction, and then confirm.

For high-value invoices or first-time customers, your manager may need to review before confirmation. Check your authorization levels with your supervisor."

[06:30-07:30] Sending the Invoice to Customer
"Once the invoice is confirmed, it's time to send it to the customer. There are several ways to do this:

Email (Recommended) - Click 'Send & Print' button. This opens an email composition window with the invoice attached as a PDF. The email template is pre-filled with a professional message. Review and customize if needed, then click 'Send.' The customer receives a professional PDF invoice.

Print and Mail - Click 'Print' to generate a PDF, then print and mail through postal service or courier. Use this for customers who prefer physical copies.

Hand Delivery - Print and deliver by hand, often with the next delivery. Get a receipt from the customer.

When sending by email, the system automatically:
- Attaches the invoice PDF
- Records the sending date
- Logs the activity in the customer's history
- Updates the invoice status to show it was sent

Always ensure the invoice reaches the right person - usually the accounts payable contact at the customer's company. Follow up to confirm receipt if the amount is significant."

[07:30-08:30] Invoice Tracking and Follow-up
"After sending the invoice, you need to track payment. Here's how:

Open the invoice and look at the status. Invoices can be:
- Draft: Not yet validated
- Posted: Validated and sent, awaiting payment
- Paid: Full payment received
- Partial: Partial payment received

The 'Amount Due' field shows what's still outstanding. When this reaches zero, the invoice is paid.

Use the 'Customer' smart button to see the customer's complete account statement - all invoices, payments, and current balance.

For overdue invoices (past the due date), follow up with the customer. Our standard process is:
- 5 days before due date: Friendly reminder
- Due date: Confirmation call
- 7 days overdue: First follow-up
- 15 days overdue: Escalation to manager
- 30 days overdue: Formal collection process

The system can generate an 'Aged Receivables' report showing all outstanding invoices grouped by how long they've been overdue. This helps prioritize collection efforts."

[08:30-09:30] Handling Invoice Issues
"Sometimes issues arise with invoices. Here are common scenarios:

Wrong Amount - If the customer disputes the amount, verify against the delivery note and sales order. If you made an error, create a credit note for the difference and issue a corrected invoice.

Wrong Customer Details - If the customer's name or address is wrong on a confirmed invoice, you may need to cancel and reissue. Contact accounting for assistance.

Duplicate Invoice - If you accidentally create two invoices for the same delivery, cancel the duplicate immediately and notify the customer.

Customer Requests Changes - Some customers have specific invoice requirements (PO numbers, special formats). Note these requirements in the customer record for future reference.

Lost Invoice - If the customer claims they didn't receive the invoice, simply resend it. The system keeps a copy of everything sent.

Always document any invoice disputes or special handling in the invoice notes for future reference."

[09:30-10:00] Call to Action
"Excellent! You now know how to create, validate, and send invoices. This completes the core sales process from quotation to invoicing.

In the next video, we'll learn about recording customer payments - how to mark invoices as paid when you receive money.

Practice exercise: In the demo system, create an invoice from a delivered sales order, validate it, and preview the PDF that would be sent to the customer.

Thanks for watching, and see you in Video 7!"

### SCREEN ACTIONS

[00:45] Open a sales order with "To Invoice" status
[01:00] Click Create Invoice button
[01:15] Select "Regular Invoice" option
[01:30] Click Create and View Invoice
[01:45] Show newly created invoice
[02:00] Point out invoice number
[02:15] Show invoice date and due date fields
[02:30] Show invoice lines with delivered quantities
[02:50] Show tax calculation
[03:00] Show total amount
[03:30] Click Edit to show fields can be modified
[04:00] Click Confirm to validate invoice
[04:15] Show status change to "Posted"
[04:30] Click Send & Print button
[04:45] Show email composition window
[05:00] Show attached invoice PDF
[05:15] Click Send button
[05:45] Show invoice in Posted status
[06:00] Click Customer smart button
[06:15] Show customer statement with all invoices
[06:45] Navigate to Accounting → Customers → Invoices
[07:00] Filter by "Posted" status
[07:30] Show Aged Receivables report
[08:00] Click Add Credit Note button
[08:15] Show credit note creation form

### VISUAL CUES

- [00:50] Highlight "To Invoice" status badge
- [01:05] Circle Create Invoice button
- [02:20] Zoom on invoice number field
- [02:35] Highlight due date calculation
- [04:05] Highlight Confirm button in green
- [04:50] Highlight email composition area
- [05:30] Show status transition animation
- [06:20] Highlight Amount Due field
- [07:10] Highlight overdue invoices in red

### KEY POINTS TO EMPHASIZE

1. Only invoice for delivered quantities
2. Review invoice carefully before confirming
3. Once confirmed, errors require credit notes to fix
4. Send invoices promptly after delivery
5. Track payment status and follow up on overdue amounts

### COMMON MISTAKES TO WARN

- Don't invoice before delivery is complete
- Double-check quantities match delivery note
- Remember that confirmed invoices cannot be deleted
- Always get invoices to the accounts payable contact
- Don't let invoices go overdue without follow-up

### CALL TO ACTION

"Watch Video 7 to learn about recording payments. Practice creating invoices in the demo system."

### RESOURCES

- Related videos: Video 7 (Recording Payments), Video 5 (Deliveries)
- User manual reference: Chapter 7 - Customer Invoicing
- Practice exercise: Create and validate 3 invoices in demo environment
- Invoice template customization: Contact IT support

---

## Video 7: Recording Customer Payments

**Duration:** 8 minutes
**Target Audience:** Sales team, Accounting team
**Prerequisites:** Video 6 - Creating and Sending Invoices
**Learning Objectives:**
1. Record customer payments accurately
2. Handle different payment methods
3. Process partial payments and overpayments
4. Reconcile payments with invoices

### NARRATION SCRIPT

[00:00-00:30] Introduction
"Welcome back! In this video, we'll learn how to record customer payments in the system. Recording payments accurately is essential for maintaining correct customer balances and financial records. Let's get started!"

[00:30-01:30] Understanding Payment Recording
"When a customer pays us - whether by cash, check, bank transfer, or mobile banking - we need to record this in our ERP system. This serves several purposes:

1. It reduces the customer's outstanding balance
2. It marks invoices as paid
3. It creates accounting entries (debit Bank/Cash, credit Accounts Receivable)
4. It provides a record for reconciliation and auditing

There are two main ways to record payments:

1. Register Payment on Invoice - When a payment is for a specific invoice, record it directly on that invoice.

2. Customer Payment - When receiving a payment without specific invoice reference, or for multiple invoices.

Let's start with the most common method - registering a payment on an invoice."

[01:30-03:00] Registering Payment on an Invoice
"Open the invoice that the customer is paying. Make sure you're looking at a posted (validated) invoice that shows an amount due.

At the top of the invoice form, you'll see a 'Register Payment' button. Click it.

The Register Payment dialog opens with several fields:

Journal - This is the payment method. Options include:
- Bank: For bank transfers and checks deposited to bank
- Cash: For cash payments
- Mobile Banking: For bKash, Nagad, Rocket payments
- Check: For checks held (not yet deposited)

Select the appropriate journal based on how the customer paid.

Payment Method - If the journal has multiple methods, select the specific one. For example, under Bank, you might select 'Wire Transfer' or 'Check Deposit.'

Amount - The system defaults to the full invoice amount, but you can change this for partial payments.

Payment Date - Defaults to today. Change if the payment was received on a different date.

Memo/Reference - Enter any reference number the customer provided - check number, transaction ID, etc. This helps with reconciliation.

Once all fields are filled, click 'Create Payment.' The system processes the payment and updates the invoice."

[03:00-04:30] Handling Different Payment Methods
"Let me explain the common payment methods we handle:

Cash Payments - When a customer pays cash (common for small retailers), select the 'Cash' journal. Count the cash carefully and provide a receipt. Cash payments should be deposited to the bank promptly according to company policy.

Check Payments - Select 'Bank' journal and 'Check' method. Record the check number in the memo field. Remember that checks need to clear before the payment is final. If a check bounces, you'll need to reverse the payment.

Bank Transfer - For wire transfers and bank deposits, select 'Bank' journal. The memo field should include the transaction reference from the bank statement.

Mobile Banking - For bKash, Nagad, or Rocket payments, select the 'Mobile Banking' journal. Record the transaction ID from the mobile banking app. Mobile banking payments are usually instant.

Each payment method creates slightly different accounting entries, but the system handles this automatically based on the journal configuration."

[04:30-05:45] Partial Payments and Overpayments
"Sometimes customers don't pay the full invoice amount at once. Here's how to handle partial payments.

In the Register Payment dialog, simply change the Amount field to reflect what was actually received. For example, if the invoice is for 50,000 BDT and the customer paid 30,000 BDT, enter 30,000.

When you create the payment, the system will:
- Apply the 30,000 to the invoice
- Show the invoice as 'Partial' paid
- Leave 20,000 as the remaining amount due

You can make multiple partial payments on the same invoice until it's fully paid.

Overpayments happen when a customer pays more than the invoice amount. This might be intentional (paying a deposit) or accidental. 

When recording the payment, enter the actual amount received. The system will show that the payment exceeds the invoice amount. You can choose to:
1. Keep the excess as a customer credit (for future invoices)
2. Apply it to other outstanding invoices
3. Process a refund

The excess amount becomes part of the customer's account balance."

[05:45-06:45] Recording Payments Without Invoice Reference
"Sometimes customers send payments without specifying which invoices they're paying. This is common when they're paying multiple invoices at once or making a general account payment.

To handle this, go to Accounting → Customers → Payments and click 'Create.'

Fill in the payment details:
- Customer: Select the paying customer
- Payment Type: Keep as 'Receive Money'
- Partner Bank Account: Optional, for record keeping
- Amount: Enter the payment amount
- Date: Payment date
- Memo: Enter any reference provided
- Journal: Select payment method

Click 'Confirm' to record the payment. The system creates an open credit on the customer's account.

Later, you need to reconcile this payment with specific invoices. Go to the customer's account, find the open payment, and click 'Reconcile.' Match the payment with the invoices it should apply to.

If the payment covers multiple invoices, you can split it across them. The system will apply the payment to the oldest invoices first (FIFO method) unless you specify otherwise."

[06:45-07:30] Payment Reconciliation
"Reconciliation is the process of matching payments to invoices. This is important for accurate accounting and customer statements.

When you view a customer's account (click the customer name on any invoice), you'll see a list of all transactions - invoices and payments.

Unreconciled items appear in black. Reconciled items show a green checkmark.

To reconcile manually, click on an open payment and select 'Reconcile.' The system shows you outstanding invoices for that customer. Select the invoice(s) this payment applies to.

The system also offers automatic reconciliation. Go to Accounting → Actions → Reconciliation. The system will try to match payments to invoices based on reference numbers and amounts.

Regular reconciliation ensures your customer balances are accurate and makes month-end closing much easier."

[07:30-08:00] Call to Action
"Great! You now know how to record various types of customer payments. Accurate payment recording keeps our financial records clean and helps maintain good customer relationships.

In the next video, we'll learn about handling sales returns - what to do when customers send products back.

Practice exercise: In the demo system, practice recording different payment types. Try a partial payment and see how the invoice status changes.

Thanks for watching, and see you in Video 8!"

### SCREEN ACTIONS

[00:45] Open a posted invoice with amount due
[01:00] Click Register Payment button
[01:15] Show Register Payment dialog
[01:30] Click Journal dropdown, show options
[01:45] Select Bank journal
[02:00] Select Payment Method = Wire Transfer
[02:15] Show Amount field (auto-filled)
[02:30] Enter memo/reference number
[02:45] Click Create Payment
[03:00] Show invoice status change to Paid
[03:15] Open another invoice for partial payment demo
[03:30] Click Register Payment
[03:45] Change Amount to partial amount
[04:00] Click Create Payment
[04:15] Show invoice status as Partial
[04:30] Show remaining amount due
[04:45] Record an overpayment
[05:15] Show excess amount as customer credit
[05:30] Navigate to Accounting → Customers → Payments
[05:45] Click Create for new payment
[06:00] Fill in payment without invoice reference
[06:30] Click Confirm
[06:45] Navigate to customer account statement
[07:00] Click Reconcile on open payment
[07:15] Match payment to invoice in reconciliation screen

### VISUAL CUES

- [00:50] Highlight Register Payment button
- [01:35] Highlight Journal dropdown
- [02:10] Highlight Amount field
- [03:05] Show status change to Paid (green)
- [03:55] Highlight partial amount entered
- [04:20] Show Partial status indicator
- [05:20] Highlight customer credit balance
- [07:10] Highlight reconcile button
- [07:25] Show matched items with green checkmarks

### KEY POINTS TO EMPHASIZE

1. Always record payments on the same day received
2. Enter accurate reference numbers for reconciliation
3. Partial payments are common - record actual amounts received
4. Overpayments become customer credits for future use
5. Regular reconciliation keeps accounts accurate

### COMMON MISTAKES TO WARN

- Don't forget to record cash payments immediately
- Always verify check clearance before considering payment final
- Enter mobile banking transaction IDs accurately
- Reconcile payments to specific invoices when possible
- Don't let unreconciled items accumulate

### CALL TO ACTION

"Watch Video 8 to learn about sales returns. Practice recording payments in the demo system."

### RESOURCES

- Related videos: Video 8 (Sales Returns), Video 6 (Invoicing)
- User manual reference: Chapter 8 - Payment Recording
- Practice exercise: Record 5 different payment scenarios in demo
- Payment reconciliation guide: Available from accounting

---

## Video 8: Handling Sales Returns

**Duration:** 10 minutes
**Target Audience:** Sales team, Warehouse team, Accounting team
**Prerequisites:** Video 7 - Recording Customer Payments
**Learning Objectives:**
1. Process customer returns correctly
2. Create return orders and receive goods
3. Issue credit notes for returned products
4. Understand the approval workflow

### NARRATION SCRIPT

[00:00-00:30] Introduction
"Welcome back! In this video, we'll cover sales returns - handling situations where customers return products to us. Returns are a normal part of business, and processing them correctly maintains customer relationships and accurate inventory records. Let's learn the proper procedure."

[00:30-02:00] Understanding the Returns Process
"Sales returns happen for various reasons - damaged goods, wrong products delivered, quality issues, or customer order errors. Regardless of the reason, we need a consistent process to handle them.

Our returns process has several steps:

1. Return Authorization - The customer requests a return, and we approve or deny it based on our return policy.

2. Return Order - We create a return order in the system to track the incoming goods.

3. Goods Receipt - When the returned items arrive at our warehouse, we inspect and receive them.

4. Credit Note - We issue a credit note (refund invoice) to reduce what the customer owes us.

5. Settlement - The credit is applied to the customer's account, either offsetting outstanding invoices or held as credit for future purchases.

Let's walk through each step in detail."

[02:00-03:30] Initiating a Return from Sales Order
"Most returns are linked to original sales orders. To start the return process, find the original sales order for the delivery that included the items being returned.

Open the sales order and look for the 'Return' button at the top. This button is available for delivered orders.

Click 'Return.' The system opens a dialog showing all the products that were delivered on this order. For each product, you can see:
- Product name
- Original delivered quantity
- Field to enter return quantity

Enter the quantity being returned for each applicable product. You don't have to return everything - partial returns are common.

For example, if we originally delivered 100 cartons of baby wipes and the customer is returning 10 due to damage, enter 10 in the return quantity field.

You can also specify a reason for return. Common reasons include:
- Damaged in transit
- Wrong product delivered
- Quality issue
- Customer ordered incorrectly
- Expired products

Select the appropriate reason or enter a custom note. This helps us track return patterns and identify issues.

Click 'Return' to create the return order."

[03:30-04:30] The Return Order and Approval Workflow
"After creating the return, the system generates a Return Order. This document tracks the return from initiation to completion.

The return order shows:
- Source sales order reference
- Customer details
- Products being returned with quantities
- Return reason
- Current status

Now, depending on your user permissions, the return might require approval. Our policy requires manager approval for returns above certain thresholds or for specific reasons.

If approval is needed, click 'Request Approval.' The system sends a notification to the appropriate manager who can review and approve or reject the return.

Once approved, the return order status changes to 'Approved' and the warehouse is notified to expect the returned goods.

The customer should be informed of the return authorization number, which they should include with the returned shipment."

[04:30-06:00] Receiving Returned Goods
"When the returned products arrive at our warehouse, the warehouse team processes the receipt.

Go to Inventory → Operations → Receipts. You'll see the return order listed as an incoming receipt.

Open the return order and inspect the physical goods. Check:
- Are the products what was authorized for return?
- Are the quantities correct?
- What is the condition? (sellable, damaged, expired)

Based on your inspection, enter the actual received quantities. Sometimes customers return fewer items than authorized, or the condition differs from what they claimed.

For the condition assessment:
- 'To Refund' - Products in sellable condition can be returned to inventory
- 'Damaged' - Products damaged and need to be written off
- 'Expired' - Products past expiry date, to be disposed of

This classification affects how we process the credit note.

Once everything is verified, click 'Validate' to complete the receipt. The products are moved back into inventory (if sellable) or to designated locations for damaged/expired goods."

[06:00-07:30] Creating a Credit Note
"After the goods are received, the next step is to issue a credit note to the customer. A credit note is essentially a negative invoice - it reduces what the customer owes us.

There are two ways to create a credit note:

Method 1: From the original invoice - Open the invoice for the sale and click 'Add Credit Note.' The system creates a credit note linked to that invoice.

Method 2: From the return order - Some configurations allow creating credit notes directly from the return.

Let's use Method 1. Open the original invoice and click 'Add Credit Note.'

A dialog appears asking for the credit method:
- Partial Refund - Use when only some items are returned or you want to adjust the amount
- Full Refund - Use when everything on the invoice is returned
- Modify - Use when you want to create a new, corrected invoice

For a return, we typically use Partial Refund. Enter the reason for the credit note, then click 'Add Credit Note.'

The system creates a draft credit note. Review it to ensure:
- The products match what was returned
- Quantities are correct
- Prices match the original invoice
- Any restocking fees are applied if applicable

Click 'Confirm' to validate the credit note."

[07:30-08:30] Applying the Credit
"Once the credit note is confirmed, it needs to be applied to the customer's account.

If the customer has outstanding invoices, the credit note can be reconciled against them. Go to the customer's account statement, and you'll see both the open invoices (debits) and the credit note (credit).

Select the credit note and the invoice(s) you want to apply it to, then click 'Reconcile.' The credit reduces or eliminates the invoice amount due.

If the customer doesn't have outstanding invoices, the credit remains as a positive balance on their account. This can be used against future purchases or refunded as cash if the customer requests.

To refund cash, click on the credit note and select 'Register Payment.' Choose the refund option and specify the payment method. This creates a payment going out to the customer.

Always communicate clearly with the customer about how their return credit is being handled."

[08:30-09:30] Return Reporting and Analysis
"Tracking returns helps us identify quality issues and improve our processes. Our system provides several return reports:

Return Analysis - Shows returns by product, customer, reason, and time period. High return rates on specific products might indicate quality issues.

Return Rate by Product - Calculates what percentage of each product gets returned. Products with high return rates need investigation.

Return Trends - Shows if returns are increasing or decreasing over time.

Customer Return History - Shows all returns by a specific customer. Frequent returns from a customer might indicate training needs or relationship issues.

Regular review of these reports helps management identify and address root causes of returns."

[09:30-10:00] Call to Action
"Excellent! You now understand the complete returns process. Handling returns professionally maintains customer trust and keeps our records accurate.

In the next video, we'll explore sales reports and analysis - how to use the data in our system to improve sales performance.

Practice exercise: In the demo system, walk through a complete return process from initiation to credit note creation.

Thanks for watching, and see you in Video 9!"

### SCREEN ACTIONS

[00:45] Open a delivered sales order
[01:00] Click Return button
[01:15] Show return creation dialog
[01:30] Enter return quantity for a product
[01:45] Select return reason from dropdown
[02:00] Click Return to create return order
[02:15] Show return order form
[02:30] Click Request Approval
[02:50] Show approval notification
[03:00] Navigate to Inventory → Operations → Receipts
[03:15] Open the return receipt
[03:30] Show product lines with quantities
[03:45] Enter actual received quantity
[04:00] Set condition to "To Refund"
[04:15] Click Validate
[04:30] Navigate to the original invoice
[04:45] Click Add Credit Note
[05:00] Select Partial Refund method
[05:15] Enter reason for credit note
[05:30] Click Add Credit Note
[05:45] Show draft credit note
[06:00] Review and confirm quantities
[06:30] Click Confirm on credit note
[06:45] Navigate to customer account
[07:00] Show credit note in account statement
[07:15] Select credit note and invoice
[07:30] Click Reconcile
[07:50] Navigate to Sales → Reporting → Return Analysis

### VISUAL CUES

- [00:50] Highlight Return button
- [01:25] Highlight return quantity field
- [02:20] Show return order status progression
- [03:55] Highlight condition selection dropdown
- [04:20] Show stock movement indicators
- [04:50] Highlight Add Credit Note button
- [05:20] Circle Partial Refund option
- [06:35] Show credit note total as negative amount
- [07:25] Highlight reconcile button

### KEY POINTS TO EMPHASIZE

1. Returns must be authorized before goods are received
2. Inspect returned goods carefully and record actual condition
3. Credit notes reduce customer debt but don't delete original invoices
4. Apply credits promptly to maintain accurate balances
5. Use return reports to identify quality issues

### COMMON MISTAKES TO WARN

- Don't receive returns without proper authorization
- Always verify quantities and condition of returned goods
- Don't forget to create credit notes after receiving returns
- Apply credits to specific invoices when possible
- Document reasons for returns for trend analysis

### CALL TO ACTION

"Watch Video 9 to learn about sales reports. Practice processing returns in the demo system."

### RESOURCES

- Related videos: Video 9 (Sales Reports), Video 5 (Deliveries)
- User manual reference: Chapter 9 - Sales Returns
- Practice exercise: Process a complete return in demo environment
- Return policy document: Available on company portal

---

## Video 9: Sales Reports and Analysis

**Duration:** 8 minutes
**Target Audience:** Sales managers, Sales team, Management
**Prerequisites:** Video 1 - Introduction to Sales Module
**Learning Objectives:**
1. Access and navigate sales reports
2. Apply filters to analyze specific data
3. Generate useful sales analysis
4. Export reports for further analysis

### NARRATION SCRIPT

[00:00-00:30] Introduction
"Welcome back! In this video, we'll explore the reporting capabilities of our Sales module. Reports help you understand business performance, identify trends, and make data-driven decisions. Whether you're a salesperson tracking your performance or a manager analyzing team results, these reports are invaluable. Let's dive in!"

[00:30-01:45] Accessing Sales Reports
"To access sales reports, navigate to Sales → Reporting. You'll see several report options:

Sales - The main sales analysis report showing orders, revenue, and quantities.

Salesperson - Performance analysis by individual salesperson.

Product - Analysis of which products are selling best.

Customer - Analysis of customer purchasing patterns.

Pipeline - For CRM pipeline analysis.

Forecast - Projected sales based on pipeline.

Let's start with the main Sales report. Click on 'Sales.'

The report opens with a default view showing sales over the last 30 days. The interface has several components:

Filters Panel - On the right side, use this to narrow down what you're viewing.
Measures Dropdown - At the top, choose what metric to display (Amount, Quantity, Count).
View Buttons - Switch between Graph, Pivot Table, and List views.
Time Period Buttons - Quickly filter to Today, This Week, This Month, etc."

[01:45-03:30] Using Filters and Group By
"The real power of reports comes from filtering and grouping. Let me show you how.

First, the Filters panel. Click 'Filters' to expand it. You'll see options like:

- Date: Filter to specific date ranges
- Salesperson: Show only specific salespeople
- Sales Team: Filter by team
- Status: Filter by order status (Quotation, Sales Order, etc.)
- Product: Filter to specific products
- Customer: Filter to specific customers

Let's say I want to see only confirmed sales orders from this month. I click 'Status' and select 'Sales Order,' then click 'Date' and select 'This Month.' The report updates immediately.

Now let's use 'Group By' to organize the data. Click 'Group By' and you'll see options like:

- Order Date: Group by day, week, month, or year
- Salesperson: See each person's performance
- Customer: Group by customer
- Product: See sales by product
- Status: Group by order status

Try grouping by Salesperson. Now the report shows total sales for each salesperson. You can expand each person to see their individual orders.

You can use multiple groupings together. For example, group by Salesperson first, then by Product. This shows which products each salesperson is selling."

[03:30-05:00] Different Report Views
"Our reports offer three different views, each useful for different purposes.

Graph View - This is the default view showing visual charts. You can switch between:
- Bar chart: Good for comparing values
- Line chart: Good for showing trends over time
- Pie chart: Good for showing proportions

Use the icons at the top right to switch between chart types.

Graphs are great for presentations and quickly spotting trends. For example, a line chart of monthly sales makes it easy to see if sales are growing.

Pivot Table View - Click the Pivot Table icon. This shows data in a spreadsheet-like format with rows and columns.

Pivot tables are powerful for detailed analysis. You can:
- Drag fields to rows or columns
- Expand/collapse categories
- See subtotals and totals
- Drill down into details

For example, put Salesperson in Rows, Product Category in Columns, and Amount in Values. Now you see a matrix showing what each salesperson sold in each category.

List View - Click the List icon. This shows individual records in a table format.

The list view is useful when you need to see specific transactions. You can sort by any column, search within the results, and click through to individual records."

[05:00-06:15] Key Reports for Smart Distribution
"Let me highlight some specific reports that are particularly useful for our business.

Sales by Area-Block-Territory - Group the Sales report by Area, then Block, then Territory. This shows our geographic performance and helps identify strong and weak territories for resource allocation.

Product Performance - Use the Product report to see top-selling products, slow movers, and products with declining sales. This informs purchasing and marketing decisions.

Customer Analysis - The Customer report shows who our biggest customers are and their purchase frequency. Look for customers whose purchases are declining - they might need attention.

Salesperson Performance - Compare team members using the Salesperson report. Look at not just total sales but also metrics like average order value and conversion rate from quotation to order.

Pending Quotations - Filter the Sales report to show only Quotations in 'Sent' status. This is your follow-up list - these are potential sales waiting for customer response.

Aging Analysis - Combine status filters with date filters to see old quotations or overdue orders that need attention."

[06:15-07:15] Exporting and Sharing Reports
"Once you have a report configured the way you want, you can export it for further analysis or sharing.

To export, click the 'Export' button (usually represented by a download icon). You have format options:

XLSX (Excel) - Best for further analysis in Excel. Preserves the data structure and allows you to add your own formulas and charts.

CSV - A simple text format that can be opened by any spreadsheet program. Good for importing into other systems.

PDF - Best for sharing and printing. Creates a formatted document.

Select your format and click Export. The file downloads to your computer.

You can also save report configurations for future use. After setting up your filters and groupings, click 'Favorites' and then 'Save Current Search.' Give it a name like 'My Monthly Sales by Territory.' Next time, you can access this exact report with one click.

For regular reporting, you can also set up automated reports that email you the results on a schedule - daily, weekly, or monthly. Contact your system administrator to set this up."

[07:15-08:00] Call to Action
"Great! You now know how to use the reporting tools in our Sales module. Regular use of these reports will help you track performance, identify opportunities, and make better business decisions.

In our next video, we'll wrap up the Sales module with best practices and tips for maximizing your effectiveness.

Practice exercise: Create a custom report showing your sales by product for this month. Save it as a favorite for easy access.

Thanks for watching, and see you in Video 10!"

### SCREEN ACTIONS

[00:40] Click Sales → Reporting → Sales
[00:55] Show default sales report view
[01:05] Click on different report options in menu
[01:20] Return to Sales report
[01:35] Click Filters panel
[01:50] Select Status = Sales Order
[02:05] Select Date = This Month
[02:20] Click Group By dropdown
[02:35] Select Group By = Salesperson
[02:50] Add second grouping = Product
[03:10] Show expanded groups
[03:30] Switch to Line chart view
[03:45] Switch to Bar chart view
[04:00] Switch to Pie chart view
[04:15] Click Pivot Table view
[04:30] Drag Salesperson to Rows area
[04:45] Drag Product Category to Columns area
[05:00] Click List view
[05:15] Click column header to sort
[05:30] Change grouping to Area → Block → Territory
[05:50] Filter to show only Quotations with Sent status
[06:10] Show Pending Quotations list
[06:30] Click Export button
[06:45] Select XLSX format
[07:00] Click Favorites → Save Current Search

### VISUAL CUES

- [00:50] Highlight Reporting menu section
- [01:40] Highlight Filters panel
- [02:00] Show active filters as tags
- [02:40] Highlight grouped data structure
- [03:40] Highlight chart type selector
- [04:25] Highlight Pivot Table drag areas
- [05:00] Highlight column sort indicators
- [06:10] Highlight status badges
- [06:35] Highlight Export button

### KEY POINTS TO EMPHASIZE

1. Reports update in real-time as new data is entered
2. Combine filters and groupings for powerful analysis
3. Save frequently used reports as favorites
4. Export to Excel for additional analysis
5. Regular reporting helps identify trends early

### COMMON MISTAKES TO WARN

- Don't forget to clear filters when starting a new analysis
- Remember that report data reflects current system state
- Save important report configurations before closing
- Check that you're looking at the right date range
- Don't share reports with sensitive data inappropriately

### CALL TO ACTION

"Watch Video 10 for sales best practices. Create a saved report in the demo system."

### RESOURCES

- Related videos: Video 10 (Sales Best Practices)
- User manual reference: Chapter 10 - Sales Reporting
- Practice exercise: Create and save 3 different custom reports
- Report customization: Contact system administrator

---

## Video 10: Sales Best Practices

**Duration:** 10 minutes
**Target Audience:** All Sales module users
**Prerequisites:** Videos 1-9 (Complete Sales Module series)
**Learning Objectives:**
1. Apply data entry best practices
2. Use system features to work more efficiently
3. Maintain data quality and consistency
4. Follow company policies and procedures

### NARRATION SCRIPT

[00:00-00:45] Introduction
"Congratulations on completing the Sales module training series! In this final video, I'll share best practices that will help you work more efficiently, maintain data quality, and get the most out of our ERP system. These tips come from experienced users and will help you avoid common pitfalls. Let's get started!"

[00:45-02:00] Data Entry Best Practices
"Accurate data entry is the foundation of a reliable ERP system. Here are key practices:

Always use official business names for customers - exactly as they appear on their trade license or VAT registration. This prevents duplicate records and ensures legal documents are correct.

Be consistent with naming conventions. If a customer is 'ABC Trading Limited' in one record, don't enter them as 'ABC Traders' in another. Small variations create duplicate entries.

Fill in all required fields. The system marks required fields with a purple line. Don't skip them - they're required for a reason, often for reporting or workflow purposes.

Use the dropdown fields for Area, Block, and Territory. Never type free text here - it breaks our geographic reporting and delivery routing.

Double-check quantities and prices before confirming orders. Errors here affect inventory, accounting, and customer relationships.

Save your work regularly. While the system auto-saves in some areas, it's good practice to click Save after completing significant data entry.

Use the Internal Notes fields to record important context that others should know. For example, note special delivery instructions or customer preferences."

[02:00-03:30] Efficiency Tips and Shortcuts
"Work smarter, not harder. Here are ways to be more efficient:

Keyboard Shortcuts - Learn these time-savers:
- Ctrl+S: Save
- Ctrl+E: Edit
- Ctrl+Enter: Save and close
- Tab: Move to next field
- Shift+Tab: Move to previous field

Search Effectively - Instead of scrolling through long lists, use the search bar. You can search by name, code, or any visible field. Use wildcards: typing 'ABC%' finds anything starting with ABC.

Favorites and Filters - Save your commonly used filters and views as favorites. For example, save a filter for 'My Customers in Banani' for quick access.

Duplicate Records - When creating similar records, use the Duplicate feature. Open an existing record, click the Action menu, and select Duplicate. Then modify as needed. This is great for creating similar quotations.

Bulk Actions - In list views, you can select multiple records and perform actions on all of them at once. For example, send multiple quotations by email together.

Widgets and Shortcuts - The dashboard can be customized with widgets showing your key metrics. Add a 'My Quotations' widget for instant visibility into your pipeline."

[03:30-04:30] Communication and Follow-up
"Our ERP system is a communication tool as well as a data system. Use it to keep everyone informed:

Log all customer interactions using the Activities and Messages features. When you call a customer, log it. When they email, attach it. This history is invaluable when someone else needs to follow up.

Use the @mention feature in messages to notify colleagues. Type @ followed by their name to send them a notification about a specific order or customer.

Set follow-up activities immediately after customer contact. Don't wait - while it's fresh in your mind, schedule the next step. The system will remind you when it's due.

Share relevant information with the warehouse and accounting teams. Use internal notes to flag special handling requirements.

Respond to system notifications promptly. If you get an approval request or a warning message, address it quickly to keep processes moving smoothly."

[04:30-05:45] Credit Control and Financial Discipline
"Credit control protects our business. Follow these practices:

Always check Available Credit before confirming orders. If credit is insufficient, don't just override - follow the proper escalation process.

Collect payments proactively. Don't wait for customers to become overdue. Our standard is to follow up 5 days before the due date.

Record payments the same day received. Delays in recording payments create confusion and can lead to incorrect credit decisions.

If a check bounces or a mobile payment fails, immediately reverse the payment recording in the system. Don't leave incorrect balances.

Escalate collection issues promptly. If a customer is 15 days overdue and not responding, involve your manager immediately. Early intervention is more effective than waiting.

Keep accurate records of all payment promises made by customers. If they promise to pay on a specific date, log it as an activity so you can follow up."

[05:45-07:00] Quality and Consistency
"Maintain high standards in everything you do:

Review before confirming - Always preview quotations before sending to customers. Check spelling, quantities, prices, and terms. A professional impression matters.

Use standard templates and formats - Don't recreate documents from scratch. Use the system templates to ensure consistency and completeness.

Keep customer information current - If a customer changes their address, phone, or contact person, update it immediately. Outdated information causes delivery failures and communication issues.

Follow the established workflows - The system is configured with specific approval steps and validation rules. Don't try to bypass them - they're there for good reasons.

Document exceptions - When something unusual happens, document it. If you override a warning or make an exception for a customer, note why so others understand the context.

Regular housekeeping - Periodically review your open quotations and follow up on old ones. Clean up draft records you don't need."

[07:00-08:15] Collaboration and Teamwork
"ERP systems work best when teams collaborate effectively:

Communicate with warehouse staff - If a customer has special delivery requirements, make sure the warehouse knows. Use the internal notes or contact them directly.

Coordinate with accounting - Keep the finance team informed about payment arrangements, disputes, or customers with ongoing issues.

Share best practices - If you find a better way to do something, share it with your colleagues. We all benefit from collective learning.

Support each other - If a colleague is on leave, check their activities and follow up on urgent items. The activity dashboard makes this easy.

Respect other users' data - Don't modify records owned by others without communicating first. If you need to change something another salesperson entered, discuss it with them.

Attend refresher training - System features are updated periodically. Attend training sessions to stay current with new capabilities."

[08:15-09:15] Continuous Improvement
"The best users are always learning and improving:

Stay updated on new features - Read release notes when the system is updated. New features might solve problems you've been working around.

Provide feedback - If something in the system doesn't work well, report it. Your feedback helps us improve the system for everyone.

Learn from reports - Regularly review your performance reports. Look for patterns - which products sell best, which customers need attention, where you're most effective.

Set personal goals - Use the data in the system to set targets for yourself. Track your progress and celebrate improvements.

Mentor new users - When new team members join, help them learn the system. Teaching reinforces your own knowledge and strengthens the team.

Use the help resources - When you're unsure about something, check the user manual or help documentation. Don't just guess - get the right information."

[09:15-10:00] Call to Action and Conclusion
"And that concludes our Sales module best practices! By following these guidelines, you'll work more efficiently, produce better results, and contribute to a high-quality ERP system.

Remember, the ERP is a tool, but you're the expert. The system provides data and automation, but your judgment, relationships, and expertise are what drive success.

Key takeaways from this series:
1. Accurate data entry from the start saves time later
2. Use the system's features to work efficiently
3. Follow credit control and approval processes
4. Communicate and collaborate with your team
5. Keep learning and improving

You've now completed all 10 videos in the Sales module series. You're ready to use the system effectively in your daily work.

If you have questions, refer to the user manual, ask a colleague, or contact the IT support team. Good luck, and happy selling!"

### SCREEN ACTIONS

[01:00] Show required field indicators
[01:30] Show dropdown vs free text fields
[02:10] Demonstrate Ctrl+S shortcut
[02:30] Show search bar with wildcard search
[02:50] Save a filter to Favorites
[03:10] Demonstrate Duplicate feature
[03:40] Show Activities panel
[04:00] Show @mention in messaging
[04:45] Show Available Credit field
[05:10] Show customer statement with aging
[05:50] Show Preview function for quotations
[06:30] Show recent changes to a customer record
[07:00] Show warehouse notification options
[07:30] Show shared customer view
[08:20] Show release notes or update notification
[08:45] Show personal performance dashboard

### VISUAL CUES

- [01:05] Highlight required field indicators
- [01:35] Highlight dropdown arrow
- [02:40] Highlight search bar
- [03:00] Highlight Favorites menu
- [04:05] Highlight @mention notification
- [04:55] Highlight Available Credit amount
- [05:20] Highlight overdue amounts in red
- [05:55] Highlight Preview button
- [08:50] Highlight performance metrics

### KEY POINTS TO EMPHASIZE

1. Data quality starts with accurate entry
2. Use shortcuts and saved views to work efficiently
3. Follow credit control policies strictly
4. Communication keeps teams aligned
5. Continuous learning makes you more effective

### COMMON MISTAKES TO WARN

- Don't rush data entry - errors cost more time to fix later
- Don't ignore system warnings - they're there for a reason
- Don't let customer information become outdated
- Don't work in isolation - collaborate with your team
- Don't stop learning after initial training

### CALL TO ACTION

"Review all 10 Sales videos as needed. Complete the practice exercises and certification quiz. Move on to Purchase module videos for broader knowledge."

### RESOURCES

- Complete video series: Videos 1-10
- User manual: Complete Sales Module Guide
- Practice exercises: Available in training portal
- Support contact: sales-support@smartdistributionbd.com
- Advanced training: Scheduled monthly sessions

---


# 3. PURCHASE MODULE VIDEOS

---

## Video 11: Purchase Process Overview

**Duration:** 8 minutes
**Target Audience:** Procurement team, Management
**Prerequisites:** None (can be first Purchase video)
**Learning Objectives:**
1. Understand the purchase workflow in the ERP
2. Navigate the Purchase module interface
3. Identify key features and integrations
4. Understand the relationship with LC Management

### NARRATION SCRIPT

[00:00-00:30] Introduction
"Welcome to the Purchase Module training series! In this video, we'll explore how our ERP handles procurement - from identifying needs to paying vendors. For Smart Distribution, efficient purchasing is crucial since we import products from multiple countries. Let's begin!"

[00:30-02:00] Purchase Workflow Overview
"The purchase workflow in our system follows these stages:

1. Purchase Request - Someone identifies a need and creates a request. This might come from sales forecasting, reorder points, or special orders.

2. Request for Quotation (RFQ) - The procurement team creates RFQs and sends them to vendors to get pricing.

3. Vendor Selection - Based on quotes received, the best vendor is selected considering price, quality, and delivery time.

4. Purchase Order (PO) - A formal order is created and sent to the vendor.

5. Goods Receipt - When goods arrive, they're received into inventory.

6. Vendor Bill - The vendor's invoice is recorded and matched to the receipt.

7. Payment - Payment is made to the vendor according to terms.

For import purchases, there's an additional critical step - LC Management. After the PO is created, we initiate a Letter of Credit through our bank. This involves document preparation, bank coordination, and tracking until the shipment arrives. Our custom LC Management module handles this, and we'll cover it in detail in later videos."

[02:00-03:30] Purchase Module Dashboard
"Let's look at the Purchase module dashboard. Navigate to Purchase → Overview.

The dashboard shows key metrics:
- RFQs to Send: Requests ready to send to vendors
- RFQs to Review: Quotes received, awaiting decision  
- Orders to Approve: POs pending approval
- Late Deliveries: Orders past their expected date

Below the KPIs, you'll see graphs showing:
- Purchase analysis by month
- Top vendors by amount
- Product categories purchased

The dashboard gives procurement managers a quick snapshot of current workload and performance. Click on any number to drill down into the details.

The main menu has sections for:
- Orders: RFQs, Purchase Orders, Vendors
- Products: Product catalog and procurement information
- Reporting: Purchase analysis and vendor performance

Let's explore the Orders section where you'll spend most of your time."

[03:30-05:00] Integration with Other Modules
"The Purchase module doesn't work alone - it integrates with several other modules:

Inventory Integration - When you receive goods, inventory levels update automatically. The system also suggests purchases when stock falls below reorder points.

Sales Integration - Sales orders can trigger automatic purchase orders if products aren't in stock. This is our 'Make to Order' flow for some products.

LC Management Integration - For import purchases, the PO triggers the LC creation workflow. The LC module tracks the PO through the import process.

Accounting Integration - Purchase orders create commitments, receipts create accruals, and vendor bills create payables. All of this flows to the general ledger.

Manufacturing Integration - Purchase orders can be created from Manufacturing Orders for raw materials needed in production.

Understanding these integrations helps you see the bigger picture. When you create a purchase order, you're starting a chain of events that affects inventory, accounting, and potentially LC management."

[05:00-06:30] Key Features for Import Purchasing
"Since Smart Distribution imports products from Cyprus, Turkey, Malaysia, Indonesia, and Pakistan, our Purchase module has special features for import operations:

Multi-Currency Support - Purchase orders can be in foreign currencies (USD, EUR, CNY) while our accounting is in BDT. The system handles exchange rate conversion.

Vendor Categorization - Vendors are tagged by country and product category, making it easy to find the right supplier.

Lead Time Tracking - The system tracks typical vendor lead times, helping with planning. We track both production time and shipping time separately.

Landing Cost Estimation - Before placing an order, you can estimate total landed cost including freight, insurance, and customs duties. This helps with pricing decisions.

Document Management - Import documents (proforma invoices, packing lists, certificates) can be attached to purchase orders and flow through to LC management.

These features are designed specifically for our import-focused business model."

[06:30-07:30] User Interface Tips
"Here are some tips for navigating the Purchase module efficiently:

The search bar helps you quickly find RFQs or orders. You can search by vendor name, PO number, product, or status.

Use the Filters to narrow down views. Common filters include:
- My RFQs (assigned to you)
- This Week's Deliveries
- Late Orders
- Pending Approval

The Group By option organizes data by vendor, status, or date. This is useful for reports and bulk actions.

Set up your dashboard favorites for quick access to commonly used views.

The 'To Do' filter shows everything requiring your action - RFQs to send, orders to confirm, bills to validate. Check this daily.

Use keyboard shortcuts: Ctrl+N creates a new record, Ctrl+S saves, Tab moves between fields."

[07:30-08:00] Call to Action
"Excellent! You now have an overview of the Purchase module and understand how it fits into our import operations. In the next video, we'll learn how to create and send RFQs to vendors.

Before watching the next video, explore the Purchase module dashboard. Click through the different menu items to familiarize yourself with the layout.

Thanks for watching, and see you in Video 12!"

### SCREEN ACTIONS

[00:45] Navigate to Purchase → Overview
[01:00] Show dashboard KPI cards
[01:20] Click on "RFQs to Send" number
[01:40] Show purchase workflow diagram
[02:10] Return to dashboard
[02:30] Show main menu sections
[02:50] Click on Orders → Requests for Quotation
[03:15] Show integration diagram
[03:45] Open a sample purchase order
[04:00] Show multi-currency fields
[04:30] Show vendor categorization
[04:50] Show document attachment area
[05:20] Demonstrate search functionality
[05:45] Apply filters to the list
[06:10] Use Group By feature
[06:40] Show To Do filter

### VISUAL CUES

- [00:50] Highlight KPI cards
- [01:45] Highlight workflow stages
- [02:40] Highlight menu navigation
- [04:05] Highlight currency fields
- [04:35] Highlight vendor tags
- [05:30] Highlight filter panel
- [06:50] Highlight To Do indicator

### KEY POINTS TO EMPHASIZE

1. Purchase is integrated with Inventory, Sales, LC Management, and Accounting
2. Import purchasing has special features for multi-currency and document handling
3. The dashboard shows actionable items requiring attention
4. LC Management starts from confirmed Purchase Orders

### COMMON MISTAKES TO WARN

- Don't create purchase orders without proper approval
- Remember that imports require LC initiation after PO confirmation
- Always verify vendor details before sending orders

### CALL TO ACTION

"Watch Video 12 to learn about creating RFQs. Explore the Purchase module interface."

### RESOURCES

- Related videos: Video 12 (Creating RFQs), LC Management series
- User manual reference: Chapter 11 - Purchase Module Overview
- Vendor list: Available in shared directory

---

## Video 12: Creating and Sending RFQs

**Duration:** 10 minutes
**Target Audience:** Procurement team
**Prerequisites:** Video 11 - Purchase Process Overview
**Learning Objectives:**
1. Create accurate RFQs
2. Select appropriate vendors
3. Send RFQs professionally
4. Track vendor responses

### NARRATION SCRIPT

[00:00-00:30] Introduction
"Welcome back! In this video, we'll learn how to create and send Request for Quotations (RFQs). RFQs are how we ask vendors for pricing and terms before making purchase decisions. Getting this process right ensures competitive pricing and good vendor relationships."

[00:30-01:45] Creating a New RFQ
"To create an RFQ, go to Purchase → Orders → Requests for Quotation. This shows all your current RFQs. Click the 'Create' button.

The RFQ form opens with several sections. Let me walk you through each field.

Vendor - This is the supplier you're requesting a quote from. Click the dropdown and select the vendor, or start typing to search. The system will auto-fill vendor details like address and payment terms.

Vendor Reference - This field is for the vendor's quote number once they respond. Leave it blank for now.

Order Date - Defaults to today. This is when you're sending the RFQ.

Currency - Defaults to the vendor's preferred currency. For imports, this might be USD, EUR, etc.

If you need to request quotes from multiple vendors for the same products, you can duplicate this RFQ later and change the vendor.

Now let's add products to the RFQ."

[01:45-03:30] Adding Products and Specifications
"In the Products section, click 'Add a product' to start.

For each line, you'll specify:

Product - Select from your product catalog. If the product doesn't exist yet, you might need to create it first, or use a generic description.

Description - This auto-fills from the product master, but you can edit it. Add specific requirements - brand, model, specifications, quality standards.

Quantity - How many units you want to buy.

Unit of Measure - Usually 'Units' or 'Cartons' for FMCG products. Make sure this is correct - vendors quote differently for units vs cases.

Estimated Unit Price - Enter your expected price or a reference price. This is optional but helps with budget estimation.

Scheduled Date - When you need the products delivered. This is important for the vendor's planning.

For import products, you might also specify:
- Packaging requirements
- Quality certificates needed
- Labeling requirements
- Special shipping instructions

Add all the products you want quoted. You can add multiple lines for different products from the same vendor."

[03:30-04:30] Terms and Conditions
"Scroll down to the Terms and Conditions section. Here you specify important commercial terms:

Payment Terms - How you'll pay if you place an order. Common terms include:
- Letter of Credit at Sight
- Letter of Credit 90 Days
- 30% Advance, 70% LC
- Cash Against Documents

Select the terms appropriate for this vendor and product.

Incoterms - International commercial terms define who pays for shipping and when ownership transfers:
- FOB (Free on Board): Vendor delivers to port, you pay freight
- CIF (Cost, Insurance, Freight): Vendor pays to ship to your port
- EXW (Ex Works): You arrange all transport from vendor's factory

For most of our imports, we use FOB or CIF.

Delivery Date - Confirm when you need delivery. For imports, consider:
- Vendor production time
- Shipping time
- Customs clearance time
- Buffer for delays

Internal Notes - Add any internal information that shouldn't go to the vendor. For example, target price range or alternative vendors being quoted."

[04:30-05:45] Selecting Vendors
"Before sending the RFQ, make sure you've selected the right vendor. Our system helps with vendor selection:

Vendor Ratings - The system tracks vendor performance - on-time delivery, quality, price competitiveness. Check these ratings before selecting.

Vendor Catalogs - Vendors can be linked to specific products they supply. When you select a product, the system suggests appropriate vendors.

Vendor History - Click on a vendor to see past orders, pricing trends, and any issues.

For critical purchases, you should get quotes from multiple vendors. To do this:
1. Create the RFQ for the first vendor
2. Save it
3. Click Action → Duplicate
4. Change the vendor on the duplicate
5. Send both RFQs

This way you can compare apples-to-apples quotes."

[05:45-07:00] Sending the RFQ
"Once the RFQ is complete, it's time to send it to the vendor. You have several options:

Email - Click 'Send by Email.' This opens an email composition window with the RFQ attached as a PDF. The system uses a professional template. Customize the message with any specific requests, then click Send.

Print and Courier - For some vendors, especially in certain countries, physical documents are preferred. Click Print and mail the RFQ.

Online Portal - Some vendors have B2B portals. Export the RFQ data and upload to their system.

When sending by email:
- Use a clear subject line: "RFQ for [Product] - Delivery [Date]"
- Include the reference number
- Specify the quote deadline
- Provide your contact information

The system logs when the RFQ was sent and updates the status to 'RFQ Sent.'"

[07:00-08:00] Tracking Vendor Responses
"After sending RFQs, you need to track vendor responses. Here's how:

In the RFQ list, filter by status 'RFQ Sent' to see all pending quotes. The 'Days Since Sent' column shows how long ago you sent each RFQ.

Set up a follow-up schedule:
- Week 1: Initial RFQ sent
- Week 2: First follow-up if no response
- Week 3: Second follow-up
- Week 4: Final notice before closing

When a vendor responds, update the RFQ with their quote information:
- Enter the quoted price in the Unit Price field
- Add the vendor's reference number
- Note any comments or deviations from your request
- Attach their quote document

Change the status to 'RFQ Received' to indicate you've got a response."

[08:00-09:00] Comparing Quotes and Vendor Selection
"Once you have responses from multiple vendors, it's time to compare and select.

The system doesn't have a built-in quote comparison tool, so you'll typically export the data to Excel. However, you can use the RFQ list view to compare side-by-side if you've entered the prices.

Factors to consider when selecting:
- Unit price
- Total cost including shipping
- Payment terms flexibility
- Delivery timeline
- Quality history
- Vendor reliability

Once you've decided, you're ready to convert the winning RFQ to a Purchase Order. We'll cover that in the next video.

For the losing vendors, it's good practice to send a polite notification that they weren't selected this time. This maintains relationships for future opportunities."

[09:00-10:00] Call to Action
"Great! You now know how to create, send, and track RFQs. This is the foundation of good procurement - getting competitive quotes from qualified vendors.

In the next video, we'll learn how to convert an RFQ to a Purchase Order once you've selected your vendor.

Practice exercise: Create a sample RFQ in the demo system for a product we import. Send it to yourself to see how the email looks.

Thanks for watching, and see you in Video 13!"

### SCREEN ACTIONS

[00:45] Navigate to Purchase → Orders → Requests for Quotation
[00:55] Click Create button
[01:10] Select vendor from dropdown
[01:25] Show auto-filled vendor details
[01:45] Click Add a product
[02:00] Select product from catalog
[02:15] Edit description field
[02:30] Enter quantity and UoM
[02:45] Add estimated unit price
[03:00] Set scheduled date
[03:30] Scroll to Terms and Conditions
[03:45] Select Payment Terms = "LC at Sight"
[04:00] Select Incoterm = "FOB"
[04:30] Click on vendor to show performance history
[05:00] Demonstrate Action → Duplicate for multiple vendors
[05:45] Click Send by Email
[06:00] Show email composition window
[06:30] Click Send button
[06:45] Show status change to "RFQ Sent"
[07:00] Show RFQ list with Days Since Sent
[07:30] Update RFQ with received quote
[07:50] Change status to "RFQ Received"
[08:30] Show comparison of multiple RFQs

### VISUAL CUES

- [01:00] Highlight Create button
- [01:20] Highlight vendor dropdown
- [02:05] Highlight product selection
- [03:50] Highlight Payment Terms field
- [04:05] Highlight Incoterm field
- [04:40] Highlight vendor performance metrics
- [05:50] Highlight Send by Email button
- [06:55] Highlight Days Since Sent column
- [07:55] Highlight status badge change

### KEY POINTS TO EMPHASIZE

1. Include detailed specifications in RFQ descriptions
2. Consider Incoterms carefully for import pricing
3. Get multiple quotes for competitive pricing
4. Track vendor response times
5. Document all vendor communications

### COMMON MISTAKES TO WARN

- Don't send RFQs without clear delivery requirements
- Check that quantities and UOM are correct before sending
- Remember to follow up on outstanding RFQs
- Document vendor responses promptly for comparison

### CALL TO ACTION

"Watch Video 13 to learn about converting RFQs to POs. Practice creating RFQs in the demo system."

### RESOURCES

- Related videos: Video 13 (Converting RFQ to PO)
- User manual reference: Chapter 12 - RFQ Management
- Practice exercise: Create 3 RFQs for different vendors
- Vendor evaluation template: Available in shared folder

---

## Video 13: Converting RFQ to Purchase Order

**Duration:** 8 minutes
**Target Audience:** Procurement team, Management
**Prerequisites:** Video 12 - Creating and Sending RFQs
**Learning Objectives:**
1. Convert RFQs to Purchase Orders
2. Understand approval workflows
3. Send POs to vendors
4. Track order status

### NARRATION SCRIPT

[00:00-00:30] Introduction
"Welcome back! In this video, we'll cover converting a Request for Quotation (RFQ) into a Purchase Order (PO). This is when we commit to buying from a vendor. The PO is a legally binding document, so accuracy is critical. Let's learn the proper process."

[00:30-01:45] When to Convert RFQ to PO
"You convert an RFQ to a Purchase Order when:

1. You've received and evaluated vendor quotes
2. You've selected the winning vendor based on price, quality, and delivery
3. You have approval to proceed with the purchase
4. Budget is confirmed and available
5. For imports, you've confirmed the vendor can meet LC requirements

The RFQ represents a request - it's not a commitment. The PO is the commitment. Once a PO is sent to a vendor, they can begin production or prepare shipment.

For Smart Distribution, this conversion is especially important because for import orders, the PO triggers the LC creation process. Once we confirm a PO, our LC Management module takes over to coordinate with the bank and vendor for the Letter of Credit."

[01:45-03:00] Converting RFQ to PO
"To convert an RFQ, open the RFQ you want to convert. Make sure all the details are accurate - vendor, products, quantities, prices, delivery dates.

Review these key fields:
- Vendor: Correct supplier selected
- Products: All items needed with correct quantities
- Unit Prices: Vendor's quoted prices entered
- Total Amount: Within approved budget
- Delivery Date: Achievable and aligned with needs
- Payment Terms: Agreed with vendor
- Incoterms: Correct for this shipment

Once everything is correct, click the 'Confirm Order' button at the top of the form.

The system will perform some validations:
- Budget availability check
- Vendor credit limit check
- Required fields completion

If everything passes, the RFQ status changes from 'RFQ' to 'Purchase Order,' and a PO number is assigned. The PO number format is PO/YYYY/XXXX where YYYY is the year and XXXX is a sequential number."

[03:00-04:30] Approval Workflow
"Depending on the PO value and your user permissions, the PO might require approval before it's fully confirmed.

Our approval hierarchy is:

Level 1: Procurement Officer - Can approve POs up to $5,000 USD
Level 2: Procurement Manager - Can approve POs up to $25,000 USD  
Level 3: Finance Manager - Can approve POs up to $100,000 USD
Level 4: Managing Director - Required for POs above $100,000 USD

If approval is required, after you click 'Confirm Order,' the system shows a message that approval is pending. The PO status becomes 'To Approve.'

The approver receives a notification. They can:
- Approve: PO becomes fully confirmed
- Reject: PO returns to RFQ status with comments
- Request Changes: PO returns with specific modification requests

You can track the approval status in the PO chatter/messages. Once approved, you'll be notified, and the PO status updates to 'Purchase Order.'

For urgent orders, you can send a message to the approver through the system to expedite."

[04:30-05:45] Sending the Purchase Order
"Once the PO is confirmed (and approved if required), it's time to send it to the vendor.

Click 'Send by Email' to email the PO to the vendor. The system:
- Generates a professional PDF of the PO
- Attaches it to an email with a standard template
- Records the sending in the PO history

Customize the email message with:
- Any special instructions
- LC timeline expectations (for imports)
- Contact person for questions
- Request for order acknowledgment

For imports, you might also mention that the LC will be opened within X days of PO confirmation.

Alternative sending methods:
- Print and Courier: For vendors requiring physical documents
- Vendor Portal: Upload to vendor's B2B system
- Combined with LC: For some relationships, PO and LC instructions go together

Always get vendor acknowledgment of the PO. This confirms they received it and accept the terms."

[05:45-07:00] What Happens After PO Confirmation
"Once the PO is confirmed and sent, several things happen:

For the Procurement Team:
- The PO appears in 'Open Orders' reports
- Delivery tracking begins
- Vendor follow-up activities are scheduled

For Imports (LC Management):
- The PO data flows to the LC Management module
- LC creation process is initiated
- Document requirements checklist is created
- Bank coordination begins

For Accounting:
- A purchase commitment is recorded
- Budget consumption is tracked
- Accruals will be created upon receipt

For Inventory:
- Expected receipts are scheduled
- Planning considers incoming stock
- Reorder point calculations update

The PO now has a life of its own, moving through various stages until goods are received and paid for."

[07:00-07:30] Tracking Purchase Orders
"After sending the PO, you need to track its progress:

Status Tracking - The PO status shows the current state:
- RFQ: Initial request stage
- To Approve: Pending approval
- Purchase Order: Confirmed and sent
- Done: Fully received and invoiced
- Cancelled: Order cancelled

Use the 'Receipts' smart button to see if goods have been received.

Vendor Communication - Log all vendor communications in the PO chatter. This creates a complete history.

Delivery Monitoring - Watch the scheduled delivery date. If delays occur, update the expected date and communicate internally about impacts.

For imports, the LC Management module provides additional tracking of shipment status, document status, and payment milestones."

[07:30-08:00] Call to Action
"Excellent! You now understand how to convert RFQs to Purchase Orders and the importance of this step in the procurement workflow. For imports, this is the trigger that starts the LC process.

In the next video, we'll learn about processing goods receipt when the products arrive.

Practice exercise: In the demo system, convert an RFQ to a PO and observe the status changes and notifications.

Thanks for watching, and see you in Video 14!"

### SCREEN ACTIONS

[00:45] Open an RFQ with vendor quote entered
[01:00] Review vendor, products, and prices
[01:30] Review total amount
[01:50] Click Confirm Order button
[02:10] Show approval required message
[02:30] Show approval workflow notification
[02:50] Approve the PO (as manager)
[03:10] Show status change to "Purchase Order"
[03:30] Click Send by Email
[03:50] Show email with PO PDF attached
[04:10] Customize email message
[04:30] Click Send button
[04:50] Show PO in Open Orders view
[05:10] Navigate to LC Management to show PO link
[05:40] Click Receipts smart button
[06:00] Show delivery tracking
[06:30] Log a vendor communication in chatter
[06:50] Show status bar progression

### VISUAL CUES

- [00:55] Highlight key fields to review
- [01:55] Highlight Confirm Order button
- [02:15] Highlight approval workflow notification
- [03:15] Highlight PO number assignment
- [03:40] Highlight Send by Email button
- [04:00] Highlight PO PDF attachment
- [04:55] Highlight status change
- [05:50] Highlight Receipts smart button

### KEY POINTS TO EMPHASIZE

1. PO is a legally binding commitment
2. Approval required based on PO value
3. PO confirmation triggers LC creation for imports
4. Always get vendor acknowledgment
5. Track PO progress through status and communications

### COMMON MISTAKES TO WARN

- Don't confirm POs without proper approval
- Double-check all terms before sending
- Remember that confirmed POs affect LC initiation
- Always log vendor communications
- Track delivery dates and update for delays

### CALL TO ACTION

"Watch Video 14 to learn about goods receipt. Practice converting RFQs in the demo system."

### RESOURCES

- Related videos: Video 14 (Goods Receipt), LC Management series
- User manual reference: Chapter 13 - Purchase Orders
- Practice exercise: Convert 2 RFQs and track through approval
- Approval authority matrix: Available from management

---

## Video 14: Processing Goods Receipt (GRN)

**Duration:** 12 minutes
**Target Audience:** Warehouse team, Procurement team
**Prerequisites:** Video 13 - Converting RFQ to Purchase Order
**Learning Objectives:**
1. Receive goods accurately against POs
2. Handle partial receipts and quality issues
3. Create Goods Receipt Notes (GRN)
4. Manage batch/lot information for imports

### NARRATION SCRIPT

[00:00-00:30] Introduction
"Welcome back! In this video, we'll cover processing goods receipts - also known as GRN or Goods Receipt Notes. This is when products physically arrive at our warehouse and we record them in the system. Accuracy here is crucial for inventory records and accounting. Let's dive in!"

[00:30-02:00] The Goods Receipt Process
"When goods arrive at our warehouse, whether from local suppliers or international shipments, we follow a standard process:

1. Arrival Notification - The shipment arrives at our gate. Security notifies warehouse.

2. Document Verification - We check shipping documents against our PO to confirm it's our shipment.

3. Unloading - Goods are unloaded and moved to the receiving area.

4. Physical Count - We count and inspect the goods. Check quantities, condition, and any damage.

5. Quality Check - For imports and certain products, QC inspects samples.

6. System Receipt - We create the Goods Receipt in the ERP system.

7. Put-away - Goods are moved to their storage locations.

8. Documentation - Signed receipts, photos of damage (if any), and QC reports are filed.

For import shipments, there are additional steps for customs clearance and landing cost recording, which we'll cover in the LC Management videos."

[02:00-03:30] Accessing Receipts in the System
"Let's see how to access pending receipts in the ERP system.

Navigate to Inventory → Operations → Receipts. This shows all incoming shipments expected.

You can filter by:
- Source Document: Find receipts for a specific PO
- Vendor: Show receipts from a specific supplier
- Status: Draft, Waiting, Ready, Done
- Date: Expected arrival dates

Each receipt shows:
- Reference number
- Source PO
- Vendor name
- Scheduled date
- Status

Click on a receipt to open it. The receipt form shows:
- Vendor and delivery address
- Source PO reference
- Scheduled and actual dates
- Product lines with quantities

The status bar shows: Draft → Waiting → Ready → Done

'Waiting' means we're expecting the shipment. 'Ready' means it's arrived and we're processing. 'Done' means receipt is complete."

[03:30-05:00] Receiving the Goods
"When the physical shipment arrives, open the corresponding receipt in the system. If there isn't one already created, you may need to create it from the PO.

To receive goods:

1. Verify the vendor and PO number match the delivery documents.

2. Click 'Validate' to start the receiving process. If you need to edit quantities first, click 'Edit.'

3. Enter the actual received quantities. For each product line:
   - Done Quantity: How many units actually received
   - If full quantity received: Enter the ordered amount
   - If partial: Enter actual received amount
   - If excess: Enter actual (system will flag for review)

4. For imported FMCG products, you'll also enter:
   - Batch/Lot Number: From the manufacturer's label
   - Expiry Date: Critical for our products with shelf life
   - Manufacturing Date: Optional but useful for tracking

5. Add notes if there are any issues - damaged items, short shipment, quality concerns.

6. Once all quantities are entered, click 'Validate' to complete the receipt.

The system automatically updates inventory levels and creates accounting entries."

[05:00-06:30] Handling Partial Receipts
"Sometimes shipments arrive in multiple parts, or the vendor sends only part of the order.

For partial receipts:

Enter only the quantity actually received in the 'Done' field. Leave the 'Demand' field showing the original order quantity.

When you validate, the system will ask: 'Create Backorder?'

Select 'Yes' to create a backorder for the remaining quantity. This keeps track of what we still expect to receive.

Select 'No' if the vendor won't be sending the rest (order change or cancellation).

After partial receipt:
- Inventory is updated with received quantity
- A new receipt is created for the backorder quantity
- The PO shows partial receipt status
- Accounting records accrual for received goods

When the remaining goods arrive later, process them against the backorder receipt.

For imports, partial receipts are common due to split shipments or customs holds on part of a container. Each partial receipt should be processed separately with accurate documentation."

[06:30-07:45] Quality Control Integration
"For many products, especially imports, quality control is required before goods are accepted into inventory.

When QC is required:
1. Warehouse receives the goods
2. QC team takes samples according to our sampling plan
3. Products are held in a QC hold area (not available for sale yet)
4. QC performs inspections
5. Based on results, goods are either:
   - Accepted: Moved to regular inventory
   - Rejected: Returned to vendor or disposed
   - Accepted with condition: Moved to inventory with notes

In the system, you can track QC status:
- Products can be received into a 'QC Hold' location
- QC inspection results are recorded
- Based on results, products are moved to regular stock or rejection area

For rejected goods, create a return to vendor. The system will generate the return documentation and adjust inventory and accounting accordingly.

Always attach QC reports to the receipt record for audit purposes."

[07:45-09:00] Batch and Expiry Management
"For FMCG imports, batch and expiry tracking is critical. Here's how to handle it:

When receiving goods with batch/lot numbers:

1. Find the batch number printed on the product packaging or carton. It's usually a combination of numbers and letters.

2. Enter this in the 'Lot/Serial Number' field. If the batch doesn't exist in the system, you'll create it.

3. Enter the expiry date exactly as shown on the product. Format: DD/MM/YYYY or as per product label.

4. The system will calculate days until expiry and flag if products are near expiry.

5. If a shipment has multiple batches, each batch should be entered as a separate line with its own quantity and dates.

Important notes:
- Never receive products past their expiry date
- Products with less than 6 months remaining should be flagged for priority sale
- FIFO (First In First Out) is enforced by the system based on expiry dates
- Batch information is required for traceability and recall management

For Smart Distribution, we track batches from receipt through sales to enable full traceability of every product."

[09:00-10:00] Handling Discrepancies and Issues
"Sometimes there are issues with received goods. Here's how to handle common problems:

Short Shipment (received less than ordered):
- Enter actual received quantity
- Create backorder for missing items
- Notify procurement team to follow up with vendor
- Document with photos if cartons appear tampered

Over Shipment (received more than ordered):
- Enter actual received quantity
- Notify procurement - they may accept the excess or arrange return
- Don't just keep excess without approval

Damaged Goods:
- Take photos immediately
- Note damage on receipt document
- Segregate damaged items
- QC inspects to determine if usable
- Create return for damaged goods
- File claim with shipping company if transport damage

Wrong Products:
- Don't accept if clearly wrong
- If accepted by mistake, create return immediately
- Document the error

Quality Issues:
- Hold products in QC area
- Complete QC inspection
- Reject if standards not met
- Vendor may offer discount for minor issues - get approval

Always communicate discrepancies to procurement and accounting promptly."

[10:00-11:00] Completing the Receipt
"After all goods are counted, inspected, and any issues documented:

1. Review the receipt form one more time
2. Ensure all quantities are accurate
3. Verify batch and expiry information is complete
4. Add any necessary notes or attachments
5. Click 'Validate' to finalize the receipt

When validated:
- Inventory is updated (stock levels increase)
- Accounting entry created (debit Inventory, credit Accrual)
- The PO status updates to show receipt progress
- If fully received, PO moves toward closure
- Trigger for vendor billing (3-way match process)

Print the Goods Receipt Note (GRN) for physical filing. The GRN serves as proof of receipt and is matched with the vendor's invoice during bill processing.

Attach to the receipt record:
- Signed delivery note from transporter
- Photos of any damage
- QC inspection report
- Any correspondence with vendor about issues

This documentation is essential for disputes and audits."

[11:00-12:00] Call to Action
"Excellent! You now know how to process goods receipts accurately, including handling partial receipts, quality control, and batch tracking. This ensures our inventory records are accurate and products are traceable.

In the next video, we'll learn about handling purchase returns when we need to send goods back to vendors.

Practice exercise: In the demo system, process a goods receipt including entering batch numbers and expiry dates.

Thanks for watching, and see you in Video 15!"

### SCREEN ACTIONS

[00:45] Navigate to Inventory → Operations → Receipts
[01:00] Show list of pending receipts
[01:20] Click on a receipt to open
[01:40] Show receipt form layout
[02:00] Click Edit to enter received quantities
[02:20] Enter done quantity for first product
[02:45] Click on lot/serial number field
[03:00] Enter batch number
[03:15] Enter expiry date
[03:45] Enter partial quantity (demonstrate backorder)
[04:00] Click Validate with partial quantity
[04:15] Select "Create Backorder"
[04:30] Show backorder created
[04:50] Show QC hold location selection
[05:15] Record QC inspection result
[05:45] Show batch management popup
[06:00] Enter multiple batch lines
[06:30] Add note about damaged item
[06:45] Attach photo to receipt record
[07:00] Click Validate to complete receipt
[07:20] Show inventory update notification
[07:40] Print GRN report
[07:55] Show PO status updated

### VISUAL CUES

- [01:10] Highlight receipt status indicators
- [02:25] Highlight done quantity field
- [02:50] Highlight batch number field
- [03:20] Highlight expiry date field
- [04:10] Highlight backorder dialog
- [04:55] Highlight QC location dropdown
- [05:25] Highlight QC result selection
- [06:05] Show split batch lines
- [07:05] Highlight Validate button
- [07:45] Highlight GRN print option

### KEY POINTS TO EMPHASIZE

1. Accurate quantity entry is critical for inventory and accounting
2. Always record batch numbers and expiry dates for FMCG products
3. Create backorders for partial receipts
4. Document all discrepancies with photos and notes
5. Complete QC before moving goods to regular inventory

### COMMON MISTAKES TO WARN

- Don't skip batch and expiry data entry
- Never receive expired products
- Always validate actual received quantities, not just ordered quantities
- Document damage immediately with photos
- Don't put goods into regular stock before QC approval

### CALL TO ACTION

"Watch Video 15 to learn about purchase returns. Practice processing receipts in the demo system."

### RESOURCES

- Related videos: Video 15 (Purchase Returns), Video 38 (GRN in Inventory)
- User manual reference: Chapter 14 - Goods Receipt
- Practice exercise: Process 3 different receipt scenarios
- Batch tracking guide: Available from warehouse manager

---

## Video 15: Handling Purchase Returns

**Duration:** 8 minutes
**Target Audience:** Warehouse team, Procurement team
**Prerequisites:** Video 14 - Processing Goods Receipt
**Learning Objectives:**
1. Process returns to vendors correctly
2. Create return orders and documentation
3. Handle vendor credits
4. Track return status

### NARRATION SCRIPT

[00:00-00:30] Introduction
"Welcome back! In this video, we'll cover purchase returns - sending goods back to our vendors. Returns might be needed due to quality issues, wrong items received, or excess stock. Processing returns correctly maintains vendor relationships and accurate inventory."

[00:30-02:00] Reasons for Purchase Returns
"We return goods to vendors for several reasons:

Quality Issues - Products don't meet our quality standards despite passing initial inspection. This might be discovered during warehouse operations or customer complaints.

Damaged in Transit - Goods arrived damaged, and the vendor or shipping company is responsible.

Wrong Items - We received products different from what we ordered.

Expired Products - For FMCG, if products arrive with insufficient shelf life per our agreement.

Excess Stock - Occasionally we return excess inventory if agreed with vendor (rare for imports).

Recall - Manufacturer recall of specific batches.

Price Disputes - Vendor overcharged and we return goods rather than accept credit note.

Each return type follows a similar process but may have different documentation requirements. For imports, returns are more complex due to customs and shipping costs."

[02:00-03:30] Creating a Return Order
"To process a return, we create a Return Order in the system. Start from the original receipt or PO.

Navigate to the original Goods Receipt for the products being returned. Click the 'Return' button at the top.

The Return dialog opens showing all products from that receipt. For each product:
- Enter the quantity to return
- Specify the reason
- Add any notes

Enter only the quantity actually being returned. If returning part of a batch, make sure you select the correct batch number.

Select or enter the reason for return:
- Damaged
- Quality Issue
- Wrong Product
- Expired
- Other

Add detailed notes explaining the specific issue. This documentation is important for vendor disputes and quality tracking.

Click 'Return' to create the Return Order.

The system generates a Return Order with a unique reference number. This document authorizes the warehouse to pick and ship the goods back to the vendor."

[03:30-04:45] Return Approval and Documentation
"Depending on the return value and reason, approval may be required.

Approval requirements:
- Returns under 10,000 BDT: Warehouse manager approval
- Returns 10,000-50,000 BDT: Procurement manager approval
- Returns over 50,000 BDT: Finance manager approval
- Quality-related returns: Always require QC manager approval

The Return Order status shows:
- Draft: Created, not yet submitted
- To Approve: Submitted for approval
- Approved: Ready to process
- Done: Goods shipped and received by vendor

Required documentation typically includes:
- Return Order from system
- Photos of damaged/defective goods
- QC inspection report
- Copy of original receipt
- Vendor correspondence about the issue

For imports, additional documents may be needed:
- Customs export documentation
- Shipping instructions
- Original import documents reference

Attach all documentation to the Return Order record."

[04:45-06:00] Processing the Physical Return
"Once approved, the warehouse processes the physical return:

1. Pick the goods from inventory
2. Package appropriately for shipment
3. Prepare shipping documentation
4. Arrange transport (vendor pickup or we ship)
5. Update the system when goods leave our warehouse

In the system:
- Open the Return Order
- Click 'Validate' to confirm goods are picked and ready
- When goods leave our facility, the status updates
- If using our shipping, add tracking information

The system automatically:
- Reduces inventory for the returned quantity
- Creates accounting entries reversing the original receipt
- Tracks the return until vendor acknowledges receipt

For imports being returned:
- Coordinate with shipping agent for export customs
- Ensure proper documentation for customs
- Track shipment to vendor
- Confirm vendor receipt

Import returns are costly, so we typically negotiate vendor credits or replacements rather than physical returns when possible."

[06:00-07:00] Vendor Credits and Reimbursement
"When goods are returned, we expect compensation from the vendor. This can take several forms:

Credit Note - Vendor issues a credit note reducing what we owe them. This is the most common for ongoing relationships.

Replacement - Vendor sends replacement goods at no charge. The return and new shipment are processed separately.

Refund - Vendor sends payment back to us. This is recorded as a vendor payment receipt.

Price Adjustment - For minor issues, vendor may offer price reduction on future shipments rather than return.

Processing vendor credits:

When you receive a credit note from the vendor:
1. Go to the original vendor bill or PO
2. Click 'Add Credit Note'
3. Enter the credit note details from the vendor
4. Validate the credit note
5. Reconcile it against open vendor bills or keep as vendor credit

The system tracks vendor credits and applies them to future bills automatically or manually as needed."

[07:00-08:00] Call to Action
"Great! You now understand how to process purchase returns from creation through vendor credit. While we aim to minimize returns through good procurement practices, knowing how to handle them correctly is essential.

In the next video, we'll learn about creating vendor bills when we receive invoices from suppliers.

Practice exercise: In the demo system, create a return order for a damaged product and process it through to credit note.

Thanks for watching, and see you in Video 16!"

### SCREEN ACTIONS

[00:45] Navigate to a received receipt
[01:00] Click Return button
[01:15] Show return creation dialog
[01:30] Enter return quantity
[01:45] Select reason from dropdown
[02:00] Add detailed notes
[02:15] Click Return to create order
[02:30] Show Return Order form
[02:45] Click Request Approval
[03:00] Attach photos to return
[03:30] Click Validate to confirm picking
[03:45] Enter shipping tracking information
[04:00] Show inventory reduction
[04:30] Receive vendor credit note
[04:45] Navigate to vendor bill
[05:00] Click Add Credit Note
[05:15] Enter credit note details
[05:30] Validate credit note
[05:45] Show vendor credit balance
[06:00] Reconcile credit against bill
[06:30] Show return analysis report

### VISUAL CUES

- [00:50] Highlight Return button
- [01:35] Highlight return quantity field
- [01:50] Highlight reason dropdown
- [02:20] Highlight approval status
- [03:10] Highlight attachment area
- [03:40] Highlight Validate button
- [04:50] Highlight Add Credit Note button
- [05:40] Highlight vendor credit amount

### KEY POINTS TO EMPHASIZE

1. Document return reasons thoroughly for vendor disputes
2. Get proper approval before processing returns
3. Maintain all supporting documentation
4. Process vendor credits promptly when received
5. Track returns to identify vendor quality issues

### COMMON MISTAKES TO WARN

- Don't process returns without proper approval
- Always document quality issues with photos
- Don't forget to record vendor credits when received
- Track returns to ensure vendor acknowledges receipt
- Reconcile credits against outstanding bills

### CALL TO ACTION

"Watch Video 16 to learn about vendor bills. Practice creating return orders in the demo system."

### RESOURCES

- Related videos: Video 16 (Vendor Bills)
- User manual reference: Chapter 15 - Purchase Returns
- Practice exercise: Process 2 return scenarios
- Return policy document: Available from procurement

---

## Video 16: Creating Vendor Bills

**Duration:** 10 minutes
**Target Audience:** Procurement team, Accounting team
**Prerequisites:** Video 14 - Processing Goods Receipt
**Learning Objectives:**
1. Create accurate vendor bills from POs
2. Match bills to receipts (3-way match)
3. Handle price and quantity discrepancies
4. Manage multi-currency bills for imports

### NARRATION SCRIPT

[00:00-00:30] Introduction
"Welcome back! In this video, we'll cover vendor bills - recording invoices we receive from suppliers. This is a critical step that connects procurement to accounting. For imports with multi-currency transactions, accuracy is especially important. Let's learn the process!"

[00:30-01:45] Understanding Vendor Bills
"A vendor bill is an invoice we receive from a supplier for goods or services purchased. In our ERP, vendor bills:

- Record the amount we owe to vendors
- Create accounting entries (debit Expense/Inventory, credit Accounts Payable)
- Are matched to purchase orders and receipts (3-way match)
- Trigger payment processing
- Provide data for cash flow forecasting

For Smart Distribution, we handle two types of vendor bills:

1. Local Purchase Bills - From Bangladesh suppliers, usually in BDT
2. Import Bills - From international suppliers, usually in foreign currency (USD, EUR, CNY)

Import bills have additional complexity:
- Currency conversion to BDT
- LC-related charges
- Potential for multiple bills (proforma, commercial, final)
- Landing cost allocation

Let's start with the standard bill creation process."

[01:45-03:15] Creating Bills from Purchase Orders
"The most common way to create a vendor bill is from a purchase order. This ensures the bill is linked to the authorized purchase and received goods.

Navigate to Purchase → Orders → Purchase Orders. Find the PO for which you've received a vendor invoice.

Open the PO and look at the top. You'll see a 'Create Bill' button. Before clicking it, verify:
- All goods have been received (or received portion being billed)
- The vendor invoice matches the PO and receipt
- Pricing is as agreed

Click 'Create Bill.' The system generates a draft vendor bill pre-populated with:
- Vendor name
- PO reference
- Product lines with quantities from the receipt
- Prices from the PO

The bill status is 'Draft.' You can edit it to match the actual vendor invoice received.

Compare the draft bill line-by-line with the physical vendor invoice:
- Vendor name and address match
- Invoice number and date are correct
- Products and quantities match
- Unit prices match
- Totals match
- Tax treatment is correct

If everything matches, you're ready to validate. If there are discrepancies, we'll handle those next."

[03:15-04:30] The 3-Way Match Process
"Our system enforces 3-way matching for vendor bills. This means the bill is compared to:

1. Purchase Order - Was this purchase authorized? At what price?
2. Goods Receipt - Were the goods actually received? In what quantity?
3. Vendor Bill - What is the vendor charging?

The system flags discrepancies:

Quantity Mismatch - Bill quantity differs from received quantity. This could mean:
- Partial shipment not yet fully received
- Vendor billing for unshipped goods
- Error in receipt recording

Price Mismatch - Bill price differs from PO price. This could mean:
- Price changed after PO (should have been updated)
- Vendor error on invoice
- Additional charges not on PO

When discrepancies exist, you have options:
- Adjust the bill to match PO and receipt
- Create bill for received quantity only
- Escalate to procurement for resolution
- Reject the bill and request correction from vendor

For imports, 3-way matching is critical because discrepancies affect LC payments and landed costs."

[04:30-06:00] Handling Discrepancies
"Let's handle common billing discrepancies:

Quantity Discrepancy:
If the vendor billed for 100 units but you only received 90:
1. Don't just pay the full bill
2. Edit the bill line and change quantity to 90
3. Add a note explaining the discrepancy
4. Contact vendor about the missing 10 units
5. Create a separate bill later when remaining goods arrive

Price Discrepancy:
If the vendor's price differs from the PO:
1. Check if there was a legitimate price change agreed after PO
2. If yes, update the PO first, then adjust the bill
3. If no, contact vendor for corrected invoice
4. Don't validate bills with incorrect pricing without authorization

Additional Charges:
Vendor might add shipping, handling, or bank charges not on the PO:
1. Review PO terms - who pays for what (Incoterms)
2. If charges are legitimate per terms, add them as additional lines
3. If not legitimate, dispute with vendor

For imports with LC:
- Bank charges are typically our responsibility
- Discrepancy charges occur if documents don't match LC
- These should be coded to LC charges, not added to product cost

Always document discrepancies and resolutions for audit purposes."

[06:00-07:15] Multi-Currency Bills for Imports
"Import vendor bills often involve foreign currencies. Here's how to handle them:

When creating a bill for an import PO:
1. The system defaults to the PO currency (USD, EUR, etc.)
2. Enter amounts in the foreign currency as shown on the vendor invoice
3. The system calculates the BDT equivalent using the exchange rate

Exchange Rate Handling:
- The system uses the exchange rate from the 'Bill Date'
- If you have a specific agreed rate, you can override it
- For LC payments, use the rate at which the LC was negotiated

Exchange Rate Differences:
- If rate changes between PO and bill, variances are recorded
- These go to 'Exchange Rate Gain/Loss' account
- This is automatic - you don't need to calculate manually

LC-Related Bills:
- Vendor commercial invoice (foreign currency)
- Bank charges for LC (BDT)
- Insurance (may be foreign or local currency)
- Freight forwarder charges (typically USD or BDT)

Each should be recorded separately with correct currency and coding.

The Landing Cost module will later allocate these costs to product costs, but for now, record them accurately as accounts payable."

[07:15-08:00] Validating and Recording the Bill
"Once the bill is accurate and matches the supporting documents:

1. Review all lines one more time
2. Check the total amount
3. Verify the due date based on payment terms
4. Add any internal notes or references
5. Attach a scanned copy of the vendor invoice

Click 'Confirm' to validate the bill.

When confirmed:
- Status changes from 'Draft' to 'Posted'
- Accounting entries are created
- The bill appears in vendor account statement
- It's available for payment processing
- Aging reports include this bill

The PO status updates to show billing progress. If fully received and billed, the PO is considered complete.

For imports, validated bills trigger:
- LC payment processing (for LC bills)
- Landing cost calculations
- Cash flow updates

Always validate bills promptly - delayed recording affects financial reporting and vendor relations."

[08:00-09:00] Bill Verification and Approval
"Depending on your role and the bill amount, approval may be required:

Approval Levels:
- Bills up to 50,000 BDT: Accounting staff can validate
- Bills 50,000-200,000 BDT: Accounting manager approval
- Bills over 200,000 BDT: Finance manager or Director approval
- Import bills: Always require additional verification

Verification Checklist:
- [ ] PO exists and is approved
- [ ] Goods received and GRN created
- [ ] Bill matches PO and GRN (3-way match)
- [ ] Prices are correct
- [ ] Calculations are accurate
- [ ] Vendor details are correct
- [ ] Tax treatment is correct
- [ ] Supporting documents attached

For import bills, additional checks:
- [ ] LC reference matches
- [ ] Exchange rate is appropriate
- [ ] Bank charges are reasonable
- [ ] Documents are complete for customs

Approval delays can affect vendor payments and relationships, so process bills promptly."

[09:00-10:00] Call to Action
"Excellent! You now understand how to create, verify, and validate vendor bills. This is a critical control point that ensures we only pay for authorized, received goods at agreed prices.

In the next video, we'll learn about making vendor payments and managing accounts payable.

Practice exercise: In the demo system, create a vendor bill from a PO, verify the 3-way match, and validate it.

Thanks for watching, and see you in Video 17!"

### SCREEN ACTIONS

[00:45] Navigate to Purchase → Orders → Purchase Orders
[01:00] Open a received PO
[01:15] Click Create Bill button
[01:30] Show draft vendor bill
[01:45] Compare with sample vendor invoice
[02:00] Show PO reference link
[02:15] Show GRN reference
[02:30] Edit a bill line
[02:45] Change quantity to match receipt
[03:00] Add note about discrepancy
[03:30] Show 3-way match indicators
[03:50] Highlight quantity matching
[04:00] Highlight price matching
[04:45] Add additional charge line
[05:30] Show multi-currency fields
[05:45] Show exchange rate
[06:00] Calculate BDT equivalent
[06:30] Attach vendor invoice PDF
[06:45] Click Confirm to validate
[07:00] Show status change to Posted
[07:15] Show accounting entries
[07:30] Navigate to vendor account statement
[07:50] Show bill in aging report

### VISUAL CUES

- [01:10] Highlight Create Bill button
- [01:35] Highlight bill line items
- [02:35] Highlight discrepancy warning
- [03:40] Highlight 3-way match status icons
- [04:15] Highlight price variance
- [05:35] Highlight currency field
- [05:50] Highlight exchange rate field
- [06:50] Highlight Confirm button
- [07:25] Highlight accounting journal entries

### KEY POINTS TO EMPHASIZE

1. Always perform 3-way match (PO, Receipt, Bill)
2. Never validate bills with unresolved discrepancies
3. Use correct exchange rates for import bills
4. Document all discrepancies and resolutions
5. Get proper approval before validating large bills

### COMMON MISTAKES TO WARN

- Don't validate bills before goods are received
- Always check that prices match the PO
- Don't ignore discrepancy warnings
- Remember to attach vendor invoice PDF
- Validate bills promptly to maintain accurate payables

### CALL TO ACTION

"Watch Video 17 to learn about vendor payments. Practice creating bills in the demo system."

### RESOURCES

- Related videos: Video 17 (Vendor Payments), LC Management series
- User manual reference: Chapter 16 - Vendor Bills
- Practice exercise: Create bills with various scenarios
- Approval matrix: Available from finance

---

## Video 17: Making Vendor Payments

**Duration:** 8 minutes
**Target Audience:** Accounting team
**Prerequisites:** Video 16 - Creating Vendor Bills
**Learning Objectives:**
1. Record vendor payments accurately
2. Handle different payment methods
3. Process partial payments and advances
4. Reconcile payments with bills

### NARRATION SCRIPT

[00:00-00:30] Introduction
"Welcome back! In this video, we'll cover making payments to vendors - recording when we pay our suppliers. This completes the purchase-to-pay cycle. Timely, accurate payments maintain good vendor relationships and proper financial records."

[00:30-01:45] Understanding Vendor Payments
"Vendor payments are recorded in the system when we pay our suppliers. This includes:

- Payments for goods received
- Advance payments before delivery
- Partial payments
- LC payments for imports
- Settlement of debit notes

Payment methods we use:
- Bank Transfer (wire, online banking)
- Checks
- Letters of Credit
- Mobile Banking (for small local vendors)
- Cash (rare, for minor amounts)

Key principles:
- Pay only validated bills (3-way match complete)
- Pay according to agreed terms
- Record payments promptly
- Keep documentation for audit

For imports, LC payments are handled through the LC Management module, but the accounting entries flow through the same payment system."

[01:45-03:00] Recording Payment on a Bill
"The most common way to record a payment is directly on a vendor bill.

Navigate to Accounting → Vendors → Bills. Find the bill you want to pay.

Open the bill and verify:
- It's validated (status 'Posted')
- Amount is correct
- Due date is appropriate for payment
- Vendor bank details are available

Click the 'Register Payment' button at the top.

The Register Payment dialog opens:

Journal - Select payment method:
- Bank: For wire transfers, online banking
- Cash: For cash payments
- Check: For check payments

Payment Method - Specific method within the journal

Amount - Defaults to full bill amount; change for partial payments

Payment Date - Date the payment is/will be made

Memo - Reference number (check number, transaction reference)

Click 'Create Payment' to record it.

The bill status updates to 'Paid' (or 'Partial' if partial payment)."

[03:00-04:15] Payment Methods and Documentation
"Different payment methods require different documentation:

Bank Transfer:
- Obtain vendor's bank details (name, account, routing)
- Process through online banking or at bank
- Get transaction reference number
- Record payment with reference

Check:
- Prepare check with correct payee and amount
- Get authorized signatures
- Record check number in payment
- Send check to vendor
- Update when check is cashed

Letter of Credit:
- LC is opened through bank
- Payment happens when documents are presented
- Bank handles the actual transfer
- We record based on bank debit advice

Mobile Banking:
- For small amounts to local vendors
- Use bKash, Nagad, or Rocket
- Record transaction ID
- Keep screenshot as proof

Always attach proof of payment to the bill record:
- Bank transfer receipt
- Check copy
- LC documents
- Mobile banking confirmation"

[04:15-05:30] Partial Payments and Advances
"Sometimes we make partial payments or pay in advance:

Partial Payments:
- In Register Payment, change Amount to partial amount
- Bill shows remaining balance
- Make additional payments later
- Common for large bills or cash flow management

Advance Payments:
When paying before receiving goods:
1. Create a payment without bill reference
2. Go to Accounting → Vendors → Payments
3. Create payment, select vendor, enter amount
4. This creates a vendor credit

When goods arrive and bill is received:
1. Create the vendor bill normally
2. Reconcile the advance payment against the bill
3. Pay any remaining balance

LC Advance Payments:
For imports with LC requiring advance:
- Record advance as described above
- When LC is utilized, reconcile against the final bill
- Track advances to ensure they're properly applied

Always document the purpose of partial or advance payments for clarity."

[05:30-06:30] Payment Reconciliation
"Reconciliation matches payments to bills, ensuring accounts are accurate.

Automatic Reconciliation:
- When you pay a specific bill, it's automatically reconciled
- The bill shows as Paid
- Vendor balance is updated

Manual Reconciliation:
When payments don't match specific bills (advances, bulk payments):
1. Go to Accounting → Vendors → Payments
2. Find the open payment (unreconciled)
3. Click 'Reconcile'
4. Select the bill(s) to apply payment to
5. System applies FIFO (oldest bills first) or you can choose
6. Confirm reconciliation

For vendors with many transactions, use the Reconciliation tool:
1. Go to Accounting → Actions → Reconciliation
2. Select the vendor
3. System shows open debits (bills) and credits (payments)
4. Match them and confirm

Regular reconciliation ensures:
- Vendor statements match our records
- No duplicate payments
- Accurate financial reporting
- Clean audit trail"

[06:30-07:30] Payment Scheduling and Cash Flow
"Managing when to pay is important for cash flow:

Payment Terms:
- Pay according to agreed terms (30 days, 60 days, etc.)
- Early payment discounts - calculate if worthwhile
- Late payment penalties - avoid by paying on time

Cash Flow Management:
- Use Aged Payables report to see upcoming payments
- Prioritize based on:
  - Due dates
  - Vendor importance
  - Early payment discounts
  - Cash availability

Payment Scheduling:
- Schedule batch payments weekly or bi-weekly
- Group payments by bank for efficiency
- Review and approve payment run before execution

For imports with LC:
- LC payments happen on presentation of documents
- Can't delay beyond LC terms
- Ensure funds available when documents arrive
- Monitor LC expiry dates closely

Good payment practices maintain vendor relationships and optimize cash flow."

[07:30-08:00] Call to Action
"Excellent! You now know how to record vendor payments, handle different payment methods, and reconcile accounts. This completes the purchase-to-pay cycle.

In the next video, we'll explore Purchase reports and analysis.

Practice exercise: In the demo system, record payments for several bills using different methods.

Thanks for watching, and see you in Video 18!"

### SCREEN ACTIONS

[00:45] Navigate to Accounting → Vendors → Bills
[01:00] Open a posted bill
[01:15] Click Register Payment button
[01:30] Show Register Payment dialog
[01:45] Select Journal = Bank
[02:00] Show Payment Method options
[02:15] Show Amount field
[02:30] Enter memo/reference
[02:45] Click Create Payment
[03:00] Show bill status change to Paid
[03:15] Show payment methods list
[03:45] Show check preparation
[04:15] Open another bill for partial payment
[04:30] Change Amount to partial
[04:45] Click Create Payment
[05:00] Show bill status as Partial
[05:15] Navigate to Accounting → Vendors → Payments
[05:30] Create advance payment
[05:45] Show vendor credit created
[06:00] Navigate to Reconciliation
[06:15] Show open items for vendor
[06:30] Match payment to bill
[06:45] Show reconciled status
[07:00] Show Aged Payables report

### VISUAL CUES

- [01:05] Highlight Register Payment button
- [01:35] Highlight Journal dropdown
- [02:05] Highlight Payment Method
- [02:40] Highlight Memo field
- [03:05] Highlight Paid status badge
- [04:35] Highlight partial amount entry
- [05:00] Highlight Partial status
- [06:20] Highlight reconciliation interface
- [06:40] Highlight matched items

### KEY POINTS TO EMPHASIZE

1. Pay only validated bills with 3-way match complete
2. Record payments promptly with proper references
3. Attach proof of payment for audit trail
4. Reconcile regularly to maintain accurate payables
5. Manage payment timing for optimal cash flow

### COMMON MISTAKES TO WARN

- Don't pay unvalidated bills
- Always record payment references accurately
- Remember to reconcile advances against bills
- Don't delay recording payments
- Ensure proper authorization for large payments

### CALL TO ACTION

"Watch Video 18 to learn about purchase reports. Practice recording payments in the demo system."

### RESOURCES

- Related videos: Video 18 (Purchase Reports)
- User manual reference: Chapter 17 - Vendor Payments
- Practice exercise: Record 5 different payment scenarios
- Payment authorization matrix: Available from finance

---

## Video 18: Purchase Reports

**Duration:** 6 minutes
**Target Audience:** Procurement managers, Management
**Prerequisites:** Video 11 - Purchase Process Overview
**Learning Objectives:**
1. Access and interpret purchase reports
2. Analyze vendor performance
3. Monitor procurement metrics
4. Generate reports for decision making

### NARRATION SCRIPT

[00:00-00:30] Introduction
"Welcome to the final video in the Purchase module series! In this video, we'll explore the reporting capabilities that help you analyze procurement performance, vendor relationships, and spending patterns. Good reporting leads to better purchasing decisions."

[00:30-01:30] Accessing Purchase Reports
"To access purchase reports, navigate to Purchase → Reporting. You'll see several report options:

Purchase Analysis - Overview of all purchase orders, RFQs, and spending by various dimensions.

Vendor Performance - Analysis of vendor reliability, pricing, and quality metrics.

Procurement Analysis - Detailed analysis of procurement activities and efficiency.

Let's start with the main Purchase Analysis report.

The report interface is similar to the Sales reports you learned about earlier. You have:
- Filters to narrow the data
- Group By to organize results
- Different views (Graph, Pivot, List)
- Export options

Use the date filters to focus on specific periods - this month, last quarter, year-to-date, or custom ranges."

[01:30-03:00] Key Purchase Reports
"Let me highlight the most useful reports for procurement management:

Purchase by Vendor:
Group the Purchase Analysis by Vendor. This shows:
- Total spend with each vendor
- Number of orders placed
- Average order value
- Trends over time

Use this to identify your key suppliers and ensure you're managing those relationships well.

Purchase by Product Category:
Group by Product Category to see where money is being spent. This helps with:
- Category management
- Budget allocation
- Identifying consolidation opportunities

Purchase by Month:
Group by Order Date (by month) to see spending trends. This helps with:
- Cash flow forecasting
- Seasonal pattern identification
- Budget vs actual analysis

Pending Orders Report:
Filter by status 'Purchase Order' to see open orders. This shows:
- What's on order but not yet received
- Expected delivery dates
- Potential delays

Late Deliveries:
Filter for orders past their expected date. This is your follow-up list for vendor management."

[03:00-04:30] Vendor Performance Analysis
"Tracking vendor performance is crucial for maintaining quality and reliability. Key metrics to monitor:

On-Time Delivery Rate:
- Percentage of orders delivered on or before the promised date
- Calculate: (On-time deliveries / Total deliveries) × 100
- Target: >95% for critical vendors

Price Competitiveness:
- Compare vendor prices to market rates
- Track price trends over time
- Identify vendors with frequent price increases

Quality Metrics:
- Return rate by vendor (returns / total receipts)
- QC rejection rate
- Customer complaints linked to vendor

Lead Time Performance:
- Compare actual lead time to quoted lead time
- Identify vendors consistently late
- Plan safety stock accordingly

Use the Vendor report to see these metrics. Poor-performing vendors should be discussed and may need replacement if performance doesn't improve."

[04:30-05:30] Custom Reports and Export
"For specific analysis needs, create custom reports:

Using Pivot Tables:
1. Switch to Pivot view
2. Drag fields to rows and columns
3. Select measures (Amount, Quantity, Count)
4. Drill down into details

Example custom analysis:
- Rows: Vendor, Columns: Month, Values: Total Amount
- Shows monthly spending by vendor in a matrix

Saving Reports:
Once you configure a useful report:
1. Click Favorites → Save Current Search
2. Name it descriptively
3. It appears in your Favorites menu for quick access

Exporting:
Export reports to Excel for:
- Additional calculations
- Custom formatting
- Presentation charts
- Distribution to stakeholders

Formats: XLSX, CSV, PDF

Scheduled Reports:
Set up automatic report delivery weekly or monthly. Contact IT to configure this."

[05:30-06:00] Call to Action and Conclusion
"That concludes our Purchase module training series! You now understand:

- The complete purchase workflow from RFQ to payment
- How to create RFQs and Purchase Orders
- Processing goods receipts with quality control
- Handling returns and vendor bills
- Making payments and reconciling accounts
- Analyzing procurement performance

For imports, the process extends into LC Management, which has its own detailed video series.

Remember, efficient procurement:
- Gets the right products at the right price
- Maintains good vendor relationships
- Controls costs and cash flow
- Supports inventory availability

Continue practicing in the demo environment, and don't hesitate to ask for help when needed.

Thank you for completing the Purchase module training!"

### SCREEN ACTIONS

[00:40] Navigate to Purchase → Reporting
[00:55] Click Purchase Analysis
[01:10] Show default report view
[01:25] Apply date filter
[01:40] Group by Vendor
[02:00] Show vendor spending breakdown
[02:20] Group by Product Category
[02:40] Show category spending
[03:00] Filter by status = Purchase Order
[03:20] Show pending orders
[03:40] Filter for late deliveries
[04:00] Navigate to Vendor report
[04:15] Show vendor performance metrics
[04:40] Switch to Pivot view
[04:55] Configure custom pivot table
[05:15] Save to Favorites
[05:30] Export to Excel

### VISUAL CUES

- [00:50] Highlight Reporting menu
- [01:00] Highlight Purchase Analysis
- [01:45] Highlight vendor grouping
- [02:25] Highlight category breakdown
- [03:10] Highlight status filter
- [03:50] Highlight late delivery indicators
- [04:25] Highlight performance metrics
- [05:20] Highlight Favorites menu

### KEY POINTS TO EMPHASIZE

1. Regular reporting helps identify procurement trends
2. Monitor vendor performance metrics continuously
3. Use custom reports for specific analysis needs
4. Export reports for presentation and distribution
5. Review reports regularly for continuous improvement

### COMMON MISTAKES TO WARN

- Don't ignore reports - use them for decision making
- Ensure date ranges are correct for meaningful analysis
- Compare like periods (e.g., month-over-month)
- Share relevant reports with stakeholders

### CALL TO ACTION

"Complete practice exercises in the training portal. Move on to LC Management videos for import-specific training."

### RESOURCES

- Related videos: LC Management series (Videos 19-30)
- User manual reference: Chapter 18 - Purchase Reporting
- Practice exercise: Create 3 custom reports
- Reporting guide: Available from IT support

---

112,500 BDT gain
- Lower landed cost
- Better margin

Each scenario requires different handling and has different cost implications."

[12:00-13:00] Summary and Key Takeaways
"Case Study Summary:

Timeline:
- Feb 20: LC Application
- Feb 22: Approved
- Feb 25: LC Issued
- Mar 16: Shipment
- Mar 25: Documents presented
- Apr 1: Documents arrived
- Apr 8: Accepted
- Apr 14: Goods in warehouse
- May 15: Payment
- May 16: LC Closed

Costs:
- FOB Value: $45,000 (5,062,500 BDT)
- Total Landed: 6,517,562.50 BDT
- Landed cost per carton: 3,258.78 BDT
- Additional costs over FOB: 28.7%

Key Takeaways:
1. Planning is essential - start LC process early
2. Buffer in dates and values prevents amendments
3. Vendor document quality saves money and time
4. Exchange rate risk is real - consider hedging
5. Track all costs for accurate product costing
6. Same-group banks facilitate faster processing
7. Clear LC terms prevent discrepancies
8. Document delays cost money at port
9. Usance LCs help cash flow but cost acceptance fees
10. Integrated system tracks everything from PO to landed cost

This case demonstrates a successful, well-managed LC transaction."

[13:00-15:00] Call to Action and Series Conclusion
"Congratulations! You've completed the comprehensive LC Management case study and the entire LC Management video series!

You now have:
- Understanding of LC fundamentals
- Knowledge of the complete LC lifecycle
- Skills to create and manage LCs in the ERP
- Ability to handle documents and discrepancies
- Tools to track and report on LC operations
- Best practices for optimization
- Real-world application through this case study

Next Steps:
1. Practice in the demo environment with different scenarios
2. Complete the LC Management certification quiz
3. Apply these skills in your daily work
4. Share knowledge with colleagues
5. Continuously improve based on experience

Resources Available:
- All 12 LC Management videos for reference
- User manual and quick reference guides
- Templates and checklists
- Support from finance and procurement teams
- Regular refresher training sessions

Remember:
- LCs are critical to our import business
- Accuracy saves time and money
- Relationships matter - with vendors and banks
- Continuous improvement is key
- The system supports you, but your expertise drives success

Thank you for your attention throughout this series. You are now equipped to manage Letters of Credit effectively for Smart Distribution!

For questions or support, contact:
- Finance Team: finance@smartdistributionbd.com
- Procurement Team: procurement@smartdistributionbd.com
- IT Support: support@smartdistributionbd.com

Good luck with your LC management responsibilities!"

### SCREEN ACTIONS

[01:00] Show case study overview slide
[01:30] Show PO creation
[02:00] Show LC application form with values
[02:30] Show approval workflow progression
[03:00] Show bank processing status
[03:30] Show shipment details entry
[04:00] Show document upload and verification
[04:30] Show document acceptance
[05:00] Show B/L and goods receipt
[05:30] Show customs clearance
[06:00] Show warehouse receipt
[06:30] Show payment due date tracking
[07:00] Show payment recording
[07:30] Show margin release
[08:00] Show LC closure
[08:30] Show landing cost calculation
[09:00] Show cost breakdown chart
[09:30] Show cost allocation
[10:00] Show lessons learned slide
[10:30] Show best practices checklist
[11:00] Show alternative scenario 1
[11:30] Show alternative scenario 2
[12:00] Show summary timeline
[12:30] Show key metrics dashboard
[13:00] Show next steps slide
[13:30] Show resource list
[14:00] Show contact information

### VISUAL CUES

- [01:10] Highlight case study parameters
- [02:15] Highlight LC value calculation
- [02:45] Highlight approval status progression
- [03:45] Highlight shipment date
- [04:15] Highlight document compliance
- [04:45] Highlight acceptance date
- [05:15] Highlight goods receipt
- [06:15] Highlight payment amount
- [07:15] Highlight closure status
- [08:45] Highlight landed cost total
- [09:15] Highlight cost breakdown percentages
- [10:15] Highlight lessons learned
- [12:15] Highlight timeline milestones

### KEY POINTS TO EMPHASIZE

1. Complete case study shows real-world LC process
2. Planning and buffers prevent problems
3. Vendor quality and bank relationships matter
4. Track all costs for accurate landed cost
5. Learn from each transaction to improve

### COMMON MISTAKES TO WARN

- Don't rush LC creation without proper planning
- Remember to build in buffers for dates and values
- Monitor exchange rates and consider hedging
- Track all costs, not just product cost
- Learn from each transaction

### CALL TO ACTION

"Complete all practice exercises. Take certification quiz. Apply learnings in daily work."

### RESOURCES

- Complete LC series: Videos 19-30
- Case study materials: Available in training portal
- Practice scenarios: Available in demo system
- Certification: Available in learning management system

---


# 5. LANDING COST VIDEOS (6 Scripts)

---

## Video 31: Understanding Landing Cost (10 min)
**Target Audience:** Finance, Procurement, Management
**Content:** Introduction to landed cost concepts, cost components (product, freight, insurance, duty, bank charges, C&F, local charges), Bangladesh customs duty structure, why landed cost matters for pricing decisions.

## Video 32: Calculating Customs Duties (12 min)
**Target Audience:** Finance, Procurement
**Content:** HS code classification, CD (Customs Duty), RD (Regulatory Duty), SD (Supplementary Duty), VAT, AIT calculation, Bangladesh customs tariff structure, using the system's duty calculator.

## Video 33: Entering Freight and Insurance (8 min)
**Target Audience:** Finance
**Content:** Recording ocean freight costs, air freight, insurance premium calculation, freight forwarder invoices, allocating freight costs by weight/volume/value.

## Video 34: C&F and Local Charges (8 min)
**Target Audience:** Finance, Import team
**Content:** C&F agent charges, port handling charges, documentation fees, transport costs from port to warehouse, recording and allocating local charges.

## Video 35: Cost Allocation Methods (10 min)
**Target Audience:** Finance
**Content:** Different allocation methods (by value, quantity, weight, volume), choosing appropriate method, handling multiple products in one shipment, allocation examples.

## Video 36: Verifying Accounting Entries (8 min)
**Target Audience:** Finance
**Content:** Reviewing landed cost journal entries, reconciling with LC payments, inventory valuation impact, cost of goods sold calculation.

---

# 6. INVENTORY VIDEOS (10 Scripts)

---

## Video 37: Inventory Overview (8 min)
**Target Audience:** Warehouse team, Sales
**Content:** Inventory module navigation, warehouse structure, product categories, real-time stock visibility, integration with Sales and Purchase.

## Video 38: Receiving Goods (GRN) (12 min)
**Target Audience:** Warehouse team
**Content:** Goods Receipt process (detailed), receiving against PO, quality check integration, batch/lot entry, expiry date recording, GRN creation and approval.

## Video 39: Batch and Lot Management (10 min)
**Target Audience:** Warehouse team, QC
**Content:** Creating batch numbers, tracking lots through system, batch traceability, recall procedures, batch reporting.

## Video 40: Expiry Date Management (10 min)
**Target Audience:** Warehouse team
**Content:** Entering expiry dates, shelf life calculations, FEFO (First Expired First Out), expiry alerts, near-expiry reporting, disposal procedures.

## Video 41: Inter-Warehouse Transfers (8 min)
**Target Audience:** Warehouse team
**Content:** Creating transfer orders, approving transfers, picking and shipping, receiving at destination, tracking in-transit inventory.

## Video 42: Stock Adjustments (8 min)
**Target Audience:** Warehouse team, Audit
**Content:** Reasons for adjustments, creating adjustment entries, approval workflow, impact on accounting, adjustment reporting.

## Video 43: Cycle Counting (10 min)
**Target Audience:** Warehouse team
**Content:** Cycle count planning, conducting counts, entering count results, variance analysis, reconciliation, count scheduling.

## Video 44: Reorder Points and Alerts (8 min)
**Target Audience:** Procurement, Warehouse
**Content:** Setting reorder points, safety stock configuration, automatic alerts, reorder reports, generating purchase suggestions.

## Video 45: Barcode Operations (10 min)
**Target Audience:** Warehouse team
**Content:** Barcode scanning for receiving, picking, transfers, stock counts, barcode label printing, scanner configuration.

## Video 46: Inventory Reports (8 min)
**Target Audience:** Management, Warehouse
**Content:** Stock valuation reports, movement analysis, aging reports, slow-moving inventory, stock turnover analysis.

---

# 7. MANUFACTURING VIDEOS (8 Scripts)

---

## Video 47: Manufacturing Overview (8 min)
**Target Audience:** Production team
**Content:** MRP module introduction, manufacturing workflow, integration with Inventory and Sales, production planning basics.

## Video 48: Creating Bill of Materials (10 min)
**Target Audience:** Production, Engineering
**Content:** BOM structure, creating BOMs for finished goods, raw material specifications, BOM versions, cost rollup.

## Video 49: Creating Manufacturing Orders (10 min)
**Target Audience:** Production planning
**Content:** Creating MOs from BOMs, scheduling production, capacity planning, material availability check, confirming orders.

## Video 50: Processing Work Orders (10 min)
**Target Audience:** Production floor
**Content:** Starting work orders, recording operations, time tracking, material consumption, work center management.

## Video 51: Material Consumption (8 min)
**Target Audience:** Production, Warehouse
**Content:** Raw material issuance, consumption recording, variance tracking, scrap recording, returning excess materials.

## Video 52: Receiving Finished Goods (8 min)
**Target Audience:** Production, Warehouse
**Content:** Production completion, quality check, receiving finished goods to inventory, production cost calculation.

## Video 53: Quality Control (8 min)
**Target Audience:** QC team, Production
**Content:** QC checkpoints, inspection planning, recording inspection results, pass/fail decisions, non-conformance handling.

## Video 54: Manufacturing Reports (6 min)
**Target Audience:** Management, Production
**Content:** Production analysis, efficiency reports, cost analysis, material usage variance, OEE (Overall Equipment Effectiveness).

---

# 8. ACCOUNTING VIDEOS (10 Scripts)

---

## Video 55: Accounting Overview (8 min)
**Target Audience:** Finance team
**Content:** Accounting module introduction, Bangladesh chart of accounts, financial year setup, user permissions.

## Video 56: Chart of Accounts Navigation (8 min)
**Target Audience:** Finance team
**Content:** COA structure, account types, parent-child relationships, account codes, searching and filtering accounts.

## Video 57: Creating Journal Entries (10 min)
**Target Audience:** Finance team
**Content:** Manual journal entries, recurring entries, reversal entries, attaching supporting documents, approval workflow.

## Video 58: Customer Invoicing (10 min)
**Target Audience:** Finance, Sales
**Content:** Creating customer invoices, invoice validation, sending invoices, payment terms, credit notes, debit notes.

## Video 59: Vendor Bills Processing (10 min)
**Target Audience:** Finance, Procurement
**Content:** Recording vendor bills, 3-way matching, bill approval, payment scheduling, withholding taxes (AIT).

## Video 60: Recording Payments (8 min)
**Target Audience:** Finance
**Content:** Customer payment recording, vendor payments, payment methods, check management, bank reconciliation preparation.

## Video 61: Bank Reconciliation (12 min)
**Target Audience:** Finance
**Content:** Importing bank statements, matching transactions, creating missing entries, reconciling differences, reconciliation reports.

## Video 62: Bangladesh VAT Basics (10 min)
**Target Audience:** Finance, Sales
**Content:** VAT configuration, VAT rates (5%, 7.5%, 15%), Mushak forms overview, VAT on sales and purchases, VAT returns.

## Video 63: Generating Financial Reports (8 min)
**Target Audience:** Management, Finance
**Content:** Trial Balance, Balance Sheet, Profit and Loss, Cash Flow Statement, Aged Receivables/Payables, report filtering and export.

## Video 64: Month-End Closing (10 min)
**Target Audience:** Finance
**Content:** Month-end checklist, reconciliations, adjusting entries, depreciation, inventory valuation, closing procedures, period locking.

---

# 9. HR VIDEOS (6 Scripts)

---

## Video 65: HR Module Overview (6 min)
**Target Audience:** HR team, Management
**Content:** HR module features, employee database, self-service portal, integration with Payroll and Attendance.

## Video 66: Managing Employees (8 min)
**Target Audience:** HR team
**Content:** Creating employee records, personal information, contract details, department assignment, document management.

## Video 67: Recording Attendance (8 min)
**Target Audience:** HR, Employees
**Content:** Attendance devices integration, manual attendance entry, attendance reports, late coming and early departure tracking.

## Video 68: Leave Application (8 min)
**Target Audience:** All employees
**Content:** Leave types (casual, sick, annual), applying for leave, checking leave balance, attaching medical certificates.

## Video 69: Leave Approval (6 min)
**Target Audience:** Managers, HR
**Content:** Reviewing leave requests, approving or rejecting, team calendar view, coverage planning.

## Video 70: Payroll Processing (10 min)
**Target Audience:** HR, Finance
**Content:** Salary structure, allowances and deductions, attendance integration, payroll generation, payslip distribution, statutory deductions.

---

# 10. MOBILE APP VIDEOS (5 Scripts)

---

## Video 71: Mobile App Installation and Setup (6 min)
**Target Audience:** Field sales team
**Content:** Downloading the app, login credentials, syncing with server, offline mode setup, notification configuration.

## Video 72: Daily Route Planning (8 min)
**Target Audience:** Field sales team
**Content:** Viewing assigned customers, route optimization, checking customer history, setting visit schedule.

## Video 73: Taking Customer Orders (10 min)
**Target Audience:** Field sales team
**Content:** Creating orders on mobile, product catalog browsing, checking stock availability, applying prices, order submission.

## Video 74: Working Offline (8 min)
**Target Audience:** Field sales team
**Content:** Offline capabilities, creating orders without internet, data storage, limitations when offline.

## Video 75: Syncing and Troubleshooting (6 min)
**Target Audience:** Field sales team
**Content:** Manual sync trigger, checking sync status, resolving sync conflicts, common issues and solutions.

---

# 11. GENERAL VIDEOS (5 Scripts)

---

## Video 76: System Login and Navigation (8 min)
**Target Audience:** All users
**Content:** Login process, password reset, dashboard overview, main menu navigation, favorites and shortcuts, user profile settings.

## Video 77: Search and Filters (8 min)
**Target Audience:** All users
**Content:** Global search, list view filters, advanced search, saving filters, grouping data, export options.

## Video 78: Exporting and Printing (6 min)
**Target Audience:** All users
**Content:** Exporting to Excel/PDF, printing forms and reports, print templates, bulk printing.

## Video 79: Dashboards and KPIs (8 min)
**Target Audience:** Managers, All users
**Content:** Personal dashboard customization, adding widgets, configuring KPIs, setting targets, dashboard sharing.

## Video 80: Getting Help and Support (6 min)
**Target Audience:** All users
**Content:** In-system help, user manual access, raising support tickets, training resources, contact information.

---

# APPENDIX

---

## A. Video Production Templates

### Standard Script Template
```
# Video XX: [Title]
**Duration:** X minutes
**Target Audience:** [Role]
**Prerequisites:** [Videos to watch first]
**Learning Objectives:**
1. Objective 1
2. Objective 2

## NARRATION SCRIPT

[00:00-00:30] Introduction
[00:30-02:00] Section 1: [Title]
[02:00-04:00] Section 2: [Title]
...

## SCREEN ACTIONS
[00:30] Navigate to...
[01:15] Click...

## VISUAL CUES
- [00:35] Highlight...

## KEY POINTS TO EMPHASIZE
1. Point 1
2. Point 2

## COMMON MISTAKES TO WARN
- Mistake 1
- Mistake 2

## CALL TO ACTION
[Action to take after watching]

## RESOURCES
- Related videos:...
- User manual:...
- Practice exercise:...
```

## B. Video Checklist

### Pre-Production
- [ ] Script written and reviewed
- [ ] Demo data prepared
- [ ] Test environment ready
- [ ] Recording equipment tested

### Production
- [ ] Screen resolution 1920x1080
- [ ] Audio levels checked
- [ ] Script visible during recording
- [ ] No desktop distractions

### Post-Production
- [ ] Raw video reviewed
- [ ] Unnecessary sections trimmed
- [ ] Audio normalized
- [ ] Annotations added
- [ ] Intro/outro added
- [ ] Subtitles created
- [ ] Final review completed

## C. Quick Reference - Video by Module

| Module | Videos | Total Duration |
|--------|--------|----------------|
| Sales | 1-10 | 94 minutes |
| Purchase | 11-18 | 72 minutes |
| LC Management | 19-30 | 123 minutes |
| Landing Cost | 31-36 | 56 minutes |
| Inventory | 37-46 | 90 minutes |
| Manufacturing | 47-54 | 68 minutes |
| Accounting | 55-64 | 94 minutes |
| HR | 65-70 | 46 minutes |
| Mobile App | 71-75 | 38 minutes |
| General | 76-80 | 36 minutes |
| **TOTAL** | **80 videos** | **717 minutes (~12 hours)** |

## D. Learning Paths

### Path 1: Sales Team (Videos 1-10, 76-80)
Focus on customer management, quotations, orders, deliveries, and basic navigation.

### Path 2: Procurement Team (Videos 11-30, 76-80)
Complete Purchase and LC Management series for import operations.

### Path 3: Warehouse Team (Videos 14-15, 37-46, 76-80)
Focus on receipts, inventory management, batch/expiry tracking.

### Path 4: Finance Team (Videos 16-17, 31-36, 55-64, 25-26, 76-80)
Complete Accounting, Landing Cost, and LC settlement modules.

### Path 5: Management (Videos 1, 11, 19, 37, 47, 55, 65, 76-79)
Overview videos from all modules plus dashboard and reporting.

### Path 6: New Employee Onboarding (All Videos)
Complete all 80 videos over 2-3 weeks with hands-on practice.

## E. Video Release Schedule

| Phase | Videos | Target Date | Status |
|-------|--------|-------------|--------|
| Phase 1 | 1-10 (Sales) | Week 1-2 | Planned |
| Phase 2 | 11-18 (Purchase) | Week 3-4 | Planned |
| Phase 3 | 19-30 (LC) | Week 5-7 | Planned |
| Phase 4 | 31-46 (Landing Cost + Inventory) | Week 8-10 | Planned |
| Phase 5 | 47-64 (Mfg + Accounting) | Week 11-14 | Planned |
| Phase 6 | 65-80 (HR + Mobile + General) | Week 15-16 | Planned |

## F. Assessment and Certification

### Module Quizzes
Each module has a quiz (10-20 questions) to verify understanding.

### Practical Assessments
Hands-on tasks in demo environment to demonstrate competency.

### Certification Levels
- **Bronze:** Complete all videos and pass quizzes
- **Silver:** Pass practical assessments
- **Gold:** Train another user successfully

---

**Document End**

*TRAIN-002: Video Training Scripts*
*Smart Distribution UniERP Ver 19.00 Implementation*
*Unisoft Solutions*
*February 2026*

---
