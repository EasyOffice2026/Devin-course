"""Structured bilingual (EN / AR) curriculum, slides, setup guides, prompt playbook & case studies."""

CURRICULUM_WEEKS = [
    {
        "week": 1,
        "title_en": "Foundations & GitHub Setup",
        "title_ar": "الأساسيات وإعداد GitHub",
        "deliverable_en": "GitHub Repo + AI Software Engineer Connected",
        "deliverable_ar": "مستودع GitHub + ربط مهندس البرمجيات الذكي",
        "summary_en": "Understand the 4 building blocks of any web system in plain English, create your GitHub repository, and run your first guided AI Software Engineer session.",
        "summary_ar": "افهم المكونات الأربعة لأي نظام ويب بلغة بسيطة، أنشئ مستودع GitHub، ونفّذ أول جلسة ناجحة مع مهندس البرمجيات الذكي.",
        "sessions": [
            {
                "id": "s1",
                "number": 1,
                "duration_min": 90,
                "title_en": "The Non-Coder's Map of a Web System",
                "title_ar": "خريطة النظام البرمجي لغير المبرمجين",
                "objectives_en": [
                    "Understand Frontend, Backend, Database, and Hosting using real-world analogies",
                    "Learn your exact role as Product Owner vs your AI Software Engineer's role as Software Engineer",
                    "Create your GitHub account and understand Repos, Branches, and Pull Requests",
                ],
                "objectives_ar": [
                    "فهم الواجهة الأمامية والخادم وقاعدة البيانات والاستضافة بتشبيهات واقعية",
                    "تحديد دورك كمالك منتج مقابل دور مهندس البرمجيات الذكي كمهندس برمجيات",
                    "إنشاء حساب GitHub وفهم المستودعات والفروع وطلبات الدمج",
                ],
                "homework_en": "Create your GitHub account and explore one public repository to spot README, branches, and PRs.",
                "homework_ar": "أنشئ حساب GitHub وتصفّح مستودعاً عاماً للتعرف على ملف README والفروع وطلبات الدمج.",
                "slides": [
                    {
                        "title_en": "Welcome: You Don't Need to Code to Build Systems",
                        "title_ar": "أهلاً بك: لا تحتاج للبرمجة لتبني أنظمة حقيقية",
                        "bullets_en": [
                            "In 6 weeks you will launch 3 real, database-backed business systems",
                            "You bring the business logic & decisions — AI Software Engineer writes and tests the code",
                            "Every project lives in your own GitHub account and runs on a live URL",
                        ],
                        "bullets_ar": [
                            "خلال 6 أسابيع ستطلق 3 أنظمة أعمال حقيقية مربوطة بقواعد بيانات",
                            "أنت تضع الفكرة والقواعد التجارية — و مهندس البرمجيات الذكي يكتب الكود ويختبره",
                            "كل مشروع يُحفظ في حسابك الخاص على GitHub ويعمل على رابط حي",
                        ],
                    },
                    {
                        "title_en": "The 4 Building Blocks of Every Web App",
                        "title_ar": "المكونات الأربعة لأي تطبيق ويب",
                        "bullets_en": [
                            "Frontend = The restaurant dining room (screens, buttons, forms users see)",
                            "Backend = The kitchen (rules, calculations, login security)",
                            "Database = Supercharged Excel that never corrupts (PostgreSQL / Supabase)",
                            "Hosting = Your street address on the internet (Fly.io / Vercel live URL)",
                        ],
                        "bullets_ar": [
                            "الواجهة الأمامية (Frontend) = صالة المطعم التي يراها المستخدم",
                            "الخادم الخلفي (Backend) = المطبخ حيث تُطبّق القواعد والحسابات والأمان",
                            "قاعدة البيانات (Database) = إكسل فائق القوة يحفظ البيانات بأمان (Supabase)",
                            "الاستضافة (Hosting) = عنوان المحل على الإنترنت الذي يفتحه المستخدمون",
                        ],
                    },
                    {
                        "title_en": "What is GitHub? (Google Drive with a Time Machine)",
                        "title_ar": "ما هو GitHub؟ (جوجل درايف مع آلة زمن)",
                        "bullets_en": [
                            "Repository (Repo): One folder containing one standalone product",
                            "Branch: A safe draft copy where AI Software Engineer builds new features",
                            "Pull Request (PR): your AI Software Engineer's proposal showing changes before you approve & merge",
                        ],
                        "bullets_ar": [
                            "المستودع (Repo): مجلد مستقل يحتوي على منتج أو نظام واحد",
                            "الفرع (Branch): نسخة مسودة آمنة يبني فيها مهندس البرمجيات الذكي الميزات الجديدة",
                            "طلب الدمج (Pull Request): عرض التغييرات للمراجعة قبل اعتمادها في النسخة الرئيسية",
                        ],
                    },
                ],
            },
            {
                "id": "s2",
                "number": 2,
                "duration_min": 90,
                "title_en": "Connecting AI Software Engineer to GitHub & Your First Repo",
                "title_ar": "ربط مهندس البرمجيات الذكي بـ GitHub وإنشاء أول مستودع",
                "objectives_en": [
                    "Create a clean private repository for your project",
                    "Install and authorize the AI Software Engineer GitHub App on selected repositories",
                    "Run your first AI Software Engineer session using the Scope-First rule and merge PR #1",
                ],
                "objectives_ar": [
                    "إنشاء مستودع خاص نظيف لمشروعك الأول",
                    "تثبيت تطبيق مهندس البرمجيات الذكي ومنحه صلاحية الوصول للمستودعات المحددة",
                    "تشغيل أول جلسة مع مهندس البرمجيات الذكي بقاعدة «تأكيد النطاق أولاً» ودمج أول PR",
                ],
                "homework_en": "Create repo `practice-starter`, connect AI Software Engineer, and merge PR #1 adding a bilingual README.",
                "homework_ar": "أنشئ مستودع `practice-starter`، اربطه بمهندس البرمجيات الذكي، وادمج أول PR يضيف ملف README ثنائي اللغة.",
                "slides": [
                    {
                        "title_en": "Rule #1: One Product = One Standalone Repo",
                        "title_ar": "القاعدة 1: كل منتج = مستودع مستقل",
                        "bullets_en": [
                            "Never mix two unrelated systems inside one repository",
                            "Keep repo names lowercase with hyphens (e.g., my-mini-crm)",
                            "Always start with an empty private repo so AI Software Engineer sets up the clean structure",
                        ],
                        "bullets_ar": [
                            "لا تخلط نظامين مختلفين في مستودع واحد أبداً",
                            "استخدم أسماء واضحة بحروف صغيرة وشرطات (مثل: my-mini-crm)",
                            "ابدأ دائماً بمستودع خاص فارغ ليجهّز مهندس البرمجيات الذكي الهيكلة النظيفة",
                        ],
                    },
                    {
                        "title_en": "The Scope-First Habit with AI Software Engineer",
                        "title_ar": "عادة «تأكيد النطاق أولاً» مع مهندس البرمجيات الذكي",
                        "bullets_en": [
                            "Always end your first prompt with: 'Confirm your understanding before building'",
                            "AI Software Engineer replies with a clear plan: screens, tables, and architecture",
                            "Catching misunderstandings before coding saves 80% of time and credits",
                        ],
                        "bullets_ar": [
                            "اختم أمرك الأول دائماً بـ: «أكد فهمك واقترح خطة التنفيذ قبل كتابة الكود»",
                            "يرد مهندس البرمجيات الذكي بخطة واضحة تشمل الشاشات والجداول والهيكلة",
                            "تصحيح الفهم قبل البرمجة يوفّر 80% من الوقت والجهد",
                        ],
                    },
                ],
            },
        ],
    },
    {
        "week": 2,
        "title_en": "Databases & Project Structure",
        "title_ar": "قواعد البيانات وهيكلة المشروع",
        "deliverable_en": "Live Supabase DB + System Blueprint",
        "deliverable_ar": "قاعدة بيانات Supabase حية + مخطط نظام",
        "summary_en": "Set up a real cloud PostgreSQL database in Supabase without writing SQL, protect secrets safely, and plan tables, roles, and folders.",
        "summary_ar": "أنشئ قاعدة بيانات سحابية حقيقية في Supabase بدون كتابة SQL، واحفظ الأسرار بأمان، وصمّم الجداول والصلاحيات.",
        "sessions": [
            {
                "id": "s3",
                "number": 3,
                "duration_min": 90,
                "title_en": "Setting Up Supabase (PostgreSQL) Without SQL",
                "title_ar": "إعداد Supabase (PostgreSQL) بدون كتابة SQL",
                "objectives_en": [
                    "Create a free Supabase PostgreSQL database in under 3 minutes",
                    "Locate the Session Pooler URI (port 5432) and understand why it matters",
                    "Store DATABASE_URL securely inside AI Workspace Secrets",
                ],
                "objectives_ar": [
                    "إنشاء قاعدة بيانات PostgreSQL مجانية على Supabase خلال 3 دقائق",
                    "استخراج رابط Session Pooler (المنفذ 5432) وفهم أهميته",
                    "حفظ DATABASE_URL بأمان داخل أسرار منصة الذكاء الاصطناعي",
                ],
                "homework_en": "Create your Supabase project and save `DATABASE_URL` inside AI Workspace Secrets.",
                "homework_ar": "أنشئ مشروع Supabase واحفظ `DATABASE_URL` داخل أسرار منصة الذكاء الاصطناعي.",
                "slides": [
                    {
                        "title_en": "Why a Real Database Beats Spreadsheets",
                        "title_ar": "لماذا تتفوق قاعدة البيانات على جداول Excel",
                        "bullets_en": [
                            "Multiple team members can edit at the same time with zero conflicts",
                            "Strict validation rules prevent broken numbers or missing fields",
                            "Role-based permissions control exactly who sees what",
                        ],
                        "bullets_ar": [
                            "يمكن لعدة موظفين العمل في نفس اللحظة بدون تضارب",
                            "قواعد تحقق صارمة تمنع الأرقام الخاطئة أو البيانات الناقصة",
                            "صلاحيات دقيقة تحدد من يرى ومن يعدّل كل معلومة",
                        ],
                    },
                    {
                        "title_en": "Secrets Hygiene: Never Paste Passwords in Code",
                        "title_ar": "أمان الأسرار: لا تضع كلمات المرور داخل الكود أبداً",
                        "bullets_en": [
                            "Database URLs and API keys belong in AI Workspace Secrets & hosting env vars",
                            "Always use Supabase's Session Pooler URI (port 5432) for cloud apps",
                            "Never commit a `.env` file to GitHub — only `.env.example`",
                        ],
                        "bullets_ar": [
                            "روابط قواعد البيانات ومفاتيح API تُحفظ في مهندس البرمجيات الذكي Secrets ومتغيرات الاستضافة",
                            "استخدم دائماً رابط Session Pooler (منفذ 5432) من Supabase",
                            "لا ترفع ملف `.env` إلى GitHub أبداً — فقط ملف `.env.example`",
                        ],
                    },
                ],
            },
            {
                "id": "s4",
                "number": 4,
                "duration_min": 90,
                "title_en": "Designing Tables, Roles & Clean Project Structure",
                "title_ar": "تصميم الجداول والصلاحيات وهيكلة المشروع",
                "objectives_en": [
                    "Translate business processes into simple linked database tables on paper",
                    "Define user roles (Admin, Staff, Viewer) and bilingual EN/AR requirements",
                    "Recognize a clean full-stack folder layout (`backend/`, `frontend/`, `Dockerfile`)",
                ],
                "objectives_ar": [
                    "تحويل خطوات العمل إلى جداول وعلاقات واضحة على الورق",
                    "تحديد صلاحيات المستخدمين (مدير، موظف، مشاهد) ومتطلبات اللغة العربية والإنجليزية",
                    "التعرف على الهيكلة القياسية للمجلدات (`backend/`، `frontend/`، `Dockerfile`)",
                ],
                "homework_en": "Sketch a 3-table diagram for your own business idea (Entities, Fields, Relationships).",
                "homework_ar": "ارسم مخططاً من 3 جداول لفكرة نظام يخص عملك (الجداول، الحقول، والعلاقات).",
                "slides": [
                    {
                        "title_en": "Paper First: The 5-Minute Table Sketch",
                        "title_ar": "الورق أولاً: مخطط الجداول في 5 دقائق",
                        "bullets_en": [
                            "List the 'Nouns' of your business (Clients, Products, Orders, Invoices)",
                            "Each noun becomes a database table; its details become columns",
                            "Draw arrows for links: One Client has Many Orders",
                        ],
                        "bullets_ar": [
                            "اكتب «الأسماء» الرئيسية في عملك (العملاء، المنتجات، الطلبات، الفواتير)",
                            "كل اسم يصبح جدولاً، وتفاصيله تصبح أعمدة داخل الجدول",
                            "ارسم أسهم العلاقات: العميل الواحد له عدة طلبات",
                        ],
                    },
                    {
                        "title_en": "Anatomy of a Clean Project Structure",
                        "title_ar": "تشريح الهيكلة النظيفة لأي مشروع",
                        "bullets_en": [
                            "`backend/` — API endpoints, database models, authentication, tests",
                            "`frontend/` — Bilingual React screens, RTL layout, forms & tables",
                            "`Dockerfile` & `fly.toml` — One-command cloud deployment recipe",
                        ],
                        "bullets_ar": [
                            "`backend/` — نقاط الـ API، جداول قاعدة البيانات، تسجيل الدخول، والاختبارات",
                            "`frontend/` — واجهات React ثنائية اللغة ودعم RTL والنماذج والجداول",
                            "`Dockerfile` و `fly.toml` — وصفة النشر السريع على السحابة بأمر واحد",
                        ],
                    },
                ],
            },
        ],
    },
    {
        "week": 3,
        "title_en": "Mastering AI Software Engineer Workflows",
        "title_ar": "احتراف العمل مع مهندس البرمجيات الذكي",
        "deliverable_en": "Prompt Playbook & PR Mastery",
        "deliverable_ar": "إتقان الأوامر ومراجعة التعديلات",
        "summary_en": "Master the 5-part Non-Coder Spec Formula, review Pull Requests with confidence, write crisp bug reports, and deploy to live URLs.",
        "summary_ar": "أتقن صيغة المواصفات الخماسية، راجع طلبات الدمج بثقة، واكتب تقارير أخطاء دقيقة وانشر على روابط حية.",
        "sessions": [
            {
                "id": "s5",
                "number": 5,
                "duration_min": 90,
                "title_en": "Writing Specs & Prompts That Get Great Results",
                "title_ar": "كتابة المواصفات والأوامر التي تعطي نتائج احترافية",
                "objectives_en": [
                    "Use the 5-part Spec Formula: Goal, Users/Roles, Screens, Data, Business Rules",
                    "Avoid vague prompts and split large systems into testable milestones",
                    "Request realistic seed data and default logins for instant testing",
                ],
                "objectives_ar": [
                    "تطبيق الصيغة الخماسية: الهدف، المستخدمون، الشاشات، البيانات، القواعد",
                    "تجنب الأوامر الغامضة وتقسيم النظام الكبير إلى مراحل واضحة",
                    "طلب بيانات تجريبية وحسابات دخول جاهزة للاختبار الفوري",
                ],
                "homework_en": "Write a 5-part spec for a simple Task Tracker and run it with AI Software Engineer.",
                "homework_ar": "اكتب مواصفات من 5 عناصر لنظام مهام بسيط ونفذه مع مهندس البرمجيات الذكي.",
                "slides": [
                    {
                        "title_en": "The 5-Part Non-Coder Spec Formula",
                        "title_ar": "صيغة المواصفات الخماسية لغير المبرمجين",
                        "bullets_en": [
                            "1. Goal: What business problem does this solve?",
                            "2. Users & Roles: Who logs in and what can each role do?",
                            "3. Screens: List the 4–6 pages you expect to click through",
                            "4. Data & Rules: What gets saved and what errors must be blocked?",
                        ],
                        "bullets_ar": [
                            "1. الهدف: ما المشكلة التجارية التي يحلها النظام؟",
                            "2. المستخدمون والصلاحيات: من يسجل الدخول وماذا يفعل كل دور؟",
                            "3. الشاشات: اذكر الـ 4–6 شاشات التي ستتنقل بينها",
                            "4. البيانات والقواعد: ماذا يُحفظ وما الأخطاء التي يجب منعها؟",
                        ],
                    },
                ],
            },
            {
                "id": "s6",
                "number": 6,
                "duration_min": 90,
                "title_en": "Reviewing PRs, Testing Live & Fixing Bugs",
                "title_ar": "مراجعة طلبات الدمج، الاختبار الحي، وإصلاح الأخطاء",
                "objectives_en": [
                    "Review a GitHub Pull Request summary without reading code line-by-line",
                    "Test a deployed URL like an end user (login, create, refresh, Arabic RTL)",
                    "Write a 3-line bug report that lets AI Software Engineer fix issues on the first try",
                ],
                "objectives_ar": [
                    "مراجعة ملخص Pull Request بدون الحاجة لقراءة كل سطر برمجي",
                    "اختبار الرابط الحي كمستخدم حقيقي (دخول، إضافة، تحديث، وعربي RTL)",
                    "كتابة تقرير خطأ من 3 أسطر يجعل مهندس البرمجيات الذكي يصلحه من المرة الأولى",
                ],
                "homework_en": "Request one UI improvement on your starter app, test the live URL, and merge the PR.",
                "homework_ar": "اطلب تعديلاً واحداً على واجهة تطبيقك، اختبره على الرابط الحي، وادمج الـ PR.",
                "slides": [
                    {
                        "title_en": "The 3-Line Bug Report Formula",
                        "title_ar": "صيغة تقرير الخطأ من 3 أسطر",
                        "bullets_en": [
                            "1. What I did: 'Clicked Add Order, picked Item A, qty 2, clicked Save'",
                            "2. What happened: 'Saw red Error 500 banner and order did not save'",
                            "3. What I expected: 'Order saves and stock drops by 2'",
                            "Bonus: Attach a screenshot — AI Software Engineer can see images!",
                        ],
                        "bullets_ar": [
                            "1. ماذا فعلت: «ضغطت إضافة طلب، اخترت الصنف أ، الكمية 2، وضغطت حفظ»",
                            "2. ماذا حدث: «ظهرت رسالة خطأ 500 ولم يُحفظ الطلب»",
                            "3. ما كنت أتوقعه: «حفظ الطلب وخصم 2 من المخزون»",
                            "إضافة قوية: أرفق لقطة شاشة — مهندس البرمجيات الذكي يستطيع رؤية الصور!",
                        ],
                    },
                ],
            },
        ],
    },
    {
        "week": 4,
        "title_en": "Case Study 1: Mini CRM",
        "title_ar": "دراسة حالة 1: نظام إدارة العملاء (Mini CRM)",
        "deliverable_en": "Deployed Lead & Client Tracker",
        "deliverable_ar": "نظام عملاء وصفقات منشور بالكامل",
        "summary_en": "Scope, build, test, translate (EN/AR RTL), and deploy a working Lead & Client Tracker backed by a live database.",
        "summary_ar": "حدّد النطاق، وابنِ، واختبر، وعرّب، وانشر نظاماً حقيقياً لإدارة العملاء والصفقات مربوطاً بقاعدة بيانات.",
        "sessions": [
            {
                "id": "s7",
                "number": 7,
                "duration_min": 90,
                "title_en": "Scoping & Building the Mini CRM",
                "title_ar": "تحديد النطاق وبناء نظام الـ CRM",
                "objectives_en": [
                    "Walk through the Mini CRM entities: Clients, Deals, Follow-ups",
                    "Prompt AI Software Engineer using the Case Study 1 spec and approve the implementation plan",
                    "Verify login, KPI cards, and deal pipeline stages",
                ],
                "objectives_ar": [
                    "استعراض جداول نظام الـ CRM: العملاء، الصفقات، والمتابعات",
                    "توجيه مهندس البرمجيات الذكي باستخدام مواصفات دراسة الحالة 1 واعتماد الخطة",
                    "التحقق من تسجيل الدخول وبطاقات المؤشرات ومراحل الصفقات",
                ],
                "homework_en": "Add 5 realistic clients and 5 deals in different pipeline stages.",
                "homework_ar": "أضف 5 عملاء و5 صفقات بمراحل مختلفة داخل نظامك.",
                "slides": [
                    {
                        "title_en": "Case Study 1 Architecture: Mini CRM",
                        "title_ar": "معمارية دراسة الحالة 1: نظام Mini CRM",
                        "bullets_en": [
                            "4 tables: Users, Clients, Deals, Follow-ups",
                            "Pipeline stages: New → Contacted → Proposal → Won / Lost",
                            "KPI Dashboard: Total Leads, Open Pipeline Value, Won Value",
                        ],
                        "bullets_ar": [
                            "4 جداول: المستخدمون، العملاء، الصفقات، والمتابعات",
                            "مراحل الصفقة: جديد ← تم التواصل ← عرض سعر ← فوز / خسارة",
                            "لوحة المؤشرات: إجمالي العملاء، قيمة الصفقات المفتوحة، والمغلقة بنجاح",
                        ],
                    },
                ],
            },
            {
                "id": "s8",
                "number": 8,
                "duration_min": 90,
                "title_en": "Bilingual RTL Polish & Live Deployment",
                "title_ar": "التعريب (RTL) والنشر على رابط حي",
                "objectives_en": [
                    "Test English (LTR) and Arabic (RTL) switching across every screen",
                    "Verify data persists after page refresh and add CSV export",
                    "Deploy live to Fly.io and share your working URL",
                ],
                "objectives_ar": [
                    "اختبار التبديل بين الإنجليزية (LTR) والعربية (RTL) في كل الشاشات",
                    "التحقق من حفظ البيانات بعد التحديث وإضافة تصدير CSV",
                    "النشر الحي على Fly.io ومشاركة رابط النظام",
                ],
                "homework_en": "Share your live Mini CRM URL and demo login in the cohort group.",
                "homework_ar": "شارك رابط نظام الـ CRM الحي وبيانات الدخول التجريبية مع المجموعة.",
                "slides": [
                    {
                        "title_en": "Launch Checklist for Every Live System",
                        "title_ar": "قائمة فحص الإطلاق لكل نظام حي",
                        "bullets_en": [
                            "1. Login works for both Admin and Staff accounts",
                            "2. Create → Refresh → Edit → Delete works and persists in DB",
                            "3. Arabic RTL layout has zero clipped buttons or overlapping text",
                            "4. HTTPS live URL opens cleanly on desktop and mobile",
                        ],
                        "bullets_ar": [
                            "1. تسجيل الدخول يعمل لحسابي المدير والموظف",
                            "2. الإضافة والتحديث والتعديل والحذف تُحفظ فعلياً في قاعدة البيانات",
                            "3. واجهة العربية RTL متناسقة بدون نصوص مقصوصة أو تداخل",
                            "4. الرابط الحي يعمل بسلاسة عبر HTTPS على الكمبيوتر والجوال",
                        ],
                    },
                ],
            },
        ],
    },
    {
        "week": 5,
        "title_en": "Case Study 2: Inventory & Orders",
        "title_ar": "دراسة حالة 2: المخزون والطلبات",
        "deliverable_en": "Multi-Table Stock & Order App",
        "deliverable_ar": "نظام مخزون وطلبات متعدد الجداول",
        "summary_en": "Build a multi-table Inventory & Order system with automatic stock deduction, low-stock alerts, role-based access, and printable receipts.",
        "summary_ar": "ابنِ نظام مخزون وطلبات متعدد الجداول مع خصم تلقائي من المخزون، تنبيهات النفاد، صلاحيات المستخدمين، وإيصالات قابلة للطباعة.",
        "sessions": [
            {
                "id": "s9",
                "number": 9,
                "duration_min": 90,
                "title_en": "Multi-Table Design: Products, Stock & Orders",
                "title_ar": "تصميم الجداول المترابطة: المنتجات والمخزون والطلبات",
                "objectives_en": [
                    "Connect Categories, Products, Orders, and Order Items cleanly",
                    "Enforce business rules: automatic stock deduction & out-of-stock prevention",
                    "Set up Manager vs Staff role permissions",
                ],
                "objectives_ar": [
                    "ربط جداول التصنيفات والمنتجات والطلبات وعناصر الطلبات",
                    "تطبيق القواعد التجارية: الخصم التلقائي ومنع البيع عند نفاد المخزون",
                    "تفعيل صلاحيات المدير مقابل الموظف",
                ],
                "homework_en": "Seed 12 products and test creating 3 multi-item orders.",
                "homework_ar": "أضف 12 منتجاً وجرّب إنشاء 3 طلبات متعددة الأصناف.",
                "slides": [
                    {
                        "title_en": "Teaching AI Software Engineer Strict Business Rules",
                        "title_ar": "توجيه مهندس البرمجيات الذكي لتطبيق القواعد التجارية الصارمة",
                        "bullets_en": [
                            "Rule A: Order qty > stock_qty → Block order with a clear bilingual error",
                            "Rule B: Confirmed order → Automatically subtract qty from stock",
                            "Rule C: Cancelled order → Automatically restore qty back to stock",
                        ],
                        "bullets_ar": [
                            "قاعدة أ: إذا كانت الكمية المطلوبة أكبر من المخزون ← امنع الطلب برسالة واضحة",
                            "قاعدة ب: عند تأكيد الطلب ← اخصم الكمية تلقائياً من المخزون",
                            "قاعدة ج: عند إلغاء الطلب ← أعد الكمية تلقائياً إلى المخزون",
                        ],
                    },
                ],
            },
            {
                "id": "s10",
                "number": 10,
                "duration_min": 90,
                "title_en": "Edge-Case Testing, Reports & Production Deploy",
                "title_ar": "اختبار الحالات الحرجة، التقارير، والنشر",
                "objectives_en": [
                    "Test low-stock alerts, order cancellation restock, and staff restrictions",
                    "Verify CSV export and printable bilingual order receipts",
                    "Deploy Case Study 2 to its own standalone live URL",
                ],
                "objectives_ar": [
                    "اختبار تنبيهات انخفاض المخزون واسترجاع الكميات وصلاحيات الموظفين",
                    "التحقق من تصدير CSV وطباعة إيصال الطلب باللغتين",
                    "نشر دراسة الحالة 2 على رابط مستقل جاهز للاستخدام",
                ],
                "homework_en": "Invite one friend or colleague to test your Inventory URL as Staff.",
                "homework_ar": "ادعُ زميلاً لتجربة رابط نظام المخزون الخاص بك بحساب موظف.",
                "slides": [
                    {
                        "title_en": "Testing Edge Cases Like a Pro",
                        "title_ar": "اختبار الحالات الحرجة باحتراف",
                        "bullets_en": [
                            "Try ordering 0 or -5 units — does the system block it?",
                            "Try logging in as Staff and deleting a product — is it blocked?",
                            "Ask AI Software Engineer to write automated backend tests for every rule",
                        ],
                        "bullets_ar": [
                            "جرّب طلب 0 أو -5 وحدات — هل يمنع النظام ذلك؟",
                            "جرّب الدخول كموظف ومحاولة حذف منتج — هل يتم المنع؟",
                            "اطلب من مهندس البرمجيات الذكي كتابة اختبارات آلية لكل قاعدة تجارية",
                        ],
                    },
                ],
            },
        ],
    },
    {
        "week": 6,
        "title_en": "Case Study 3 (Capstone) & Go-Live",
        "title_ar": "دراسة حالة 3 (مشروع التخرج) والإطلاق",
        "deliverable_en": "Invoice/Expense App + Demo Day",
        "deliverable_ar": "نظام الفواتير والمصروفات + يوم العروض",
        "summary_en": "Build your capstone Invoice & Expense Tracker (or your own business system), connect a custom domain, and present live on Demo Day.",
        "summary_ar": "ابنِ مشروع التخرج (نظام الفواتير والمصروفات أو نظام عملك الخاص)، اربط نطاقاً مخصصاً، واعرض مشروعك في يوم التخرج.",
        "sessions": [
            {
                "id": "s11",
                "number": 11,
                "duration_min": 90,
                "title_en": "Building Your Capstone System Independently",
                "title_ar": "بناء مشروع التخرج باستقلالية",
                "objectives_en": [
                    "Launch the Invoice & Expense Tracker (VAT, printable PDF invoices, P&L) or your own custom idea",
                    "Apply the full end-to-end workflow: Repo → DB → Scope → Build → Test",
                    "Receive live 1-on-1 architecture coaching during the session",
                ],
                "objectives_ar": [
                    "بناء نظام الفواتير والمصروفات (الضريبة، طباعة PDF، الأرباح والخسائر) أو فكرتك الخاصة",
                    "تطبيق الدورة الكاملة باستقلالية: مستودع ← قاعدة بيانات ← نطاق ← بناء ← اختبار",
                    "الحصول على إشراف وتوجيه مباشر من المدرب أثناء الجلسة",
                ],
                "homework_en": "Finalize your capstone live URL and prepare a 5-minute Demo Day walkthrough.",
                "homework_ar": "أكمل الرابط الحي لمشروع التخرج وجهّز عرضاً لمدة 5 دقائق ليوم التخرج.",
                "slides": [
                    {
                        "title_en": "Your Repeatable Playbook for Any Future System",
                        "title_ar": "منهجيتك القابلة للتكرار لأي نظام مستقبلي",
                        "bullets_en": [
                            "1. Create standalone GitHub repo + connect AI Software Engineer",
                            "2. Provision Supabase DB & store DATABASE_URL secret",
                            "3. Paste 5-part spec & confirm scope before coding",
                            "4. Review PR, test EN/AR live, iterate, and launch!",
                        ],
                        "bullets_ar": [
                            "1. إنشاء مستودع GitHub مستقل وربطه بمهندس البرمجيات الذكي",
                            "2. تجهيز قاعدة بيانات Supabase وحفظ DATABASE_URL في الأسرار",
                            "3. كتابة المواصفات الخماسية وتأكيد النطاق قبل البرمجة",
                            "4. مراجعة الـ PR واختبار النسخة الحية والإطلاق!",
                        ],
                    },
                ],
            },
            {
                "id": "s12",
                "number": 12,
                "duration_min": 90,
                "title_en": "Custom Domains, Maintenance & Demo Day",
                "title_ar": "النطاقات المخصصة، الصيانة، ويوم العروض",
                "objectives_en": [
                    "Connect a custom domain (e.g., app.yourcompany.com) with automatic HTTPS",
                    "Understand database backups, ongoing feature updates, and cost control",
                    "Present your live deployed system on Demo Day!",
                ],
                "objectives_ar": [
                    "ربط اسم نطاق مخصص (مثل app.yourcompany.com) مع شهادة HTTPS تلقائية",
                    "فهم النسخ الاحتياطي لقاعدة البيانات وتحديث الميزات وضبط التكاليف",
                    "عرض نظامك الحي أمام المجموعة في يوم التخرج!",
                ],
                "homework_en": "Keep building! Launch your first internal tool or client system within 14 days.",
                "homework_ar": "واصل البناء! أطلق أول أداة حقيقية لشركتك أو عميلك خلال 14 يوماً.",
                "slides": [
                    {
                        "title_en": "Demo Day & Next Steps",
                        "title_ar": "يوم العروض والخطوات القادمة",
                        "bullets_en": [
                            "5-minute live showcase: Problem → Live URL Demo → Lessons Learned",
                            "You now own 3 production repos, a Prompt Playbook, and a repeatable skill",
                            "Congratulations — welcome to the new generation of AI System Builders!",
                        ],
                        "bullets_ar": [
                            "عرض حي لمدة 5 دقائق: المشكلة ← استعراض الرابط الحي ← الدروس المستفادة",
                            "أصبحت تملك الآن 3 أنظمة حقيقية ودليل أوامر ومهارة قابلة للتكرار",
                            "مبارك التخرج — أهلاً بك في الجيل الجديد من بناة الأنظمة بالذكاء الاصطناعي!",
                        ],
                    },
                ],
            },
        ],
    },
]

