# Case Study 3 (Capstone): Business Invoice & Expense Tracker
# دراسة الحالة 3 (مشروع التخرج): نظام الفواتير والمصروفات

**Week 6 Capstone · Difficulty: Production-Ready · Estimated Build Time with AI Software Engineer: 120 mins**

## 1. Business Problem (EN / AR)
- **EN**: Freelancers, clinics, and agencies need clean professional invoices, overdue payment tracking, expense categorization, and an instant monthly Profit & Loss summary without paying for bloated ERP software.
- **AR**: يحتاج المستقلون والوكالات والشركات الصغيرة لإصدار فواتير احترافية، متابعة المدفوعات المتأخرة، تصنيف المصروفات، ومعرفة صافي الربح الشهري فوراً بدون تعقيد.

## 2. Database Tables (`starter-template/schema.sql`)
- `users` — id, name, email, password_hash, role (`owner` | `accountant`)
- `customers` — id, name, email, phone, tax_number, address
- `invoices` — id, invoice_number, customer_id, issue_date, due_date, subtotal, tax_rate, tax_amount, total, status (`draft` | `sent` | `paid` | `overdue`)
- `invoice_items` — id, invoice_id, description, qty, unit_price, line_total
- `expenses` — id, expense_date, category, vendor, amount, payment_method, notes

## 3. Copy-Paste AI Software Engineer Build Prompt
```text
Build a standalone bilingual (English + Arabic with RTL) Invoice & Expense Tracker using FastAPI + PostgreSQL (SQLite fallback) + React + Tailwind CSS.

Features:
1. Dashboard with Monthly Revenue, Total Expenses, Net Profit, and Overdue Invoices count + visual chart.
2. Customers directory with billing details and tax ID.
3. Invoice builder with dynamic line items, configurable tax/VAT %, automatic totals, status workflow (Draft → Sent → Paid / Overdue), and clean printable PDF invoice layout.
4. Expense logger with category filter (Rent, Marketing, Software, Salaries, Utilities) and date-range totals.
5. Monthly Profit & Loss summary table with CSV export.

Confirm scope and schema first, seed realistic demo data, test calculations with automated tests, and deploy live to Fly.io.
```
