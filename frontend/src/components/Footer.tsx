import { useLang } from '../context/LanguageContext';
import { CohortInfo } from '../types';

export function Footer({ cohort }: { cohort?: CohortInfo | null }) {
  const { lang } = useLang();
  const brand =
    lang === 'ar'
      ? cohort?.brand_ar || 'أكاديمية نيكسيرا للذكاء الاصطناعي'
      : cohort?.brand_en || 'Nexera AI Academy';

  return (
    <footer className="border-t border-slate-200 bg-white py-10 no-print">
      <div className="mx-auto flex max-w-7xl flex-col items-center justify-between gap-4 px-4 text-sm text-slate-500 sm:flex-row sm:px-6 lg:px-8">
        <div className="font-semibold text-slate-800">{brand}</div>
        <div>
          {lang === 'ar'
            ? 'دورة بناء الأنظمة الحقيقية باستخدام مهندس البرمجيات الذكي — مصمّمة لغير المبرمجين'
            : 'Build Real Business Systems with AI Software Engineer — Designed for Non-Coders'}
        </div>
        <div className="text-xs text-slate-400">© {new Date().getFullYear()} {brand}</div>
      </div>
    </footer>
  );
}