SETUP_GUIDES = [
    {
        "id": "github",
        "icon": "git-branch",
        "title_en": "1. GitHub Account & New Repository",
        "title_ar": "1. إنشاء حساب GitHub وأول مستودع",
        "duration_en": "5 mins",
        "duration_ar": "5 دقائق",
        "steps_en": [
            "Open github.com and click Sign up (choose the Free plan).",
            "Click the '+' icon at the top-right and choose 'New repository'.",
            "Name your repo with lowercase letters and hyphens (e.g., my-mini-crm).",
            "Select 'Private' to keep your business system code secure.",
            "Leave README and .gitignore unchecked so AI Software Engineer initializes cleanly.",
            "Click 'Create repository'.",
        ],
        "steps_ar": [
            "افتح github.com واضغط Sign up واختر الخطة المجانية (Free).",
            "اضغط أيقونة '+' أعلى اليمين واختر 'New repository'.",
            "اكتب اسماً للمستودع بحروف صغيرة وشرطات (مثال: my-mini-crm).",
            "اختر 'Private' لحفظ خصوصية أنظمة عملك.",
            "اترك خيارات README و .gitignore غير محددة ليهيئها مهندس البرمجيات الذكي بنظافة.",
            "اضغط 'Create repository'.",
        ],
    },
    {
        "id": "ai-engineer",
        "icon": "cpu",
        "title_en": "2. Connect AI Software Engineer to Your GitHub Repo",
        "title_ar": "2. ربط مهندس البرمجيات الذكي بمستودع GitHub",
        "duration_en": "3 mins",
        "duration_ar": "3 دقائق",
        "steps_en": [
            "Sign in to your AI Software Engineer workspace (revealed live in Session 2).",
            "Go to Settings → Integrations → GitHub.",
            "Click 'Configure GitHub App' (or 'Add Repositories').",
            "Under Repository access, select your newly created repository.",
            "Click Save. AI Software Engineer can now push branches and open Pull Requests!",
        ],
        "steps_ar": [
            "سجّل الدخول إلى منصة مهندس البرمجيات الذكي (تُكشف في الجلسة 2).",
            "اذهب إلى Settings → Integrations → GitHub.",
            "اضغط 'Configure GitHub App' أو 'Add Repositories'.",
            "من صلاحيات المستودعات اختر المستودع الجديد الذي أنشأته.",
            "اضغط Save — الآن يمكن لمهندس البرمجيات الذكي العمل على مستودعك وفتح Pull Requests!",
        ],
    },
    {
        "id": "supabase",
        "icon": "database",
        "title_en": "3. Create Free PostgreSQL Database (Supabase)",
        "title_ar": "3. إنشاء قاعدة بيانات PostgreSQL مجانية (Supabase)",
        "duration_en": "5 mins",
        "duration_ar": "5 دقائق",
        "steps_en": [
            "Open supabase.com and sign in with your GitHub account.",
            "Click 'New project', pick a name (e.g., mini-crm-db) and region closest to your users.",
            "Set a strong Database Password (avoid @, #, ? characters) and save it safely.",
            "Wait ~60 seconds, then click 'Connect' at the top of the dashboard.",
            "Choose Connection String → URI → 'Session pooler' (port 5432).",
            "Copy the URI, replace [YOUR-PASSWORD], and save it in AI Software Engineer → Settings → Secrets as DATABASE_URL.",
        ],
        "steps_ar": [
            "افتح supabase.com وسجّل الدخول بحساب GitHub.",
            "اضغط 'New project'، اختر اسماً (مثل mini-crm-db) وأقرب منطقة جغرافية.",
            "أنشئ كلمة مرور قوية لقاعدة البيانات (بدون رموز @ أو # أو ?) واحفظها.",
            "انتظر 60 ثانية ثم اضغط زر 'Connect' أعلى لوحة التحكم.",
            "اختر Connection String → URI → 'Session pooler' (المنفذ 5432).",
            "انسخ الرابط واستبدل [YOUR-PASSWORD] ثم احفظه في مهندس البرمجيات الذكي → Settings → Secrets باسم DATABASE_URL.",
        ],
    },
    {
        "id": "flyio",
        "icon": "globe",
        "title_en": "4. Live Hosting Setup (Fly.io)",
        "title_ar": "4. إعداد الاستضافة الحية (Fly.io)",
        "duration_en": "5 mins",
        "duration_ar": "5 دقائق",
        "steps_en": [
            "Open fly.io and sign up using GitHub.",
            "Add a payment method to activate deployments.",
            "Go to Tokens in the left sidebar → Create Access Token (Organization / Deploy).",
            "Copy the token immediately (shown once).",
            "Save it in AI Software Engineer → Settings → Secrets as FLY_API_TOKEN.",
            "Tell AI Software Engineer: 'Deploy this app to Fly.io and send me the live URL + login.'",
        ],
        "steps_ar": [
            "افتح fly.io وسجّل الدخول بحساب GitHub.",
            "أضف بطاقة دفع لتفعيل النشر السحابي.",
            "من القائمة الجانبية اضغط Tokens ← Create Access Token (Organization / Deploy).",
            "انسخ الرمز فوراً (يظهر مرة واحدة فقط).",
            "احفظه في مهندس البرمجيات الذكي → Settings → Secrets باسم FLY_API_TOKEN.",
            "اطلب من مهندس البرمجيات الذكي: «انشر التطبيق على Fly.io وأرسل لي الرابط الحي وبيانات الدخول».",
        ],
    },
]

