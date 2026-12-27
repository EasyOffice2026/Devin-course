# Instructor Teaching Guide — Live Online Delivery (EN)

## Golden Rules for Teaching Non-Coders
1. **Zero jargon without an analogy**:
   - *GitHub* = "Google Drive with a time machine for your app"
   - *Database (Supabase)* = "Supercharged Excel that never corrupts and supports thousands of users"
   - *Frontend* = "The restaurant dining room customers see"
   - *Backend* = "The kitchen where orders are processed"
   - *Deployment (Fly.io / Vercel)* = "Opening the doors and giving the world your street address (URL)"
2. **Always demo live first, then let students do it for 15 minutes** while you troubleshoot screen-shares.
3. **Teach the Scope-First Habit**: Every single time you open a AI Software Engineer session live, end your prompt with *"Confirm your understanding and proposed scope before writing code."* Students will mirror this habit and avoid 80% of wasted prompts.
4. **Never fix code manually on screen**: If a bug appears during class, model how a non-coder reports it to AI Software Engineer in plain English. That *is* the lesson!

---

## Standard 90-Minute Live Session Blueprint
| Minutes | Segment | Instructor Action |
|---|---|---|
| 00–10 | Recap & Wins | Ask 2 students to share last week's progress or live link |
| 10–30 | Concept (Slides) | Present 5–6 visual slides with real-world analogies |
| 30–60 | Live Build with AI Software Engineer | Screen-share: write prompt, review your AI Software Engineer's plan, test result |
| 60–80 | Hands-On Lab | Students execute the step on their own repos; Q&A in chat/mic |
| 80–90 | Homework & Preview | Walk through the checklist for before next session |

---

## Session-by-Session Teaching Notes

### Week 1 (Sessions 1–2): Foundations & GitHub
- **Goal**: Remove fear of GitHub and code terminals.
- **Live Demo**: Create a repo `my-first-system` in GitHub, connect AI Software Engineer GitHub App, start a AI Software Engineer session, and watch AI Software Engineer open PR #1.
- **Common Student Pitfall**: Forgetting to grant the AI Software Engineer GitHub App access to the newly created repository. Keep the Setup Guide open on screen.

### Week 2 (Sessions 3–4): Supabase & Project Structure
- **Goal**: Every student gets a live PostgreSQL database URL stored safely as a AI Software Engineer secret.
- **Live Demo**: Create a Supabase project, navigate to *Connect → Session Pooler*, copy URI, save in AI Workspace Secrets. Draw a 3-box table diagram (Users, Clients, Deals) on a digital whiteboard.
- **Common Student Pitfall**: Using the Direct Connection URI (IPv6) instead of the **Session Pooler** URI (port 5432). Always emphasize Session Pooler!

### Week 3 (Sessions 5–6): Prompting, PR Review & Bug Reporting
- **Goal**: Students learn to steer AI Software Engineer like a confident Product Manager.
- **Live Demo**: Show a "bad vague prompt" (*"Make me a CRM"*) vs. a "structured 5-part prompt" from the Prompt Playbook. Show how to inspect a PR summary and report a visual bug using a screenshot.

### Week 4 (Sessions 7–8): Case Study 1 — Mini CRM
- **Goal**: Every student ships a live URL with login + persistent database.
- **Live Demo**: Paste the Mini CRM spec, confirm scope, test adding a lead, refresh the page to prove it saved in Supabase, switch to Arabic (RTL), and deploy.

### Week 5 (Sessions 9–10): Case Study 2 — Inventory & Orders
- **Goal**: Teach multi-table relationships and business rules (stock cannot go below zero).
- **Live Demo**: Create a product with stock = 5, place an order for 3, show stock automatically becomes 2, try ordering 4 and verify the error message protects inventory.

### Week 6 (Sessions 11–12): Capstone & Demo Day
- **Goal**: Independence + confidence.
- **Session 11**: Coaching lab — students prompt AI Software Engineer for their Invoice/Expense Tracker or custom business system.
- **Session 12**: 5-minute live demos per student. Celebrate every deployed URL and hand out completion certificates!
