export type Lang = 'en' | 'ar';

export interface User {
  id: number;
  full_name: string;
  email: string;
  role: 'admin' | 'student';
  preferred_lang: string;
}

export interface CohortInfo {
  brand_en: string;
  brand_ar: string;
  cohort_title_en: string;
  cohort_title_ar: string;
  start_date: string;
  start_date_ar: string;
  schedule_en: string;
  schedule_ar: string;
  price_label: string;
  price_label_ar: string;
  seats_total: number;
  seats_taken?: number;
  seats_left?: number;
  meeting_url?: string;
  whatsapp_contact: string;
}

export interface Slide {
  title_en: string;
  title_ar: string;
  bullets_en: string[];
  bullets_ar: string[];
}

export interface SessionItem {
  id: string;
  number: number;
  duration_min: number;
  title_en: string;
  title_ar: string;
  objectives_en: string[];
  objectives_ar: string[];
  homework_en: string;
  homework_ar: string;
  slides: Slide[];
}

export interface CurriculumWeek {
  week: number;
  title_en: string;
  title_ar: string;
  deliverable_en: string;
  deliverable_ar: string;
  summary_en: string;
  summary_ar: string;
  sessions: SessionItem[];
}

export interface SetupGuide {
  id: string;
  icon: string;
  title_en: string;
  title_ar: string;
  duration_en: string;
  duration_ar: string;
  steps_en: string[];
  steps_ar: string[];
}

export interface PromptItem {
  id: string;
  category_en: string;
  category_ar: string;
  title_en: string;
  title_ar: string;
  prompt_en: string;
  prompt_ar: string;
}

export interface CaseStudy {
  id: string;
  week: number;
  difficulty_en: string;
  difficulty_ar: string;
  title_en: string;
  title_ar: string;
  summary_en: string;
  summary_ar: string;
  tables: string[];
  features_en: string[];
  features_ar: string[];
  prompt_en: string;
  prompt_ar: string;
}

export interface DownloadDoc {
  id: string;
  path: string;
  filename: string;
  title_en: string;
  title_ar: string;
  category: string;
}

export interface Enrollment {
  id: number;
  full_name: string;
  email: string;
  phone?: string;
  country?: string;
  preferred_lang: string;
  experience_level: string;
  goal?: string;
  cohort_name: string;
  status: 'new' | 'contacted' | 'confirmed' | 'paid' | 'archived';
  notes?: string;
  created_at?: string;
}
