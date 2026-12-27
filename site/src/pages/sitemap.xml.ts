import type { APIRoute } from 'astro';
import projectsData from '../data/projects.json';
import type { Project } from '../lib/types';
import { canonicalUrl } from '../lib/seo';

export const GET: APIRoute = () => {
  const projects = (projectsData as Project[]).filter(
    (p) => p.status !== 'coming-soon'
  );

  // Exclude /services (disabled), /404, and coming-soon placeholder pages.
  const urls = [
    canonicalUrl('/'),
    canonicalUrl('/projects/'),
    canonicalUrl('/journey/'),
    ...projects.map((p) => canonicalUrl(`/projects/${p.slug}/`)),
  ];

  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls.map((loc) => `  <url>\n    <loc>${loc}</loc>\n  </url>`).join('\n')}
</urlset>
`;

  return new Response(xml, {
    headers: {
      'Content-Type': 'application/xml; charset=utf-8',
    },
  });
};
