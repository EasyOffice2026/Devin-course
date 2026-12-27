# Student Click-by-Click Setup Guides (EN)

Follow these exact numbered steps before and during Weeks 1–3. No coding required!

---

## Guide 1: Create Your GitHub Account & First Repository
1. Go to [https://github.com](https://github.com) and click **Sign up** (or **Sign in** if you already have an account).
2. Complete email verification and choose the **Free** plan.
3. Click the **+** icon in the top-right corner and select **New repository**.
4. Enter a clean repository name with no spaces (example: `my-mini-crm`).
5. Choose **Private** (recommended for your business systems).
6. Leave *Add a README*, *.gitignore*, and *License* unchecked so AI Software Engineer starts with a clean slate.
7. Click **Create repository**.

---

## Guide 2: Connect AI Software Engineer to Your GitHub Repository
1. Log in to AI Software Engineer at your AI Software Engineer workspace (revealed live in Session 2).
2. Open **Settings → Integrations → GitHub**.
3. Click **Configure GitHub App** (or **Add Repositories**).
4. Under **Repository access**, select **Only select repositories** and pick your newly created repo (`my-mini-crm`).
5. Click **Save**. AI Software Engineer can now push branches and open Pull Requests in your repo!

---

## Guide 3: Create Your Free Cloud Database (Supabase PostgreSQL)
1. Go to [https://supabase.com](https://supabase.com) and click **Start your project** (sign in with GitHub).
2. Click **New project**, pick your organization, and enter a project name (example: `mini-crm-db`).
3. Create a strong **Database Password** (avoid special characters like `@`, `#`, `?` so the URL doesn't break) and save it in a password manager.
4. Pick the **Region** closest to your users (e.g., Frankfurt or Bahrain/Mumbai/London) and click **Create new project**.
5. Wait ~60 seconds for the database to finish provisioning.
6. Click the **Connect** button at the top of the Supabase dashboard.
7. Under **Connection String → URI**, choose **Session pooler** (port `5432`).
8. Copy the URI and replace `[YOUR-PASSWORD]` with the database password you created in step 3.
9. Save this URI inside AI Software Engineer: open **AI Software Engineer → Settings → Secrets → Add Secret**, name it `DATABASE_URL`, and paste the URI. Never paste it in public chat or code!

---

## Guide 4: Set Up Hosting (Fly.io) for Live URLs
1. Go to [https://fly.io](https://fly.io) and sign up with GitHub.
2. Add a billing card (Fly.io offers a low-cost pay-as-you-go tier; small demo apps cost only a few dollars/month).
3. In the Fly.io dashboard, click **Tokens** in the left sidebar → **Create Access Token** → choose **Organization / Deploy token**.
4. Copy the token immediately (it is shown only once).
5. In AI Software Engineer, open **Settings → Secrets → Add Secret**, name it `FLY_API_TOKEN`, and paste the token.
6. Now simply tell AI Software Engineer: *"Deploy this app to Fly.io and send me the live URL plus test login."*
