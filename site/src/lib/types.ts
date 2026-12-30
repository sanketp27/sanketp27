export type ProjectCategory = 'personal' | 'social' | 'professional';
export type ProjectStatus = 'live' | 'private' | 'coming-soon';
export type JourneyKind = 'job' | 'hackathon' | 'certification';

export interface ProjectMetric {
  value: string;
  label: string;
}

export interface Project {
  slug: string;
  title: string;
  subtitle: string;
  summary: string;
  category: ProjectCategory;
  status: ProjectStatus;
  featured: boolean;
  year: string;
  role: string;
  image: string;
  wideImage?: string;
  stack: string[];
  metric: ProjectMetric;
  repoUrl?: string;
  liveUrl?: string;
  problem: string;
  approach: string;
  outcomes: string[];
}

export interface JourneyEntry {
  id: string;
  kind: JourneyKind;
  title: string;
  organization: string;
  dateLabel: string;
  sortDate: string; // YYYY-MM for deterministic chronological sorting
  location?: string;
  summary: string;
  credentialId?: string;
  verifyUrl?: string;
  certificatePath?: string;
  highlights: string[];
  relatedProjectSlugs?: string[];
  group?: string;
}

export interface ServiceOffering {
  id: string;
  title: string;
  tagline: string;
  description: string;
  topics: string[];
  durationLabel: string;
  bookingUrl?: string;
}

export interface ServicesConfig {
  enabled: boolean;
  statusNote: string;
  calendarUpdatedAt?: string;
  offerings: ServiceOffering[];
}

export interface SkillItem {
  name: string;
  subtitle?: string;
  badge?: string;
  icon: string;
}

export interface SkillCategory {
  id: string;
  title: string;
  shortDescription: string;
  items: SkillItem[];
}

export interface Profile {
  name: string;
  firstName: string;
  brandMark: string;
  role: string;
  company: string;
  location: string;
  timezone: string;
  timezoneLabel: string;
  availabilityText: string;
  email: string;
  resumePath: string;
  githubUrl: string;
  linkedinUrl: string;
  msLearnUrl: string;
  googleSkillsUrl: string;
  googleDevUrl: string;
  rotatingWords: string[];
  bio: string;
  pillars: {
    title: string;
    description: string;
    tags: string[];
  }[];
  processSteps: {
    index: string;
    title: string;
    description: string;
  }[];
  faqs: {
    question: string;
    answer: string;
  }[];
}
