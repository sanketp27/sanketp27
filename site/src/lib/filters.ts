import type { JourneyEntry, JourneyKind, Project, ProjectCategory } from './types';

export function filterProjects(
  projects: Project[],
  category: ProjectCategory | 'all'
): Project[] {
  if (category === 'all') return projects;
  return projects.filter((project) => project.category === category);
}

export function sortJourneyChronological(entries: JourneyEntry[]): JourneyEntry[] {
  return [...entries].sort((a, b) => a.sortDate.localeCompare(b.sortDate));
}

export function filterJourney(
  entries: JourneyEntry[],
  kind: JourneyKind | 'all'
): JourneyEntry[] {
  if (kind === 'all') return entries;
  return entries.filter((entry) => entry.kind === kind);
}
