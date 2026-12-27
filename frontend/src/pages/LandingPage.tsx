import { useState } from 'react';
import {
  ArrowRight,
  ArrowLeft,
  Calendar,
  CheckCircle2,
  ChevronDown,
  Clock,
  Database,
  GitBranch,
  Layers,
  Rocket,
  Sparkles,
  Users,
} from 'lucide-react';
import { useLang } from '../context/LanguageContext';
import { CaseStudy, CohortInfo, CurriculumWeek } from '../types';

interface LandingPageProps {
  cohort: CohortInfo | null;
  curriculum: CurriculumWeek[];
  caseStudies: CaseStudy[];
  onOpenEnroll: () => void;
}

export function LandingPage({
  cohort,
  curriculum,
  caseStudies,
  onOpenEnroll,
}: LandingPageProps) {
  const { lang, isRtl, t } = useLang();
  const [openWeek, setOpenWeek] = useState<number>(1);
  const ArrowIcon = isRtl ? ArrowLeft : ArrowRight;

  const faqs = [
    { q: t('faq1Q'), a: t('faq1A') },
    { q: t('faq2Q'), a: t('faq2A') },
    { q: t('faq3Q'), a: t('faq3A') },
    { q: t('faq4Q'), a: t('faq4A') },
  ];

  return (
    <div>
      {/* Hero */}
      <section className="relative overflow-hidden bg-gradient-to-b from-indigo-950 via-slate-900 to-slate-900 py-20 sm:py-28 text-white">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="mx-auto max-w-3xl text-center">
            <div className="inline-flex items-center gap-2 rounded-full bg-indigo-500/20 px-4 py-1.5 text-xs font-semibold text-indigo-200 border border-indigo-400/30">
              <Sparkles className="h-3.5 w-3.5 text-amber-300" />
              <span>{t('badgeLive')}</span>
            </div>
            <h1 className="mt-6 text-3xl font-extrabold tracking-tight sm:text-5xl lg:text-6xl leading-tight">
              {t('heroTitle')}
            </h1>
            <p className="mt-6 text-base sm:text-lg text-slate-300 leading-relaxed">
              {t('heroSubtitle')}
            </p>
            <div className="mt-9 flex flex-col items-center justify-center gap-3.5 sm:flex-row">
              <button
                onClick={onOpenEnroll}
                className="inline-flex w-full sm:w-auto items-center justify-center gap-2 rounded-xl bg-indigo-500 px-7 py-3.5 text-sm font-bold text-white shadow-lg shadow-indigo-500/25 hover:bg-indigo-400 transition-colors cursor-pointer"
              >
                <span>{t('heroCtaPrimary')}</span>
                <ArrowIcon className="h-4 w-4" />
              </button>
              <a
                href="#curriculum"
                className="inline-flex w-full sm:w-auto items-center justify-center rounded-xl border border-white/20 bg-white/5 px-7 py-3.5 text-sm font-semibold text-white hover:bg-white/10 transition-colors"
              >
                {t('heroCtaSecondary')}
              </a>
            </div>
          </div>

          <div className="mt-16 grid grid-cols-2 gap-4 sm:grid-cols-4">
            {[
              { value: t('statWeeks'), label: t('statWeeksDesc') },
              { value: t('statSystems'), label: t('statSystemsDesc') },
              { value: t('statCoding'), label: t('statCodingDesc') },
              { value: t('statBilingual'), label: t('statBilingualDesc') },
            ].map((s, idx) => (
              <div
                key={idx}
                className="rounded-2xl border border-white/10 bg-white/5 p-5 text-center backdrop-blur-sm"
              >
                <div className="text-2xl font-extrabold text-white">{s.value}</div>
                <div className="mt-1 text-xs text-slate-300">{s.label}</div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Who it is for */}
      <section className="py-20 bg-white">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="mx-auto max-w-2xl text-center">
            <h2 className="text-2xl sm:text-3xl font-extrabold text-slate-900">{t('whoTitle')}</h2>
            <p className="mt-3 text-slate-600">{t('whoSubtitle')}</p>
          </div>
          <div className="mt-12 grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-4">
            {[
              { title: t('who1Title'), desc: t('who1Desc') },
              { title: t('who2Title'), desc: t('who2Desc') },
              { title: t('who3Title'), desc: t('who3Desc') },
              { title: t('who4Title'), desc: t('who4Desc') },
            ].map((item, i) => (
              <div
                key={i}
                className="rounded-2xl border border-slate-200 bg-slate-50/70 p-6 hover:border-indigo-300 hover:bg-white transition-all"
              >
                <div className="mb-3 flex h-10 w-10 items-center justify-center rounded-xl bg-indigo-100 text-indigo-700 font-bold">
                  0{i + 1}
                </div>
                <h3 className="text-base font-bold text-slate-900">{item.title}</h3>
                <p className="mt-2 text-sm text-slate-600 leading-relaxed">{item.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* 4-Step Method */}
      <section className="py-16 bg-slate-50 border-y border-slate-200/80">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <h2 className="text-center text-2xl sm:text-3xl font-extrabold text-slate-900">
            {t('howTitle')}
          </h2>
          <div className="mt-10 grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-4">
            {[
              { icon: GitBranch, title: t('step1Title'), desc: t('step1Desc') },
              { icon: Database, title: t('step2Title'), desc: t('step2Desc') },
              { icon: Layers, title: t('step3Title'), desc: t('step3Desc') },
              { icon: Rocket, title: t('step4Title'), desc: t('step4Desc') },
            ].map((st, idx) => {
              const Icon = st.icon;
              return (
                <div key={idx} className="rounded-2xl bg-white p-6 shadow-sm border border-slate-200">
                  <div className="mb-4 flex h-11 w-11 items-center justify-center rounded-xl bg-indigo-600 text-white">
                    <Icon className="h-5 w-5" />
                  </div>
                  <h3 className="text-base font-bold text-slate-900">{st.title}</h3>
                  <p className="mt-2 text-sm text-slate-600 leading-relaxed">{st.desc}</p>
                </div>
              );
            })}
          </div>
        </div>
      </section>

      {/* 6-Week Syllabus */}
      <section id="curriculum" className="py-20 bg-white">
        <div className="mx-auto max-w-5xl px-4 sm:px-6 lg:px-8">
          <div className="text-center">
            <h2 className="text-2xl sm:text-3xl font-extrabold text-slate-900">
              {t('syllabusTitle')}
            </h2>
            <p className="mt-3 text-slate-600">{t('syllabusSubtitle')}</p>
          </div>

          <div className="mt-12 space-y-4">
            {curriculum.map((wk) => {
              const isOpen = openWeek === wk.week;
              return (
                <div
                  key={wk.week}
                  className="overflow-hidden rounded-2xl border border-slate-200 bg-white shadow-sm"
                >
                  <button
                    onClick={() => setOpenWeek(isOpen ? 0 : wk.week)}
                    className="flex w-full items-center justify-between gap-4 px-6 py-5 text-start hover:bg-slate-50 transition-colors cursor-pointer"
                  >
                    <div className="flex items-center gap-4">
                      <span className="flex h-11 w-11 shrink-0 items-center justify-center rounded-xl bg-indigo-600 text-sm font-extrabold text-white">
                        W{wk.week}
                      </span>
                      <div>
                        <div className="text-xs font-semibold uppercase tracking-wide text-indigo-600">
                          {t('weekLabel')} {wk.week} · {t('deliverableLabel')}:{' '}
                          {lang === 'ar' ? wk.deliverable_ar : wk.deliverable_en}
                        </div>
                        <div className="mt-0.5 text-base sm:text-lg font-bold text-slate-900">
                          {lang === 'ar' ? wk.title_ar : wk.title_en}
                        </div>
                      </div>
                    </div>
                    <ChevronDown
                      className={`h-5 w-5 shrink-0 text-slate-400 transition-transform ${
                        isOpen ? 'rotate-180' : ''
                      }`}
                    />
                  </button>

                  {isOpen && (
                    <div className="border-t border-slate-100 bg-slate-50/70 px-6 py-5 space-y-4">
                      <p className="text-sm text-slate-600">
                        {lang === 'ar' ? wk.summary_ar : wk.summary_en}
                      </p>
                      <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
                        {wk.sessions.map((s) => (
                          <div
                            key={s.id}
                            className="rounded-xl border border-slate-200 bg-white p-4"
                          >
                            <div className="text-xs font-semibold text-indigo-600">
                              {t('sessionLabel')} {s.number} · {s.duration_min} min
                            </div>
                            <h4 className="mt-1 font-bold text-slate-900">
                              {lang === 'ar' ? s.title_ar : s.title_en}
                            </h4>
                            <ul className="mt-3 space-y-1.5 text-xs text-slate-600">
                              {(lang === 'ar' ? s.objectives_ar : s.objectives_en).map((obj, idx) => (
                                <li key={idx} className="flex items-start gap-2">
                                  <CheckCircle2 className="mt-0.5 h-3.5 w-3.5 shrink-0 text-emerald-500" />
                                  <span>{obj}</span>
                                </li>
                              ))}
                            </ul>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              );
            })}
          </div>
        </div>
      </section>

      {/* Case Studies */}
      <section id="case-studies" className="py-20 bg-slate-900 text-white">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="mx-auto max-w-2xl text-center">
            <h2 className="text-2xl sm:text-3xl font-extrabold">{t('casesTitle')}</h2>
            <p className="mt-3 text-slate-300">{t('casesSubtitle')}</p>
          </div>

          <div className="mt-12 grid grid-cols-1 gap-6 lg:grid-cols-3">
            {caseStudies.map((cs) => (
              <div
                key={cs.id}
                className="flex flex-col justify-between rounded-2xl border border-white/10 bg-white/5 p-6 backdrop-blur-sm"
              >
                <div>
                  <div className="flex items-center justify-between text-xs font-semibold">
                    <span className="rounded-full bg-indigo-500/20 px-3 py-1 text-indigo-300 border border-indigo-400/30">
                      {t('weekLabel')} {cs.week}
                    </span>
                    <span className="text-emerald-300">
                      {lang === 'ar' ? cs.difficulty_ar : cs.difficulty_en}
                    </span>
                  </div>
                  <h3 className="mt-4 text-lg font-bold text-white">
                    {lang === 'ar' ? cs.title_ar : cs.title_en}
                  </h3>
                  <p className="mt-2 text-sm text-slate-300 leading-relaxed">
                    {lang === 'ar' ? cs.summary_ar : cs.summary_en}
                  </p>
                  <ul className="mt-5 space-y-2 text-xs text-slate-200">
                    {(lang === 'ar' ? cs.features_ar : cs.features_en).map((f, idx) => (
                      <li key={idx} className="flex items-start gap-2">
                        <CheckCircle2 className="mt-0.5 h-4 w-4 shrink-0 text-emerald-400" />
                        <span>{f}</span>
                      </li>
                    ))}
                  </ul>
                </div>

                <div className="mt-6 border-t border-white/10 pt-4">
                  <div className="text-[11px] font-semibold uppercase tracking-wide text-slate-400">
                    {t('tablesLabel')}
                  </div>
                  <div className="mt-2 flex flex-wrap gap-1.5">
                    {cs.tables.map((tb) => (
                      <span
                        key={tb}
                        className="rounded-md bg-slate-800 px-2 py-0.5 text-xs font-mono text-indigo-300"
                      >
                        {tb}
                      </span>
                    ))}
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Live Cohort Schedule */}
      <section id="schedule" className="py-20 bg-indigo-50/70 border-y border-indigo-100">
        <div className="mx-auto max-w-5xl px-4 sm:px-6 lg:px-8">
          <div className="rounded-3xl bg-white p-8 sm:p-10 shadow-xl border border-indigo-100">
            <div className="flex flex-col justify-between gap-6 md:flex-row md:items-center">
              <div>
                <span className="inline-block rounded-full bg-emerald-100 px-3 py-1 text-xs font-bold text-emerald-700">
                  {lang === 'ar'
                    ? cohort?.cohort_title_ar || 'الدفعة الأولى — بث مباشر أونلاين'
                    : cohort?.cohort_title_en || 'Cohort 1 — Live Online'}
                </span>
                <h2 className="mt-3 text-2xl sm:text-3xl font-extrabold text-slate-900">
                  {t('scheduleTitle')}
                </h2>
              </div>
              <button
                onClick={onOpenEnroll}
                className="inline-flex items-center justify-center gap-2 rounded-xl bg-indigo-600 px-7 py-3.5 text-sm font-bold text-white shadow-md hover:bg-indigo-700 transition-colors cursor-pointer"
              >
                <span>{t('heroCtaPrimary')}</span>
                <ArrowIcon className="h-4 w-4" />
              </button>
            </div>

            <div className="mt-8 grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
              <div className="rounded-2xl bg-slate-50 p-4 border border-slate-200">
                <div className="flex items-center gap-2 text-xs font-semibold text-slate-500">
                  <Calendar className="h-4 w-4 text-indigo-600" />
                  {t('scheduleStart')}
                </div>
                <div className="mt-1.5 text-base font-bold text-slate-900">
                  {lang === 'ar' ? cohort?.start_date_ar || '12 يناير 2027' : cohort?.start_date || 'January 12, 2027'}
                </div>
              </div>
              <div className="rounded-2xl bg-slate-50 p-4 border border-slate-200">
                <div className="flex items-center gap-2 text-xs font-semibold text-slate-500">
                  <Clock className="h-4 w-4 text-indigo-600" />
                  {t('scheduleTime')}
                </div>
                <div className="mt-1.5 text-sm font-bold text-slate-900">
                  {lang === 'ar'
                    ? cohort?.schedule_ar || 'الإثنين والخميس · 7:00 – 8:30 مساءً'
                    : cohort?.schedule_en || 'Mon & Thu · 7:00 PM – 8:30 PM (GMT+3)'}
                </div>
              </div>
              <div className="rounded-2xl bg-slate-50 p-4 border border-slate-200">
                <div className="flex items-center gap-2 text-xs font-semibold text-slate-500">
                  <Users className="h-4 w-4 text-indigo-600" />
                  {t('scheduleSeats')}
                </div>
                <div className="mt-1.5 text-base font-bold text-emerald-700">
                  {cohort?.seats_left ?? 23} / {cohort?.seats_total ?? 25}
                </div>
              </div>
              <div className="rounded-2xl bg-slate-50 p-4 border border-slate-200">
                <div className="flex items-center gap-2 text-xs font-semibold text-slate-500">
                  <Sparkles className="h-4 w-4 text-indigo-600" />
                  {t('schedulePrice')}
                </div>
                <div className="mt-1.5 text-base font-bold text-indigo-700">
                  {lang === 'ar' ? cohort?.price_label_ar || '299$ / التسجيل المبكر' : cohort?.price_label || '$299 / Early Bird'}
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* FAQ */}
      <section id="faq" className="py-20 bg-white">
        <div className="mx-auto max-w-4xl px-4 sm:px-6 lg:px-8">
          <h2 className="text-center text-2xl sm:text-3xl font-extrabold text-slate-900">
            {t('faqTitle')}
          </h2>
          <div className="mt-10 grid grid-cols-1 gap-5 sm:grid-cols-2">
            {faqs.map((item, idx) => (
              <div key={idx} className="rounded-2xl border border-slate-200 bg-slate-50/70 p-6">
                <h3 className="text-base font-bold text-slate-900">{item.q}</h3>
                <p className="mt-2 text-sm text-slate-600 leading-relaxed">{item.a}</p>
              </div>
            ))}
          </div>
        </div>
      </section>
    </div>
  );
}
