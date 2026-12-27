# Case Study 1: Lead & Client Tracker (Mini CRM)
# دراسة الحالة 1: نظام إدارة العملاء والصفقات (Mini CRM)

**Week 4 Project · Difficulty: Beginner · Estimated Build Time with AI Software Engineer: 60–90 mins**

## 1. Business Problem (EN / AR)
- **EN**: Small businesses track leads in WhatsApp chats and messy spreadsheets, causing missed follow-ups and lost deals. This Mini CRM gives a team one shared dashboard to capture leads, move deals through stages, log follow-up notes, and track conversion value.
- **AR**: تعتمد كثير من الشركات الصغيرة على رسائل واتساب وجداول متفرقة لمتابعة العملاء، مما يؤدي لضياع الفرص. يوفر هذا النظام لوحة مشتركة لتسجيل العملاء المحتملين، متابعة مراحل الصفقات، تدوين الملاحظات، وقياس قيمة المبيعات.

## 2. Database Tables (`starter-template/schema.sql`)
- `users` — id, name, email, password_hash, role (`admin` | `sales`), created_at
- `clients` — id, company_name, contact_name, phone, email, source, status, created_at
- `deals` — id, client_id, title, amount, currency, stage (`new` | `contacted` | `proposal` | `won` | `lost`), expected_close_date, owner_id, created_at
- `followups` — id, deal_id, note, next_followup_date, completed, created_by, created_at

## 3. Copy-Paste AI Software Engineer Build Prompt
```text
Build a standalone bilingual (English + Arabic with RTL) Lead & Client Tracker (Mini CRM) using FastAPI + PostgreSQL (SQLite fallback) + React + Tailwind CSS.

Include:
1. Login page with seeded Admin (admin@crm.demo / Demo@2026) and Sales user.
2. Dashboard showing Total Leads, Open Pipeline Value, Won Deals Value, and Upcoming Follow-ups.
3. Clients directory with search, filter by source, and Add/Edit/Delete modal.
4. Deals pipeline board & table with stage transitions (New → Contacted → Proposal → Won / Lost).
5. Follow-up notes timeline per deal with due dates and mark-complete toggle.
6. CSV export for leads and deals.

Confirm your scope and database schema before writing code, then build, test, and deploy to Fly.io.
```
