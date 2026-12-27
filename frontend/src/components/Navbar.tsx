import { Globe, GraduationCap, LogOut, ShieldCheck, BookOpen } from 'lucide-react';
import { useLang } from '../context/LanguageContext';
import { useAuth } from '../context/AuthContext';
import { CohortInfo } from '../types';

export type ViewRoute = 'home' | 'login' | 'portal' | 'admin';

interface NavbarProps {
  view: ViewRoute;
  onNavigate: (v: ViewRoute) => void;
  onOpenEnroll: () => void;
  cohort?: CohortInfo | null;
}

export function Navbar({ view, onNavigate, onOpenEnroll, cohort }: NavbarProps) {
  const { lang, toggleLang, t } = useLang();
  const { user, logout } = useAuth();

  const brandName =
    lang === 'ar'
      ? cohort?.brand_ar || 'أكاديمية نيكسيرا للذكاء الاصطناعي'
      : cohort?.brand_en || 'Nexera AI Academy';

  return (
    <header className="sticky top-0 z-40 border-b border-slate-200/80 bg-white/90 backdrop-blur-md no-print">
      <div className="mx-auto flex max-w-7xl items-center justify-between px-4 py-3.5 sm:px-6 lg:px-8">
        <button
          onClick={() => onNavigate('home')}
          className="flex items-center gap-2.5 text-start focus:outline-none"
        >
          <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-indigo-600 text-white shadow-sm">
            <GraduationCap className="h-5 w-5" />
          </div>
          <div>
            <div className="text-base font-bold leading-tight text-slate-900">{brandName}</div>
            <div className="text-xs font-medium text-indigo-600">
              {lang === 'ar' ? 'بناء الأنظمة باستخدام مهندس البرمجيات الذكي' : 'Build Systems with مهندس البرمجيات الذكي'}
            </div>
          </div>
        </button>

        {view === 'home' && (
          <nav className="hidden items-center gap-6 text-sm font-medium text-slate-600 md:flex">
            <a href="#curriculum" className="hover:text-indigo-600 transition-colors">
              {t('navCurriculum')}
            </a>
            <a href="#case-studies" className="hover:text-indigo-600 transition-colors">
              {t('navProjects')}
            </a>
            <a href="#schedule" className="hover:text-indigo-600 transition-colors">
              {t('navSchedule')}
            </a>
            <a href="#faq" className="hover:text-indigo-600 transition-colors">
              {t('navFaq')}
            </a>
          </nav>
        )}

        <div className="flex items-center gap-2 sm:gap-3">
          <button
            onClick={toggleLang}
            className="inline-flex items-center gap-1.5 rounded-lg border border-slate-200 bg-slate-50 px-3 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-100 transition-colors cursor-pointer"
            title="Switch Language"
          >
            <Globe className="h-3.5 w-3.5 text-indigo-600" />
            <span>{lang === 'en' ? 'العربية' : 'English'}</span>
          </button>

          {user ? (
            <>
              <button
                onClick={() => onNavigate('portal')}
                className={`inline-flex items-center gap-1.5 rounded-lg px-3 py-2 text-xs font-semibold transition-colors cursor-pointer ${
                  view === 'portal'
                    ? 'bg-indigo-600 text-white'
                    : 'border border-slate-200 bg-white text-slate-700 hover:bg-slate-50'
                }`}
              >
                <BookOpen className="h-3.5 w-3.5" />
                <span className="hidden sm:inline">{t('navPortal')}</span>
              </button>
              {user.role === 'admin' && (
                <button
                  onClick={() => onNavigate('admin')}
                  className={`inline-flex items-center gap-1.5 rounded-lg px-3 py-2 text-xs font-semibold transition-colors cursor-pointer ${
                    view === 'admin'
                      ? 'bg-emerald-600 text-white'
                      : 'border border-emerald-200 bg-emerald-50 text-emerald-700 hover:bg-emerald-100'
                  }`}
                >
                  <ShieldCheck className="h-3.5 w-3.5" />
                  <span className="hidden sm:inline">{t('navAdmin')}</span>
                </button>
              )}
              <button
                onClick={() => {
                  logout();
                  onNavigate('home');
                }}
                className="inline-flex items-center gap-1 rounded-lg border border-slate-200 px-2.5 py-2 text-xs font-medium text-slate-600 hover:bg-red-50 hover:text-red-600 transition-colors cursor-pointer"
                title={t('navLogout')}
              >
                <LogOut className="h-3.5 w-3.5" />
              </button>
            </>
          ) : (
            <>
              <button
                onClick={() => onNavigate('login')}
                className="rounded-lg border border-slate-200 px-3 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-50 transition-colors cursor-pointer"
              >
                {t('navLogin')}
              </button>
              <button
                onClick={onOpenEnroll}
                className="rounded-lg bg-indigo-600 px-3.5 py-2 text-xs font-semibold text-white shadow-sm hover:bg-indigo-700 transition-colors cursor-pointer"
              >
                {t('navEnroll')}
              </button>
            </>
          )}
        </div>
      </div>
    </header>
  );
}
