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
  Record<ProjectStatus, { pill: string; detailPill: string; className: string; showOnCard?: boolean }>
> = {
  'coming-soon': {
    pill: 'Coming Soon',
    detailPill: 'Details Coming Soon',
    className: 'bg-[#0b0916] text-[#e0e3ff]',
    // Card artwork already renders a subtle COMING SOON pill; avoid duplicating it
    showOnCard: false,
  },
  private: {
    pill: 'Private',
    detailPill: 'Private Project',
    className: 'bg-[#241b4b] text-white',
    showOnCard: true,
  },
};
