# Case Study 2: Inventory & Order Management System
# دراسة الحالة 2: نظام إدارة المخزون والطلبات

**Week 5 Project · Difficulty: Intermediate · Estimated Build Time with AI Software Engineer: 90–120 mins**

## 1. Business Problem (EN / AR)
- **EN**: Retailers and wholesalers struggle with overselling out-of-stock products and losing track of purchase/customer orders. This system links Products, Stock Movements, and Customer Orders with automatic stock validation and low-stock alerts.
- **AR**: تعاني المتاجر وشركات التوريد من بيع منتجات غير متوفرة فعلياً وصعوبة تتبع الطلبات. يربط هذا النظام بين المنتجات وحركات المخزون وطلبات العملاء مع خصم تلقائي وتنبيهات عند انخفاض الرصيد.

## 2. Database Tables (`starter-template/schema.sql`)
- `users` — id, name, email, password_hash, role (`manager` | `staff`)
- `categories` — id, name_en, name_ar
- `products` — id, sku, name_en, name_ar, category_id, unit_price, stock_qty, reorder_level
- `orders` — id, order_number, customer_name, customer_phone, status (`pending` | `confirmed` | `shipped` | `cancelled`), total_amount, created_by, created_at
- `order_items` — id, order_id, product_id, qty, unit_price, line_total

## 3. Copy-Paste AI Software Engineer Build Prompt
```text
Build a standalone bilingual (English + Arabic with RTL) Inventory & Order Management System using FastAPI + PostgreSQL (SQLite fallback) + React + Tailwind CSS.

Business Rules:
1. Role-based access: Manager (full access + stock adjustments + delete) vs Staff (create orders + view inventory).
2. Products have SKU, bilingual names, price, stock_qty, and reorder_level. Highlight low-stock items on the dashboard.
3. Creating a confirmed order automatically deducts stock_qty. Prevent ordering more than available stock with a clear error message.
4. Cancelling an order automatically restores stock_qty back to inventory.
5. Export inventory and orders to CSV and include a printable order receipt view.

Confirm scope and schema first, seed 12 realistic products + 5 orders, test edge cases, and deploy to Fly.io.
```