PROMPT_PLAYBOOK = [
    {
        "id": "kickoff",
        "category_en": "Project Kickoff",
        "category_ar": "بداية المشروع",
        "title_en": "Scope-First Kickoff Prompt (Always Use First)",
        "title_ar": "أمر البداية وتأكيد النطاق (استخدمه دائماً أولاً)",
        "prompt_en": """I want to build a standalone web system in the repository [owner/repo-name].

Goal: [1-2 sentences describing the business problem]
Users & Roles:
- Admin: [full control, settings, user management]
- Staff: [day-to-day operations]

Core Screens:
1. Login page
2. Dashboard with key KPIs
3. [Main module, e.g., Clients & Deals]
4. [Reports & Export]

Language: English and Arabic with RTL toggle.
Database: PostgreSQL using DATABASE_URL (fallback to SQLite locally).

Please propose the exact scope, database tables, and project structure and confirm your understanding before writing any code.""",
        "prompt_ar": """أريد بناء نظام ويب مستقل في المستودع [owner/repo-name].

الهدف: [جملة أو جملتان تشرحان المشكلة التي يحلها النظام]
المستخدمون والصلاحيات:
- المدير (Admin): [تحكم كامل، إعدادات، إدارة المستخدمين]
- الموظف (Staff): [العمليات اليومية]

الشاشات الأساسية:
1. شاشة تسجيل الدخول
2. لوحة التحكم ومؤشرات الأداء
3. [الشاشة الرئيسية مثل: العملاء والصفقات]
4. [التقارير والتصدير]

اللغة: العربية والإنجليزية مع دعم كامل لاتجاه RTL.
قاعدة البيانات: PostgreSQL عبر DATABASE_URL (مع SQLite محلياً).

الرجاء اقتراح نطاق العمل، الجداول، وهيكلة المشروع وتأكيد فهمك قبل كتابة أي كود.""",
    },
    {
        "id": "database",
        "category_en": "Database & Seed",
        "category_ar": "قاعدة البيانات",
        "title_en": "Database Schema & Demo Data Prompt",
        "title_ar": "أمر تصميم الجداول والبيانات التجريبية",
        "prompt_en": """Design the database schema for [system name] with these entities:
- [Entity 1]: [fields]
- [Entity 2]: [fields, linked to Entity 1]

Include realistic demo seed data (at least 10 records) and two default login accounts (Admin and Staff) so I can test immediately after deployment.""",
        "prompt_ar": """صمّم جداول قاعدة البيانات لنظام [اسم النظام] بحيث تشمل:
- [الجدول 1]: [الحقول المطلوبة]
- [الجدول 2]: [الحقول والعلاقة بالجدول 1]

أضف بيانات تجريبية واقعية (10 سجلات على الأقل) وحسابَي دخول افتراضيين (مدير وموظف) حتى أتمكن من تجربة النظام فوراً بعد النشر.""",
    },
    {
        "id": "feature",
        "category_en": "New Feature",
        "category_ar": "إضافة ميزة",
        "title_en": "Focused Feature Milestone Prompt",
        "title_ar": "أمر إضافة ميزة جديدة بشكل منظم",
        "prompt_en": """Add a new feature to [page/module]:
- Users should be able to [exact action, e.g., export filtered rows to CSV].
- Validation rule: [e.g., prevent saving if quantity is less than 1].
- Update both English and Arabic labels cleanly.

Open a PR, run tests, and confirm it works before replying.""",
        "prompt_ar": """أضف ميزة جديدة في صفحة [اسم الصفحة]:
- يستطيع المستخدم [الوصف الدقيق، مثل: تصدير الجدول المفلتر إلى CSV].
- قاعدة التحقق: [مثل: منع الحفظ إذا كانت الكمية أقل من 1].
- ترجم جميع النصوص الجديدة للعربية والإنجليزية.

افتح Pull Request وشغّل الاختبارات وتأكد أن كل شيء يعمل قبل الرد.""",
    },
    {
        "id": "bugfix",
        "category_en": "Debugging",
        "category_ar": "إصلاح الأخطاء",
        "title_en": "Crisp 3-Line Bug Report Prompt",
        "title_ar": "أمر الإبلاغ عن خطأ بدقة (3 أسطر)",
        "prompt_en": """I found a bug on [page name / URL]:
- What I did: [Clicked Add Order, picked Product A, qty 2, clicked Save]
- What happened: [Error 500 appeared and the order did not save]
- What I expected: [Order saves, stock decreases by 2, and a success message shows]

Please reproduce, fix it, add an automated test so it doesn't regress, and redeploy.""",
        "prompt_ar": """وجدت خطأ في صفحة [اسم الصفحة / الرابط]:
- ماذا فعلت: [ضغطت إضافة طلب، اخترت المنتج أ، الكمية 2، وضغطت حفظ]
- ماذا حدث: [ظهرت رسالة خطأ 500 ولم يُحفظ الطلب]
- ما كنت أتوقعه: [حفظ الطلب وخصم 2 من المخزون وظهور رسالة نجاح]

الرجاء إعادة إنتاج الخطأ، إصلاحه، إضافة اختبار لمنع تكراره، ثم إعادة النشر.""",
    },
    {
        "id": "bilingual",
        "category_en": "UI & Arabic RTL",
        "category_ar": "الواجهة والتعريب",
        "title_en": "Bilingual EN/AR & Mobile Polish Prompt",
        "title_ar": "أمر تحسين الواجهة والتعريب (RTL)",
        "prompt_en": """Review the entire app in both English (LTR) and Arabic (RTL):
- Fix any untranslated labels, clipped buttons, or misaligned icons.
- Ensure all tables scroll smoothly on mobile screens.
- Keep spacing, cards, and status badges visually consistent.""",
        "prompt_ar": """راجع كامل التطبيق باللغتين الإنجليزية (LTR) والعربية (RTL):
- أصلح أي نص غير مترجم أو أزرار مقصوصة أو أيقونات غير متناسقة الاتجاه.
- تأكد أن جميع الجداول تعمل بسلاسة على شاشة الجوال.
- وحّد ألوان شارات الحالات والمسافات بين البطاقات.""",
    },
    {
        "id": "deploy",
        "category_en": "Deployment",
        "category_ar": "النشر الحي",
        "title_en": "Production Fly.io Deployment Prompt",
        "title_ar": "أمر النشر على رابط حي (Fly.io)",
        "prompt_en": """Deploy this standalone app to Fly.io using my FLY_API_TOKEN and a persistent database.
After deploying:
1. Verify the live URL opens cleanly and login works.
2. Reply with the live URL plus Admin and Demo user credentials so I can test in my browser.""",
        "prompt_ar": """انشر هذا التطبيق المستقل على Fly.io باستخدام FLY_API_TOKEN وقاعدة بيانات دائمة.
بعد النشر:
1. تحقق من أن الرابط الحي يفتح بنجاح وأن تسجيل الدخول يعمل.
2. أرسل لي الرابط الحي مع بيانات دخول المدير والمستخدم التجريبي لأجربه في متصفحي.""",
    },
]

