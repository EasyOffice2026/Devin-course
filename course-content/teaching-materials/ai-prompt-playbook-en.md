# The Non-Coder's AI Prompt Playbook (EN)

Copy, paste, and customize these battle-tested prompts to steer AI Software Engineer like a seasoned Product Owner.

---

## 1. The Kickoff & Scope-Confirmation Prompt (Always Use First!)
```text
I want to build a standalone web system in the repository [owner/repo-name].

Goal: [1-2 sentences describing what business problem this solves]
Users & Roles:
- Admin: [what Admin can do]
- Staff: [what Staff can do]

Core Screens:
1. Login page
2. Dashboard with key KPIs
3. [Main module, e.g., Clients & Deals]
4. [Second module, e.g., Reports / Settings]

Language: English and Arabic with RTL toggle.
Database: PostgreSQL using DATABASE_URL (fallback to SQLite locally).

Please propose the exact scope, database tables, and project structure and confirm your understanding before writing any code.
```

---

## 2. The Database & Seed Data Prompt
```text
Design the database schema for [system name] with these entities:
- [Entity 1]: [fields]
- [Entity 2]: [fields, linked to Entity 1]

Include realistic demo seed data (at least 10 records) and two default login accounts (Admin and Staff) so I can test immediately after deployment.
```

---

## 3. The Feature Addition Prompt (Small Milestone)
```text
Add a new feature to [page/module]:
- Users should be able to [action, e.g., export the filtered table to CSV].
- Validation rule: [e.g., prevent saving if quantity is less than 1].
- Make sure both English and Arabic labels are updated.

Open a PR and verify it works before replying.
```

---

## 4. The Crisp Bug-Report Prompt
```text
I found a bug on [URL / page name]:
- What I did: [Clicked "Add Order", selected Product A, entered quantity 2, clicked Save]
- What happened: [The page showed a blank screen / error 500]
- What I expected: [The order saves, stock drops by 2, and a success message appears]

Please reproduce, fix it, add a test so it doesn't regress, and redeploy.
```

---

## 5. The UI & Bilingual Polish Prompt
```text
Please review the entire app in both English (LTR) and Arabic (RTL):
- Fix any overflowing text, misaligned icons, or untranslated buttons.
- Make sure tables scroll cleanly on mobile screens.
- Use clear status badges and consistent spacing across all cards.
```

---

## 6. The Production Deployment Prompt
```text
Deploy this standalone app to Fly.io using my FLY_API_TOKEN and a persistent database.
Once deployed:
1. Verify the live URL loads cleanly and login works.
2. Send me the live URL plus Admin and Demo user credentials so I can test in my browser.
```
