import { useEffect, useState } from 'react';
import { LanguageProvider } from './context/LanguageContext';
import { AuthProvider, useAuth } from './context/AuthContext';
import { apiFetch } from './api/client';
import { CaseStudy, CohortInfo, CurriculumWeek } from './types';
import { Navbar, ViewRoute } from './components/Navbar';
import { Footer } from './components/Footer';
import { EnrollmentModal } from './components/EnrollmentModal';
import { LandingPage } from './pages/LandingPage';
import { LoginPage } from './pages/LoginPage';
import { StudentPortal } from './pages/StudentPortal';
import { AdminPortal } from './pages/AdminPortal';

interface PublicPayload {
  cohort: CohortInfo;
  curriculum: CurriculumWeek[];
  case_studies: CaseStudy[];
}

function AppShell() {
  const { user, loading } = useAuth();
  const [view, setView] = useState<ViewRoute>('home');
  const [enrollOpen, setEnrollOpen] = useState(false);
  const [publicData, setPublicData] = useState<PublicPayload | null>(null);

  const loadPublic = () => {
    apiFetch<PublicPayload>('/api/course/public')
      .then((res) => setPublicData(res))
      .catch(() => {});
  };

  useEffect(() => {
    loadPublic();
  }, []);

  const navigate = (next: ViewRoute) => {
    if ((next === 'portal' || next === 'admin') && !user) {
      setView('login');
      return;
    }
    if (next === 'admin' && user?.role !== 'admin') {
      setView('portal');
      return;
    }
    setView(next);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  return (
    <div className="flex min-h-screen flex-col">
      <Navbar
        view={view}
        onNavigate={navigate}
        onOpenEnroll={() => setEnrollOpen(true)}
        cohort={publicData?.cohort}
      />

      <main className="flex-1">
        {view === 'home' && (
          <LandingPage
            cohort={publicData?.cohort ?? null}
            curriculum={publicData?.curriculum ?? []}
            caseStudies={publicData?.case_studies ?? []}
            onOpenEnroll={() => setEnrollOpen(true)}
          />
        )}
        {view === 'login' && <LoginPage onSuccess={(next) => setView(next)} />}
        {view === 'portal' && !loading && user && <StudentPortal />}
        {view === 'admin' && !loading && user?.role === 'admin' && (
          <AdminPortal onSettingsUpdated={loadPublic} />
        )}
      </main>

      <Footer cohort={publicData?.cohort} />

      <EnrollmentModal
        open={enrollOpen}
        onClose={() => setEnrollOpen(false)}
        onSuccess={loadPublic}
      />
    </div>
  );
}

export default function App() {
  return (
    <LanguageProvider>
      <AuthProvider>
        <AppShell />
      </AuthProvider>
    </LanguageProvider>
  );
}