CASE_STUDIES = [
    {
        "id": "01-mini-crm",
        "week": 4,
        "difficulty_en": "Beginner",
        "difficulty_ar": "مبتدئ",
        "title_en": "Case Study 1: Lead & Client Tracker (Mini CRM)",
        "title_ar": "دراسة الحالة 1: نظام إدارة العملاء والصفقات (Mini CRM)",
        "summary_en": "Replace messy WhatsApp chats and spreadsheets with a shared pipeline dashboard, client directory, follow-up reminders, and CSV exports.",
        "summary_ar": "استبدل محادثات واتساب والجداول المتفرقة بلوحة مبيعات مشتركة، دليل عملاء، تذكيرات متابعة، وتصدير CSV.",
        "tables": ["users", "clients", "deals", "followups"],
        "features_en": [
            "Admin & Sales role login",
            "Visual Deal Pipeline (New → Contacted → Proposal → Won / Lost)",
            "KPI Dashboard (Total Leads, Open Pipeline, Won Value)",
            "Follow-up notes with due dates & completion toggle",
            "Bilingual EN/AR RTL + CSV export",
        ],
        "features_ar": [
            "تسجيل دخول بصلاحيات المدير والمبيعات",
            "مسار الصفقات (جديد ← تواصل ← عرض سعر ← فوز/خسارة)",
            "لوحة مؤشرات (إجمالي العملاء، قيمة الصفقات المفتوحة والمغلقة)",
            "سجل ملاحظات المتابعة مع التواريخ وحالة الإنجاز",
            "واجهة عربية وإنجليزية RTL + تصدير CSV",
        ],
        "prompt_en": """Build a standalone bilingual (English + Arabic with RTL) Lead & Client Tracker (Mini CRM) using FastAPI + PostgreSQL (SQLite fallback) + React + Tailwind CSS.
Include: Login (Admin & Sales), KPI Dashboard, Clients directory, Deals pipeline (New → Contacted → Proposal → Won/Lost), Follow-up timeline, and CSV export.
Confirm scope and schema before coding, then build, test, and deploy to Fly.io.""",
        "prompt_ar": """ابنِ نظام إدارة عملاء وصفقات (Mini CRM) مستقل ثنائي اللغة (عربي RTL + إنجليزي) باستخدام FastAPI و PostgreSQL و React و Tailwind.
يشمل: تسجيل الدخول (مدير ومبيعات)، لوحة مؤشرات، دليل العملاء، مسار الصفقات، سجل المتابعات، وتصدير CSV.
أكد النطاق والجداول قبل البرمجة ثم ابنِ واختبر وانشر على Fly.io.""",
    },
    {
        "id": "02-inventory-orders",
        "week": 5,
        "difficulty_en": "Intermediate",
        "difficulty_ar": "متوسط",
        "title_en": "Case Study 2: Inventory & Order Management",
        "title_ar": "دراسة الحالة 2: نظام إدارة المخزون والطلبات",
        "summary_en": "Prevent overselling with a multi-table inventory engine: SKUs, low-stock alerts, automatic stock deduction on orders, and instant restock on cancellations.",
        "summary_ar": "امنع البيع الزائد عبر محرك مخزون متعدد الجداول: رموز SKU، تنبيهات انخفاض المخزون، خصم تلقائي عند الطلب، واسترجاع فوري عند الإلغاء.",
        "tables": ["users", "categories", "products", "orders", "order_items"],
        "features_en": [
            "Manager vs Staff role-based access control",
            "Product catalog with SKU, bilingual names, price & reorder level",
            "Automatic stock deduction & out-of-stock protection",
            "Order cancellation restores stock automatically",
            "Low-stock alerts, CSV export & printable order receipt",
        ],
        "features_ar": [
            "صلاحيات منفصلة لمدير المخزون والموظف",
            "كتالوج منتجات برمز SKU وأسماء ثنائية اللغة وحد إعادة الطلب",
            "خصم تلقائي من المخزون ومنع البيع عند النفاد",
            "استرجاع تلقائي للكمية عند إلغاء الطلب",
            "تنبيهات انخفاض المخزون، تصدير CSV، وإيصال قابل للطباعة",
        ],
        "prompt_en": """Build a standalone bilingual (English + Arabic with RTL) Inventory & Order Management System using FastAPI + PostgreSQL (SQLite fallback) + React + Tailwind CSS.
Rules: Manager vs Staff roles, Products with SKU & reorder_level, automatic stock deduction on confirmed orders, block out-of-stock orders, restore stock on cancel, CSV export & printable receipt.
Confirm scope first, seed 12 products + 5 orders, test edge cases, and deploy to Fly.io.""",
        "prompt_ar": """ابنِ نظام إدارة مخزون وطلبات مستقل ثنائي اللغة (عربي RTL + إنجليزي) باستخدام FastAPI و PostgreSQL و React و Tailwind.
القواعد: صلاحيات مدير وموظف، منتجات مع SKU وحد تنبيه، خصم تلقائي عند تأكيد الطلب، منع البيع عند النفاد، استرجاع عند الإلغاء، تصدير CSV، وإيصال للطباعة.
أكد النطاق أولاً، أضف 12 منتجاً و5 طلبات تجريبية، اختبر الحالات الحرجة، وانشر على Fly.io.""",
    },
    {
        "id": "03-invoice-expense-tracker",
        "week": 6,
        "difficulty_en": "Capstone / Production",
        "difficulty_ar": "مشروع تخرج / إنتاجي",
        "title_en": "Case Study 3: Invoice & Expense Tracker",
        "title_ar": "دراسة الحالة 3: نظام الفواتير والمصروفات",
        "summary_en": "A complete financial mini-suite for freelancers, agencies, and SMBs: VAT invoices, printable PDFs, expense categories, and monthly Profit & Loss.",
        "summary_ar": "منظومة مالية متكاملة للمستقلين والشركات الصغيرة: فواتير مع الضريبة، طباعة PDF، تصنيف المصروفات، وتقرير الأرباح والخسائر الشهري.",
        "tables": ["users", "customers", "invoices", "invoice_items", "expenses"],
        "features_en": [
            "Monthly Revenue, Expenses, Net Profit & Overdue Invoices dashboard",
            "Dynamic invoice builder with line items & automatic VAT calculation",
            "Invoice workflow (Draft → Sent → Paid / Overdue) + printable PDF layout",
            "Expense tracker by category & payment method",
            "Monthly Profit & Loss summary with CSV export",
        ],
        "features_ar": [
            "لوحة الإيرادات الشهرية والمصروفات وصافي الربح والفواتير المتأخرة",
            "منشئ فواتير مرن مع بنود متعددة وحساب تلقائي للضريبة",
            "حالات الفاتورة (مسودة ← مرسلة ← مدفوعة / متأخرة) وطباعة PDF",
            "تسجيل المصروفات حسب التصنيف وطريقة الدفع",
            "ملخص الأرباح والخسائر الشهري مع تصدير CSV",
        ],
        "prompt_en": """Build a standalone bilingual (English + Arabic with RTL) Invoice & Expense Tracker using FastAPI + PostgreSQL (SQLite fallback) + React + Tailwind CSS.
Features: Revenue/Expenses/Net Profit dashboard, Customers directory, Invoice builder with line items & VAT + printable PDF, Expense logger by category, Monthly P&L summary with CSV export.
Confirm scope and schema first, seed realistic demo data, write tests for tax & totals, and deploy to Fly.io.""",
        "prompt_ar": """ابنِ نظام فواتير ومصروفات مستقل ثنائي اللغة (عربي RTL + إنجليزي) باستخدام FastAPI و PostgreSQL و React و Tailwind.
المزايا: لوحة الإيرادات والمصروفات وصافي الربح، دليل العملاء، منشئ فواتير مع الضريبة وطباعة PDF، سجل المصروفات، وتقرير الأرباح والخسائر مع تصدير CSV.
أكد النطاق والجداول أولاً، أضف بيانات تجريبية، اكتب اختبارات للحسابات، وانشر على Fly.io.""",
    },
]

