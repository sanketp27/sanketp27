import type { ProjectCategory, ProjectStatus } from './types';

export const PROJECT_CATEGORY_SHORT: Record<ProjectCategory, string> = {
  personal: 'Personal',
  social: 'Social',
  professional: 'Professional',
};

export const PROJECT_CATEGORY_LONG: Record<ProjectCategory, string> = {
  personal: 'Personal Project',
  social: 'Social Project',
  professional: 'Professional Delivery',
};

export const PROJECT_STATUS_META: Partial<
  Record<ProjectStatus, { pill: string; detailPill: string; className: string }>
> = {
  'coming-soon': {
    pill: 'Coming Soon',
    detailPill: 'Details Coming Soon',
    className: 'bg-black/80 text-accent-tint',
  },
  private: {
    pill: 'Private',
    detailPill: 'Private Project',
    className: 'bg-accent-ink/85 text-white',
  },
};
