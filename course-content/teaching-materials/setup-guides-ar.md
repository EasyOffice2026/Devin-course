# أدلة الإعداد خطوة بخطوة للمتدربين (AR)

اتبع هذه الخطوات المرقمة بدقة خلال الأسابيع الثلاثة الأولى — بدون أي برمجة!

---

## الدليل 1: إنشاء حساب GitHub وأول مستودع (Repository)
1. افتح الموقع [https://github.com](https://github.com) واضغط **Sign up** (أو **Sign in** إذا كان لديك حساب).
2. فعّل بريدك الإلكتروني واختر الخطة المجانية (**Free**).
3. اضغط على علامة **+** أعلى اليمين واختر **New repository**.
4. اكتب اسماً واضحاً للمستودع بدون مسافات (مثال: `my-mini-crm`).
5. اختر **Private** (خاص) لحماية أنظمة عملك.
6. اترك خيارات *Add a README* و *.gitignore* غير محددة.
7. اضغط **Create repository**.

---

## الدليل 2: ربط Devin بمستودع GitHub الخاص بك
1. سجّل الدخول إلى Devin عبر [https://app.devin.ai](https://app.devin.ai).
2. انتقل إلى **Settings → Integrations → GitHub**.
3. اضغط **Configure GitHub App** (أو **Add Repositories**).
4. من قسم **Repository access** اختر **Only select repositories** وحدد المستودع الجديد (`my-mini-crm`).
5. اضغط **Save**. الآن يستطيع Devin إنشاء الفروع وفتح طلبات الدمج (Pull Requests) تلقائياً!

---

## الدليل 3: إنشاء قاعدة بيانات سحابية مجانية (Supabase PostgreSQL)
1. افتح [https://supabase.com](https://supabase.com) واضغط **Start your project** وسجّل الدخول بحساب GitHub.
2. اضغط **New project** واكتب اسماً للمشروع (مثال: `mini-crm-db`).
3. اختر كلمة مرور قوية لقاعدة البيانات (**Database Password**) بدون رموز خاصة مثل `@` أو `#` أو `?` واحفظها في مكان آمن.
4. اختر أقرب منطقة جغرافية (**Region**) لمستخدميك واضغط **Create new project**.
5. انتظر حوالي 60 ثانية حتى يكتمل تجهيز قاعدة البيانات.
6. اضغط زر **Connect** أعلى لوحة التحكم.
7. من قسم **Connection String → URI** اختر **Session pooler** (المنفذ `5432`).
8. انسخ الرابط واستبدل `[YOUR-PASSWORD]` بكلمة المرور التي أنشأتها في الخطوة 3.
9. احفظ الرابط بأمان داخل Devin: افتح **Settings → Secrets → Add Secret**، وسمِّه `DATABASE_URL` ثم الصق الرابط. لا تكتب كلمات المرور داخل الكود أبداً!

---

## الدليل 4: إعداد الاستضافة (Fly.io) للحصول على رابط حي للنظام
1. افتح [https://fly.io](https://fly.io) وسجّل الدخول بحساب GitHub.
2. أضف بطاقة دفع لتفعيل النشر (التطبيقات الصغيرة تكلّف بضعة دولارات شهرياً فقط).
3. من القائمة الجانبية اضغط **Tokens** ← **Create Access Token** واختر رمز نشر (**Deploy / Organization token**).
4. انسخ الرمز فوراً (يظهر مرة واحدة فقط).
5. افتح Devin ← **Settings → Secrets → Add Secret**، وسمِّه `FLY_API_TOKEN` ثم الصق الرمز.
6. الآن يكفي أن تطلب من Devin: *«انشر النظام على Fly.io وأرسل لي الرابط الحي وبيانات تسجيل الدخول»*.
