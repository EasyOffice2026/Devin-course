import { useState, useEffect } from 'react';
import { ChevronLeft, ChevronRight, Printer, X, CheckCircle } from 'lucide-react';
import { SessionItem } from '../types';
import { useLang } from '../context/LanguageContext';

interface SlideViewerProps {
  session: SessionItem | null;
  onClose: () => void;
}

export function SlideViewer({ session, onClose }: SlideViewerProps) {
  const { lang, isRtl, t } = useLang();
  const [idx, setIdx] = useState(0);

  useEffect(() => {
    setIdx(0);
  }, [session?.id]);

  useEffect(() => {
    if (!session) return;
    document.body.classList.add('printing-slides');
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onClose();
      if (e.key === 'ArrowRight') {
        setIdx((i) => (isRtl ? Math.max(0, i - 1) : Math.min(session.slides.length - 1, i + 1)));
      }
      if (e.key === 'ArrowLeft') {
        setIdx((i) => (isRtl ? Math.min(session.slides.length - 1, i + 1) : Math.max(0, i - 1)));
      }
    };
    window.addEventListener('keydown', onKey);
    return () => {
      document.body.classList.remove('printing-slides');
      window.removeEventListener('keydown', onKey);
    };
  }, [session, isRtl, onClose]);

  if (!session) return null;

  const slide = session.slides[idx] || session.slides[0];
  const bullets = lang === 'ar' ? slide.bullets_ar : slide.bullets_en;

  return (
    <div className="fixed inset-0 z-50 flex flex-col overflow-y-auto bg-slate-950/90 p-4 sm:p-8 backdrop-blur-sm">
      <div className="mx-auto flex w-full max-w-5xl shrink-0 items-center justify-between text-white mb-4 no-print">
        <div className="text-sm font-medium text-slate-300">
          {t('sessionLabel')} {session.number}:{' '}
          <span className="font-bold text-white">
            {lang === 'ar' ? session.title_ar : session.title_en}
          </span>
        </div>
        <div className="flex items-center gap-2">
          <button
            onClick={() => window.print()}
            className="inline-flex items-center gap-1.5 rounded-lg bg-white/10 px-3 py-1.5 text-xs font-semibold hover:bg-white/20 cursor-pointer"
          >
            <Printer className="h-4 w-4" />
            {t('slidePrint')}
          </button>
          <button
            onClick={onClose}
            className="rounded-lg bg-white/10 p-1.5 hover:bg-white/20 cursor-pointer"
            aria-label="Close slides"
          >
            <X className="h-5 w-5" />
          </button>
        </div>
      </div>

      <div className="slide-print-root mx-auto flex flex-1 min-h-0 w-full max-w-5xl flex-col justify-between rounded-3xl bg-gradient-to-br from-indigo-950 via-slate-900 to-slate-900 p-6 sm:p-14 text-white shadow-2xl border border-indigo-500/20">
        <div className="overflow-y-auto min-h-0">
          <div className="inline-flex items-center rounded-full bg-indigo-500/20 px-3.5 py-1 text-xs font-semibold text-indigo-300 border border-indigo-400/30">
            {t('sessionLabel')} {session.number} · {idx + 1} / {session.slides.length}
          </div>
          <h2 className="mt-6 text-2xl sm:text-4xl font-extrabold leading-tight tracking-tight">
            {lang === 'ar' ? slide.title_ar : slide.title_en}
          </h2>
          <ul className="mt-8 space-y-5">
            {bullets.map((b, i) => (
              <li key={i} className="flex items-start gap-3.5 text-base sm:text-xl text-slate-200 leading-relaxed">
                <CheckCircle className="mt-1 h-6 w-6 shrink-0 text-emerald-400" />
                <span>{b}</span>
              </li>
            ))}
          </ul>
        </div>

        <div className="mt-10 flex items-center justify-between border-t border-white/10 pt-5 no-print">
          <button
            disabled={idx === 0}
            onClick={() => setIdx((i) => Math.max(0, i - 1))}
            className="inline-flex items-center gap-1.5 rounded-xl bg-white/10 px-4 py-2 text-sm font-semibold hover:bg-white/20 disabled:opacity-30 cursor-pointer"
          >
            {isRtl ? <ChevronRight className="h-4 w-4" /> : <ChevronLeft className="h-4 w-4" />}
            {t('slidePrev')}
          </button>

          <div className="flex gap-1.5">
            {session.slides.map((_, i) => (
              <button
                key={i}
                onClick={() => setIdx(i)}
                className={`h-2 rounded-full transition-all cursor-pointer ${
                  i === idx ? 'w-8 bg-indigo-400' : 'w-2 bg-white/25'
                }`}
              />
            ))}
          </div>

          <button
            disabled={idx === session.slides.length - 1}
            onClick={() => setIdx((i) => Math.min(session.slides.length - 1, i + 1))}
            className="inline-flex items-center gap-1.5 rounded-xl bg-indigo-600 px-4 py-2 text-sm font-semibold hover:bg-indigo-500 disabled:opacity-30 cursor-pointer"
          >
            {t('slideNext')}
            {isRtl ? <ChevronLeft className="h-4 w-4" /> : <ChevronRight className="h-4 w-4" />}
          </button>
        </div>
      </div>
    </div>
  );
}
