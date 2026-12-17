import { useEffect, useState } from 'react';
import {
  BookOpen,
  Check,
  CheckCircle2,
  Copy,
  Download,
  ExternalLink,
  FolderGit2,
  Presentation,
  Sparkles,
  Wrench,
} from 'lucide-react';
import { useLang } from '../context/LanguageContext';
import { useAuth } from '../context/AuthContext';
import { apiFetch } from '../api/client';
import {
  CaseStudy,
  CohortInfo,
  CurriculumWeek,
  DownloadDoc,
  PromptItem,
  SessionItem,
  SetupGuide,
} from '../types';
import { SlideViewer } from '../components/SlideViewer';

interface PortalPayload {
  cohort: CohortInfo;
  curriculum: CurriculumWeek[];
  setup_guides: SetupGuide[];
  prompts: PromptItem[];
  case_studies: CaseStudy[];
  downloads: DownloadDoc[];
}

type PortalTab = 'modules' | 'setup' | 'prompts' | 'cases' | 'downloads';

export function StudentPortal() {
  const { lang, t } = useLang();
  const { token, user } = useAuth();
  const [data, setData] = useState<PortalPayload | null>(null);
  const [completed, setCompleted] = useState<string[]>([]);
  const [tab, setTab] = useState<PortalTab>('modules');
  const [activeSlideSession, setActiveSlideSession] = useState<SessionItem | null>(null);
  const [copiedId, setCopiedId] = useState<string | null>(null);

  useEffect(() => {
    if (!token) return;
    Promise.all([
      apiFetch<PortalPayload>('/api/course/portal', { token }),
      apiFetch<{ completed_sessions: string[] }>('/api/progress', { token }),
    ]).then(([portalData, prog]) => {
      setData(portalData);
      setCompleted(prog.completed_sessions);
    });
  }, [token]);

  const toggleSession = async (sessionId: string) => {
    if (!token) return;
    const next = !completed.includes(sessionId);
    const res = await apiFetch<{ completed_sessions: string[] }>(`/api/progress/${sessionId}`, {
      method: 'POST',
      token,
      body: JSON.stringify({ completed: next }),
    });
    setCompleted(res.completed_sessions);
  };

  const copyText = async (id: string, text: string) => {
    await navigator.clipboard.writeText(text);
    setCopiedId(id);
    setTimeout(() => setCopiedId(null), 1800);
  };

  const handleDownload = async (doc: DownloadDoc) => {
    if (!token) return;
    const res = await fetch(`/api/course/download/${doc.id}`, {
      headers: { Authorization: `Bearer ${token}` },
    });
    if (!res.ok) return;
    const blob = await res.blob();
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = doc.filename;
    a.click();
    URL.revokeObjectURL(url);
  };

  if (!data) {
    return (
      <div className="mx-auto max-w-7xl px-4 py-16 text-center text-slate-500">Loading...</div>
    );
  }

  const totalSessions = data.curriculum.reduce((sum, w) => sum + w.sessions.length, 0);
  const pct = totalSessions ? Math.round((completed.length / totalSessions) * 100) : 0;

  return (
    <div className="mx-auto max-w-7xl px-4 py-8 sm:px-6 lg:px-8">
      {/* Header banner */}
      <div className="rounded-3xl bg-gradient-to-r from-indigo-900 to-slate-900 p-6 sm:p-8 text-white shadow-lg">
        <div className="flex flex-col justify-between gap-6 md:flex-row md:items-center">
          <div>
            <div className="text-xs font-semibold uppercase tracking-wide text-indigo-300">
              {t('portalWelcome')}
            </div>
            <h1 className="mt-1 text-2xl sm:text-3xl font-extrabold">{user?.full_name}</h1>
            <p className="mt-1 text-sm text-slate-300">
              {lang === 'ar' ? data.cohort.schedule_ar : data.cohort.schedule_en}
            </p>
          </div>
          <div className="flex flex-col sm:flex-row items-stretch sm:items-center gap-4">
            <div className="rounded-2xl bg-white/10 px-5 py-3 backdrop-blur-sm min-w-[200px]">
              <div className="flex items-center justify-between text-xs text-indigo-200">
                <span>{t('portalProgress')}</span>
                <span className="font-bold text-white">{pct}%</span>
              </div>
              <div className="mt-2 h-2 w-full rounded-full bg-white/20 overflow-hidden">
                <div
                  className="h-full rounded-full bg-emerald-400 transition-all"
                  style={{ width: `${pct}%` }}
                />
              </div>
              <div className="mt-1.5 text-[11px] text-slate-300">
                {completed.length} / {totalSessions} {t('sessionsCompleted')}
              </div>
            </div>
            {data.cohort.meeting_url && (
              <a
                href={data.cohort.meeting_url}
                target="_blank"
                rel="noreferrer"
                className="inline-flex items-center justify-center gap-2 rounded-xl bg-emerald-500 px-5 py-3 text-sm font-bold text-white hover:bg-emerald-400 transition-colors"
              >
                <ExternalLink className="h-4 w-4" />
                {t('joinLiveClass')}
              </a>
            )}
          </div>
        </div>
      </div>

      {/* Tabs */}
      <div className="mt-6 flex flex-wrap gap-2 border-b border-slate-200 pb-3">
        {(
          [
            { id: 'modules', label: t('tabModules'), icon: BookOpen },
            { id: 'setup', label: t('tabSetup'), icon: Wrench },
            { id: 'prompts', label: t('tabPrompts'), icon: Sparkles },
            { id: 'cases', label: t('tabCases'), icon: FolderGit2 },
            { id: 'downloads', label: t('tabDownloads'), icon: Download },
          ] as const
        ).map((item) => {
          const Icon = item.icon;
          const active = tab === item.id;
          return (
            <button
              key={item.id}
              onClick={() => setTab(item.id)}
              className={`inline-flex items-center gap-2 rounded-xl px-4 py-2.5 text-sm font-semibold transition-colors cursor-pointer ${
                active
                  ? 'bg-indigo-600 text-white shadow-sm'
                  : 'bg-white text-slate-600 border border-slate-200 hover:bg-slate-50'
              }`}
            >
              <Icon className="h-4 w-4" />
              {item.label}
            </button>
          );
        })}
      </div>

      {/* Tab 1: Modules & Slides */}
      {tab === 'modules' && (
        <div className="mt-6 space-y-6">
          {data.curriculum.map((wk) => (
            <div key={wk.week} className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
              <div className="flex flex-wrap items-center justify-between gap-2 border-b border-slate-100 pb-4">
                <div>
                  <span className="text-xs font-bold uppercase text-indigo-600">
                    {t('weekLabel')} {wk.week}
                  </span>
                  <h2 className="text-lg font-extrabold text-slate-900">
                    {lang === 'ar' ? wk.title_ar : wk.title_en}
                  </h2>
                </div>
                <span className="rounded-full bg-indigo-50 px-3 py-1 text-xs font-semibold text-indigo-700">
                  {t('deliverableLabel')}: {lang === 'ar' ? wk.deliverable_ar : wk.deliverable_en}
                </span>
              </div>

              <div className="mt-4 grid grid-cols-1 gap-4 lg:grid-cols-2">
                {wk.sessions.map((s) => {
                  const isDone = completed.includes(s.id);
                  return (
                    <div
                      key={s.id}
                      className={`rounded-xl border p-5 transition-all ${
                        isDone
                          ? 'border-emerald-200 bg-emerald-50/40'
                          : 'border-slate-200 bg-slate-50/50'
                      }`}
                    >
                      <div className="flex items-start justify-between gap-3">
                        <div>
                          <div className="text-xs font-bold text-indigo-600">
                            {t('sessionLabel')} {s.number} · {s.duration_min} min
                          </div>
                          <h3 className="mt-1 text-base font-bold text-slate-900">
                            {lang === 'ar' ? s.title_ar : s.title_en}
                          </h3>
                        </div>
                        <button
                          onClick={() => toggleSession(s.id)}
                          className={`inline-flex shrink-0 items-center gap-1 rounded-lg px-3 py-1.5 text-xs font-semibold cursor-pointer ${
                            isDone
                              ? 'bg-emerald-600 text-white'
                              : 'border border-slate-300 bg-white text-slate-700 hover:bg-slate-100'
                          }`}
                        >
                          <CheckCircle2 className="h-3.5 w-3.5" />
                          {isDone ? t('completed') : t('markComplete')}
                        </button>
                      </div>

                      <div className="mt-3 text-xs font-semibold text-slate-500">
                        {t('objectives')}
                      </div>
                      <ul className="mt-1.5 space-y-1 text-xs text-slate-700">
                        {(lang === 'ar' ? s.objectives_ar : s.objectives_en).map((o, i) => (
                          <li key={i} className="flex items-start gap-1.5">
                            <span className="text-indigo-500">•</span>
                            <span>{o}</span>
                          </li>
                        ))}
                      </ul>

                      <div className="mt-3 rounded-lg bg-amber-50 border border-amber-200/70 px-3 py-2 text-xs text-amber-900">
                        <strong>{t('homework')}:</strong>{' '}
                        {lang === 'ar' ? s.homework_ar : s.homework_en}
                      </div>

                      <div className="mt-4">
                        <button
                          onClick={() => setActiveSlideSession(s)}
                          className="inline-flex items-center gap-2 rounded-lg bg-indigo-600 px-3.5 py-2 text-xs font-semibold text-white hover:bg-indigo-700 cursor-pointer"
                        >
                          <Presentation className="h-4 w-4" />
                          {t('openSlides')} ({s.slides.length})
                        </button>
                      </div>
                    </div>
                  );
                })}
              </div>
            </div>
          ))}
        </div>
      )}

      {/* Tab 2: Click-by-Click Setup Guides */}
      {tab === 'setup' && (
        <div className="mt-6 grid grid-cols-1 gap-6 lg:grid-cols-2">
          {data.setup_guides.map((g) => (
            <div key={g.id} className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
              <div className="flex items-center justify-between">
                <h2 className="text-lg font-bold text-slate-900">
                  {lang === 'ar' ? g.title_ar : g.title_en}
                </h2>
                <span className="rounded-full bg-slate-100 px-3 py-1 text-xs font-semibold text-slate-600">
                  {lang === 'ar' ? g.duration_ar : g.duration_en}
                </span>
              </div>
              <ol className="mt-4 space-y-3">
                {(lang === 'ar' ? g.steps_ar : g.steps_en).map((step, i) => (
                  <li key={i} className="flex items-start gap-3 text-sm text-slate-700">
                    <span className="flex h-6 w-6 shrink-0 items-center justify-center rounded-full bg-indigo-100 text-xs font-bold text-indigo-700">
                      {i + 1}
                    </span>
                    <span className="leading-relaxed">{step}</span>
                  </li>
                ))}
              </ol>
            </div>
          ))}
        </div>
      )}

      {/* Tab 3: Devin Prompt Playbook */}
      {tab === 'prompts' && (
        <div className="mt-6 grid grid-cols-1 gap-6 lg:grid-cols-2">
          {data.prompts.map((p) => {
            const text = lang === 'ar' ? p.prompt_ar : p.prompt_en;
            const isCopied = copiedId === p.id;
            return (
              <div key={p.id} className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm flex flex-col">
                <div className="flex items-start justify-between gap-3">
                  <div>
                    <span className="rounded-full bg-indigo-50 px-2.5 py-0.5 text-xs font-semibold text-indigo-700">
                      {lang === 'ar' ? p.category_ar : p.category_en}
                    </span>
                    <h3 className="mt-2 text-base font-bold text-slate-900">
                      {lang === 'ar' ? p.title_ar : p.title_en}
                    </h3>
                  </div>
                  <button
                    onClick={() => copyText(p.id, text)}
                    className={`inline-flex shrink-0 items-center gap-1.5 rounded-lg px-3 py-1.5 text-xs font-semibold cursor-pointer ${
                      isCopied
                        ? 'bg-emerald-600 text-white'
                        : 'bg-slate-900 text-white hover:bg-slate-800'
                    }`}
                  >
                    {isCopied ? <Check className="h-3.5 w-3.5" /> : <Copy className="h-3.5 w-3.5" />}
                    {isCopied ? t('copied') : t('copyPrompt')}
                  </button>
                </div>
                <pre className="mt-4 flex-1 whitespace-pre-wrap rounded-xl bg-slate-950 p-4 text-xs leading-relaxed text-slate-100 font-mono overflow-x-auto">
                  {text}
                </pre>
              </div>
            );
          })}
        </div>
      )}

      {/* Tab 4: Case Studies */}
      {tab === 'cases' && (
        <div className="mt-6 space-y-6">
          {data.case_studies.map((cs) => {
            const promptText = lang === 'ar' ? cs.prompt_ar : cs.prompt_en;
            const isCopied = copiedId === cs.id;
            return (
              <div key={cs.id} className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <div>
                    <span className="rounded-full bg-indigo-50 px-3 py-1 text-xs font-bold text-indigo-700">
                      {t('weekLabel')} {cs.week} · {lang === 'ar' ? cs.difficulty_ar : cs.difficulty_en}
                    </span>
                    <h2 className="mt-2 text-xl font-extrabold text-slate-900">
                      {lang === 'ar' ? cs.title_ar : cs.title_en}
                    </h2>
                  </div>
                  <button
                    onClick={() => copyText(cs.id, promptText)}
                    className={`inline-flex items-center gap-1.5 rounded-xl px-4 py-2 text-xs font-semibold cursor-pointer ${
                      isCopied
                        ? 'bg-emerald-600 text-white'
                        : 'bg-indigo-600 text-white hover:bg-indigo-700'
                    }`}
                  >
                    {isCopied ? <Check className="h-4 w-4" /> : <Copy className="h-4 w-4" />}
                    {isCopied ? t('copied') : t('copyPrompt')}
                  </button>
                </div>
                <p className="mt-2 text-sm text-slate-600">
                  {lang === 'ar' ? cs.summary_ar : cs.summary_en}
                </p>

                <div className="mt-4 grid grid-cols-1 gap-5 lg:grid-cols-2">
                  <div>
                    <ul className="space-y-2 text-sm text-slate-700">
                      {(lang === 'ar' ? cs.features_ar : cs.features_en).map((f, i) => (
                        <li key={i} className="flex items-start gap-2">
                          <CheckCircle2 className="mt-0.5 h-4 w-4 shrink-0 text-emerald-500" />
                          <span>{f}</span>
                        </li>
                      ))}
                    </ul>
                    <div className="mt-4 flex flex-wrap gap-1.5">
                      {cs.tables.map((tb) => (
                        <span
                          key={tb}
                          className="rounded-md bg-slate-100 px-2.5 py-1 text-xs font-mono font-semibold text-slate-700"
                        >
                          {tb}
                        </span>
                      ))}
                    </div>
                  </div>
                  <pre className="whitespace-pre-wrap rounded-xl bg-slate-950 p-4 text-xs leading-relaxed text-slate-100 font-mono">
                    {promptText}
                  </pre>
                </div>
              </div>
            );
          })}
        </div>
      )}

      {/* Tab 5: Downloadable Teaching Materials & SQL Schemas */}
      {tab === 'downloads' && (
        <div className="mt-6 grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {data.downloads.map((doc) => (
            <div
              key={doc.id}
              className="flex items-center justify-between gap-3 rounded-2xl border border-slate-200 bg-white p-5 shadow-sm"
            >
              <div>
                <div className="text-[11px] font-bold uppercase text-indigo-600">{doc.category}</div>
                <div className="mt-1 text-sm font-bold text-slate-900">
                  {lang === 'ar' ? doc.title_ar : doc.title_en}
                </div>
                <div className="mt-0.5 text-xs font-mono text-slate-400">{doc.filename}</div>
              </div>
              <button
                onClick={() => handleDownload(doc)}
                className="inline-flex shrink-0 items-center gap-1.5 rounded-xl bg-slate-900 px-3.5 py-2 text-xs font-semibold text-white hover:bg-indigo-600 transition-colors cursor-pointer"
              >
                <Download className="h-3.5 w-3.5" />
                {t('downloadFile')}
              </button>
            </div>
          ))}
        </div>
      )}

      <SlideViewer session={activeSlideSession} onClose={() => setActiveSlideSession(null)} />
    </div>
  );
}
