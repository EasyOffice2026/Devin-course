import React, { useState } from 'react';
import { Lock, UserCheck, ShieldCheck } from 'lucide-react';
import { useLang } from '../context/LanguageContext';
import { useAuth } from '../context/AuthContext';
import { ViewRoute } from '../components/Navbar';

interface LoginPageProps {
  onSuccess: (nextView: ViewRoute) => void;
}

export function LoginPage({ onSuccess }: LoginPageProps) {
  const { t } = useLang();
  const { login } = useAuth();
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setLoading(true);
    try {
      const user = await login(email, password);
      onSuccess(user.role === 'admin' ? 'admin' : 'portal');
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Login failed');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex min-h-[75vh] items-center justify-center px-4 py-14">
      <div className="w-full max-w-md rounded-3xl border border-slate-200 bg-white p-8 shadow-xl">
        <div className="mx-auto mb-4 flex h-12 w-12 items-center justify-center rounded-2xl bg-indigo-100 text-indigo-600">
          <Lock className="h-6 w-6" />
        </div>
        <h1 className="text-center text-2xl font-extrabold text-slate-900">{t('loginTitle')}</h1>
        <p className="mt-2 text-center text-sm text-slate-500">{t('loginSubtitle')}</p>

        {error && (
          <div className="mt-4 rounded-xl bg-red-50 border border-red-200 px-3.5 py-2.5 text-sm text-red-700">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} className="mt-6 space-y-4">
          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1">
              {t('fieldEmail')}
            </label>
            <input
              required
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="w-full rounded-xl border border-slate-300 px-3.5 py-2.5 text-sm focus:border-indigo-500 focus:outline-none focus:ring-2 focus:ring-indigo-100"
            />
          </div>
          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1">
              {t('fieldPassword')}
            </label>
            <input
              required
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              className="w-full rounded-xl border border-slate-300 px-3.5 py-2.5 text-sm focus:border-indigo-500 focus:outline-none focus:ring-2 focus:ring-indigo-100"
            />
          </div>
          <button
            type="submit"
            disabled={loading}
            className="w-full rounded-xl bg-indigo-600 py-3 text-sm font-bold text-white shadow-sm hover:bg-indigo-700 disabled:opacity-60 cursor-pointer"
          >
            {loading ? '...' : t('btnSignIn')}
          </button>
        </form>

        <div className="mt-6 border-t border-slate-200 pt-5">
          <div className="text-xs font-semibold text-slate-500 text-center mb-3">
            {t('demoAccountsTitle')}
          </div>
          <div className="grid grid-cols-2 gap-2.5">
            <button
              type="button"
              onClick={() => {
                setEmail('student@nexera.academy');
                setPassword('Student@2026!');
              }}
              className="flex items-center justify-center gap-1.5 rounded-xl border border-indigo-200 bg-indigo-50 px-3 py-2 text-xs font-semibold text-indigo-700 hover:bg-indigo-100 cursor-pointer"
            >
              <UserCheck className="h-3.5 w-3.5" />
              {t('demoStudent')}
            </button>
            <button
              type="button"
              onClick={() => {
                setEmail('admin@nexera.academy');
                setPassword('Admin@2026!');
              }}
              className="flex items-center justify-center gap-1.5 rounded-xl border border-emerald-200 bg-emerald-50 px-3 py-2 text-xs font-semibold text-emerald-700 hover:bg-emerald-100 cursor-pointer"
            >
              <ShieldCheck className="h-3.5 w-3.5" />
              {t('demoAdmin')}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