DOWNLOADABLE_DOCS = [
    {
        "id": "syllabus-en",
        "path": "curriculum/syllabus-en.md",
        "filename": "syllabus-en.md",
        "title_en": "Complete 6-Week Syllabus (EN)",
        "title_ar": "المنهج الكامل لـ 6 أسابيع (إنجليزي)",
        "category": "curriculum",
    },
    {
        "id": "syllabus-ar",
        "path": "curriculum/syllabus-ar.md",
        "filename": "syllabus-ar.md",
        "title_en": "Complete 6-Week Syllabus (AR)",
        "title_ar": "المنهج الكامل لـ 6 أسابيع (عربي)",
        "category": "curriculum",
    },
    {
        "id": "instructor-guide-en",
        "path": "teaching-materials/instructor-guide-en.md",
        "filename": "instructor-guide-en.md",
        "title_en": "Instructor Live Teaching Guide (EN)",
        "title_ar": "دليل المدرب للجلسات المباشرة (إنجليزي)",
        "category": "instructor",
    },
    {
        "id": "instructor-guide-ar",
        "path": "teaching-materials/instructor-guide-ar.md",
        "filename": "instructor-guide-ar.md",
        "title_en": "Instructor Live Teaching Guide (AR)",
        "title_ar": "دليل المدرب للجلسات المباشرة (عربي)",
        "category": "instructor",
    },
    {
        "id": "setup-guides-en",
        "path": "teaching-materials/setup-guides-en.md",
        "filename": "setup-guides-en.md",
        "title_en": "Click-by-Click Setup Guides (EN)",
        "title_ar": "أدلة الإعداد خطوة بخطوة (إنجليزي)",
        "category": "student",
    },
    {
        "id": "setup-guides-ar",
        "path": "teaching-materials/setup-guides-ar.md",
        "filename": "setup-guides-ar.md",
        "title_en": "Click-by-Click Setup Guides (AR)",
        "title_ar": "أدلة الإعداد خطوة بخطوة (عربي)",
        "category": "student",
    },
    {
        "id": "prompt-playbook-en",
        "path": "teaching-materials/ai-prompt-playbook-en.md",
        "filename": "ai-prompt-playbook-en.md",
        "title_en": "AI Prompt Playbook (EN)",
        "title_ar": "دليل أوامر الذكاء الاصطناعي (إنجليزي)",
        "category": "student",
    },
    {
        "id": "prompt-playbook-ar",
        "path": "teaching-materials/ai-prompt-playbook-ar.md",
        "filename": "ai-prompt-playbook-ar.md",
        "title_en": "AI Prompt Playbook (AR)",
        "title_ar": "دليل أوامر الذكاء الاصطناعي (عربي)",
        "category": "student",
    },
    {
        "id": "homework-en",
        "path": "teaching-materials/homework-and-checklists-en.md",
        "filename": "homework-and-checklists-en.md",
        "title_en": "Homework & Troubleshooting FAQ (EN)",
        "title_ar": "الواجبات والأسئلة الشائعة (إنجليزي)",
        "category": "student",
    },
    {
        "id": "homework-ar",
        "path": "teaching-materials/homework-and-checklists-ar.md",
        "filename": "homework-and-checklists-ar.md",
        "title_en": "Homework & Troubleshooting FAQ (AR)",
        "title_ar": "الواجبات والأسئلة الشائعة (عربي)",
        "category": "student",
    },
    {
        "id": "case-01-schema",
        "path": "case-studies/01-mini-crm/starter-template/schema.sql",
        "filename": "case-01-mini-crm-schema.sql",
        "title_en": "Case Study 1: Mini CRM SQL Schema",
        "title_ar": "دراسة الحالة 1: مخطط SQL لنظام CRM",
        "category": "case-study",
    },
    {
        "id": "case-02-schema",
        "path": "case-studies/02-inventory-orders/starter-template/schema.sql",
        "filename": "case-02-inventory-schema.sql",
        "title_en": "Case Study 2: Inventory & Orders SQL Schema",
        "title_ar": "دراسة الحالة 2: مخطط SQL للمخزون والطلبات",
        "category": "case-study",
    },
    {
        "id": "case-03-schema",
        "path": "case-studies/03-invoice-expense-tracker/starter-template/schema.sql",
        "filename": "case-03-invoice-schema.sql",
        "title_en": "Case Study 3: Invoice & Expense SQL Schema",
        "title_ar": "دراسة الحالة 3: مخطط SQL للفواتير والمصروفات",
        "category": "case-study",
    },
]
