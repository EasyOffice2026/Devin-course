import React, { useEffect, useState } from 'react';
import { Download, Save, Search, Trash2, Users, Settings } from 'lucide-react';
import { useLang } from '../context/LanguageContext';
import { useAuth } from '../context/AuthContext';
import { apiFetch } from '../api/client';
import { CohortInfo, Enrollment } from '../types';

interface Summary {
  total: number;
  new: number;
  contacted: number;
  confirmed: number;
  paid: number;
}

export function AdminPortal({ onSettingsUpdated }: { onSettingsUpdated: () => void }) {
  const { t } = useLang();
  const { token } = useAuth();
  const [tab, setTab] = useState<'enrollments' | 'settings'>('enrollments');
  const [enrollments, setEnrollments] = useState<Enrollment[]>([]);
  const [summary, setSummary] = useState<Summary>({ total: 0, new: 0, contacted: 0, confirmed: 0, paid: 0 });
  const [statusFilter, setStatusFilter] = useState('all');
  const [search, setSearch] = useState('');
  const [cohortForm, setCohortForm] = useState<CohortInfo | null>(null);
  const [savedMsg, setSavedMsg] = useState('');
  const [saveError, setSaveError] = useState('');

  const loadEnrollments = async () => {
    if (!token) return;
    const params = new URLSearchParams();
    if (statusFilter !== 'all') params.set('status', statusFilter);
    if (search.trim()) params.set('search', search.trim());
    const res = await apiFetch<{ summary: Summary; enrollments: Enrollment[] }>(
      `/api/admin/enrollments?${params.toString()}`,
      { token }
    );
    setSummary(res.summary);
    setEnrollments(res.enrollments);
  };

  const loadSettings = async () => {
    if (!token) return;
    const res = await apiFetch<CohortInfo>('/api/admin/cohort-settings', { token });
    setCohortForm(res);
  };

  useEffect(() => {
    loadEnrollments();
  }, [token, statusFilter]);

  useEffect(() => {
    loadSettings();
  }, [token]);

  const updateStatus = async (id: number, status: Enrollment['status']) => {
    if (!token) return;
    await apiFetch(`/api/admin/enrollments/${id}`, {
      method: 'PATCH',
      token,
      body: JSON.stringify({ status }),
    });
    loadEnrollments();
    onSettingsUpdated();
  };

  const removeEnrollment = async (id: number) => {
    if (!token) return;
    await apiFetch(`/api/admin/enrollments/${id}`, { method: 'DELETE', token });
    loadEnrollments();
    onSettingsUpdated();
  };

  const exportCsv = async () => {
    if (!token) return;
    const res = await fetch('/api/admin/enrollments/export.csv', {
      headers: { Authorization: `Bearer ${token}` },
    });
    if (!res.ok) return;
    const blob = await res.blob();
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'cohort-enrollments.csv';
    a.click();
    URL.revokeObjectURL(url);
  };

  const saveCohort = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!token || !cohortForm) return;
    setSaveError('');
    try {
      await apiFetch('/api/admin/cohort-settings', {
        method: 'PUT',
        token,
        body: JSON.stringify(cohortForm),
      });
      setSavedMsg(t('savedSuccess'));
      onSettingsUpdated();
      setTimeout(() => setSavedMsg(''), 2500);
    } catch (err) {
      setSaveError(err instanceof Error ? err.message : 'Failed to save settings');
    }
  };

  return (
    <div className="mx-auto max-w-7xl px-4 py-8 sm:px-6 lg:px-8">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <h1 className="text-2xl font-extrabold text-slate-900">{t('adminTitle')}</h1>
        <div className="flex gap-2">
          <button
            onClick={() => setTab('enrollments')}
            className={`inline-flex items-center gap-2 rounded-xl px-4 py-2 text-sm font-semibold cursor-pointer ${
              tab === 'enrollments'
                ? 'bg-indigo-600 text-white'
                : 'bg-white border border-slate-200 text-slate-700'
            }`}
          >
            <Users className="h-4 w-4" />
            {t('adminTabEnrollments')} ({summary.total})
          </button>
          <button
            onClick={() => setTab('settings')}
            className={`inline-flex items-center gap-2 rounded-xl px-4 py-2 text-sm font-semibold cursor-pointer ${
              tab === 'settings'
                ? 'bg-indigo-600 text-white'
                : 'bg-white border border-slate-200 text-slate-700'
            }`}
          >
            <Settings className="h-4 w-4" />
            {t('adminTabSettings')}
          </button>
        </div>
      </div>

      {tab === 'enrollments' && (
        <div className="mt-6 space-y-6">
          {/* Summary cards */}
          <div className="grid grid-cols-2 gap-4 sm:grid-cols-5">
            {[
              { label: t('statusAll'), val: summary.total, cls: 'text-slate-900' },
              { label: t('statusNew'), val: summary.new, cls: 'text-blue-700' },
              { label: t('statusContacted'), val: summary.contacted, cls: 'text-amber-700' },
              { label: t('statusConfirmed'), val: summary.confirmed, cls: 'text-indigo-700' },
              { label: t('statusPaid'), val: summary.paid, cls: 'text-emerald-700' },
            ].map((c, idx) => (
              <div key={idx} className="rounded-2xl border border-slate-200 bg-white p-4 shadow-sm">
                <div className="text-xs font-semibold text-slate-500">{c.label}</div>
                <div className={`mt-1 text-2xl font-extrabold ${c.cls}`}>{c.val}</div>
              </div>
            ))}
          </div>

          {/* Filter bar */}
          <div className="flex flex-wrap items-center justify-between gap-3 rounded-2xl border border-slate-200 bg-white p-4">
            <div className="flex flex-wrap items-center gap-2 flex-1">
              <div className="relative flex-1 min-w-[220px]">
                <Search className="pointer-events-none absolute top-2.5 start-3 h-4 w-4 text-slate-400" />
                <input
                  value={search}
                  onChange={(e) => setSearch(e.target.value)}
                  onKeyDown={(e) => e.key === 'Enter' && loadEnrollments()}
                  placeholder={t('searchPlaceholder')}
                  className="w-full rounded-xl border border-slate-300 ps-9 pe-3 py-2 text-sm focus:border-indigo-500 focus:outline-none"
                />
              </div>
              <select
                value={statusFilter}
                onChange={(e) => setStatusFilter(e.target.value)}
                className="rounded-xl border border-slate-300 bg-white px-3 py-2 text-sm"
              >
                <option value="all">{t('statusAll')}</option>
                <option value="new">{t('statusNew')}</option>
                <option value="contacted">{t('statusContacted')}</option>
                <option value="confirmed">{t('statusConfirmed')}</option>
                <option value="paid">{t('statusPaid')}</option>
                <option value="archived">{t('statusArchived')}</option>
              </select>
              <button
                onClick={loadEnrollments}
                className="rounded-xl bg-slate-900 px-4 py-2 text-sm font-semibold text-white hover:bg-slate-800 cursor-pointer"
              >
                Filter
              </button>
            </div>
            <button
              onClick={exportCsv}
              className="inline-flex items-center gap-1.5 rounded-xl bg-emerald-600 px-4 py-2 text-sm font-semibold text-white hover:bg-emerald-700 cursor-pointer"
            >
              <Download className="h-4 w-4" />
              {t('exportCsv')}
            </button>
          </div>

          {/* Table */}
          <div className="overflow-x-auto rounded-2xl border border-slate-200 bg-white shadow-sm">
            <table className="w-full text-start text-sm">
              <thead className="border-b border-slate-200 bg-slate-50 text-xs font-bold uppercase text-slate-500">
                <tr>
                  <th className="px-4 py-3 text-start">{t('fieldName')}</th>
                  <th className="px-4 py-3 text-start">{t('fieldEmail')} / {t('fieldPhone')}</th>
                  <th className="px-4 py-3 text-start">{t('fieldCountry')}</th>
                  <th className="px-4 py-3 text-start">{t('fieldGoal')}</th>
                  <th className="px-4 py-3 text-start">Status</th>
                  <th className="px-4 py-3 text-end">Action</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100">
                {enrollments.map((row) => (
                  <tr key={row.id} className="hover:bg-slate-50/70">
                    <td className="px-4 py-3.5 font-semibold text-slate-900">{row.full_name}</td>
                    <td className="px-4 py-3.5">
                      <div className="text-slate-800">{row.email}</div>
                      {row.phone && <div className="text-xs text-slate-500">{row.phone}</div>}
                    </td>
                    <td className="px-4 py-3.5 text-slate-600">
                      {row.country || '—'} ({row.preferred_lang.toUpperCase()})
                    </td>
                    <td className="px-4 py-3.5 max-w-xs text-xs text-slate-600">
                      {row.goal || '—'}
                    </td>
                    <td className="px-4 py-3.5">
                      <select
                        value={row.status}
                        onChange={(e) =>
                          updateStatus(row.id, e.target.value as Enrollment['status'])
                        }
                        className="rounded-lg border border-slate-300 bg-white px-2.5 py-1 text-xs font-semibold"
                      >
                        <option value="new">{t('statusNew')}</option>
                        <option value="contacted">{t('statusContacted')}</option>
                        <option value="confirmed">{t('statusConfirmed')}</option>
                        <option value="paid">{t('statusPaid')}</option>
                        <option value="archived">{t('statusArchived')}</option>
                      </select>
                    </td>
                    <td className="px-4 py-3.5 text-end">
                      <button
                        onClick={() => removeEnrollment(row.id)}
                        className="rounded-lg p-1.5 text-slate-400 hover:bg-red-50 hover:text-red-600 cursor-pointer"
                        title="Delete"
                      >
                        <Trash2 className="h-4 w-4" />
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {tab === 'settings' && cohortForm && (
        <form
          onSubmit={saveCohort}
          className="mt-6 rounded-2xl border border-slate-200 bg-white p-6 shadow-sm space-y-5"
        >
          <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
            {(
              [
                ['brand_en', 'Academy / Brand Name (EN)'],
                ['brand_ar', 'اسم الأكاديمية / العلامة (AR)'],
                ['cohort_title_en', 'Cohort Title (EN)'],
                ['cohort_title_ar', 'عنوان الدفعة (AR)'],
                ['start_date', 'Start Date (EN)'],
                ['start_date_ar', 'تاريخ البداية (AR)'],
                ['schedule_en', 'Live Schedule (EN)'],
                ['schedule_ar', 'مواعيد الجلسات (AR)'],
                ['price_label', 'Price Label (EN)'],
                ['price_label_ar', 'السعر (AR)'],
                ['meeting_url', 'Zoom / Google Meet Live Link'],
                ['whatsapp_contact', 'WhatsApp Contact'],
              ] as const
            ).map(([key, label]) => (
              <div key={key}>
                <label className="block text-xs font-semibold text-slate-700 mb-1">{label}</label>
                <input
                  value={(cohortForm[key] as string) || ''}
                  maxLength={key === 'cohort_title_en' || key === 'cohort_title_ar' ? 160 : undefined}
                  onChange={(e) => setCohortForm({ ...cohortForm, [key]: e.target.value })}
                  className="w-full rounded-xl border border-slate-300 px-3.5 py-2 text-sm focus:border-indigo-500 focus:outline-none"
                />
              </div>
            ))}
            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">Total Seats</label>
              <input
                type="number"
                min={1}
                value={cohortForm.seats_total}
                onChange={(e) =>
                  setCohortForm({ ...cohortForm, seats_total: Number(e.target.value) })
                }
                className="w-full rounded-xl border border-slate-300 px-3.5 py-2 text-sm"
              />
            </div>
          </div>

          <div className="flex items-center gap-4">
            <button
              type="submit"
              className="inline-flex items-center gap-2 rounded-xl bg-indigo-600 px-6 py-2.5 text-sm font-bold text-white hover:bg-indigo-700 cursor-pointer"
            >
              <Save className="h-4 w-4" />
              {t('saveSettings')}
            </button>
            {savedMsg && <span className="text-sm font-semibold text-emerald-600">{savedMsg}</span>}
            {saveError && <span className="text-sm font-semibold text-red-600">{saveError}</span>}
          </div>
        </form>
      )}
    </div>
  );
}
