import { describe, it, expect } from 'vitest';
import projectsData from '../src/data/projects.json';
import journeyData from '../src/data/journey.json';
import services from '../src/data/services.json';
import skillsData from '../src/data/skills.json';
import type { JourneyEntry, Project, SkillCategory } from '../src/lib/types';
import { filterProjects, filterJourney, sortJourneyChronological } from '../src/lib/filters';

const projects = projectsData as Project[];
const journey = journeyData as JourneyEntry[];
const skills = skillsData as SkillCategory[];

describe('portfolio data & filters', () => {
  it('contains personal projects and live professional deliveries', () => {
    const slugs = projects.map((p) => p.slug);
    expect(slugs).toEqual(
      expect.arrayContaining([
        'nischay',
        'fillwise',
        'aiden',
        'automations',
        'cbir',
        'inferlab',
        'sitevoice',
        'tarmic-pharma',
        'medlog',
      ])
    );
    const tarmic = projects.find((p) => p.slug === 'tarmic-pharma');
    const medlog = projects.find((p) => p.slug === 'medlog');
    expect(tarmic?.category).toBe('professional');
    expect(tarmic?.status).toBe('live');
    expect(medlog?.category).toBe('professional');
    expect(medlog?.status).toBe('live');
  });

  it('filters projects by category and returns empty array for social until added', () => {
    expect(filterProjects(projects, 'all').length).toBe(projects.length);
    expect(filterProjects(projects, 'personal').length).toBeGreaterThanOrEqual(5);
    expect(filterProjects(projects, 'professional').length).toBe(2);
    expect(filterProjects(projects, 'social')).toEqual([]);
  });

  it('sorts and filters journey entries chronologically across job, hackathon, and certification', () => {
    const sorted = sortJourneyChronological(journey);
    expect(sorted[0].sortDate <= sorted[sorted.length - 1].sortDate).toBe(true);
    expect(filterJourney(sorted, 'job').length).toBeGreaterThanOrEqual(1);
    expect(filterJourney(sorted, 'hackathon').length).toBeGreaterThanOrEqual(1);
    expect(filterJourney(sorted, 'certification').length).toBeGreaterThanOrEqual(6);
  });

  it('pre-models Phase 2 consultation services behind enabled flag', () => {
    expect(services.enabled).toBe(false);
    expect(services.offerings.map((o) => o.title)).toEqual([
      'Project Consultation',
      'AI Consultation',
      'AI Adoption Consultation',
    ]);
  });

  it('contains all 6 grouped skill categories covering all 71 resume skills', () => {
    expect(skills.length).toBe(6);
    expect(skills.map((c) => c.title)).toEqual([
      'LLM & GenAI',
      'ML & NLP',
      'Data & Vector DBs',
      'Engineering & Web',
      'AI Ops / LLM Ops',
      'Cloud & Tools',
    ]);
    for (const category of skills) {
      expect(category.items.length).toBeGreaterThan(0);
    }
    const total = skills.reduce((sum, c) => sum + c.items.length, 0);
    expect(total).toBe(71);
  });
});
