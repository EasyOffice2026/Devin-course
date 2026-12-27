# Build Real Systems with AI Software Engineer — Bilingual Course Platform (EN / AR)
# بناء الأنظمة الحقيقية باستخدام مهندس البرمجيات الذكي — منصة الدورة التدريبية (إنجليزي / عربي)

A complete, standalone 6-week live online course package designed for **non-coders** to learn how to build, structure, and deploy real business web applications using **AI Software Engineer**, **GitHub**, **Supabase (PostgreSQL)**, and **Fly.io / Vercel**.

## What Is Included

1. **Course Website & Learning Portal** (`backend/` + `frontend/`)
   - Bilingual **English & Arabic (RTL)** public landing page with 6-week syllabus, case-study showcase, live cohort schedule, FAQ, and student registration form.
   - **Student Portal**: Interactive 12-session curriculum, live presentation slide viewer (printable & fullscreen-ready), click-by-click setup guides, one-click copy AI Prompt Playbook, case-study specs & downloadable starter kits, and progress tracker.
   - **Admin Portal**: Manage student registrations (filter, status updates, notes, CSV export) and edit live cohort schedule, Zoom/Meet link, and pricing.
2. **Complete Curriculum & Teaching Materials** (`course-content/`)
   - `curriculum/syllabus-en.md` & `syllabus-ar.md` — 6-week / 12-session syllabus
   - `teaching-materials/instructor-guide-en.md` & `ar.md` — Live session scripts, pacing, and teaching tips
   - `teaching-materials/setup-guides-en.md` & `ar.md` — Click-by-click GitHub, Supabase, AI Software Engineer & Fly.io guides
   - `teaching-materials/ai-prompt-playbook-en.md` & `ar.md` — Copy-paste prompts for non-coders
   - `teaching-materials/homework-and-checklists-en.md` & `ar.md` — Weekly homework & pre-session checklists
3. **Three Real-World Case-Study Projects** (`course-content/case-studies/`)
   - `01-mini-crm/` — Lead & Client Tracker (Mini CRM)
   - `02-inventory-orders/` — Inventory & Order Management System
   - `03-invoice-expense-tracker/` — Business Invoice & Expense Tracker

## Local Development

### Backend (FastAPI)
```bash
cd backend
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### Frontend (React + Vite + Tailwind)
```bash
cd frontend
npm install
npm run dev
```

## Production Deployment (Fly.io)
```bash
fly launch --no-deploy
fly volumes create course_data --size 1 --region ams
fly secrets set JWT_SECRET="$(openssl rand -hex 32)"
fly deploy
```
