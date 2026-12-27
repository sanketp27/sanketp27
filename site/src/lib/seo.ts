export const CANONICAL_ORIGIN = 'https://sanketpatil.pages.dev';

/**
 * Build an absolute canonical URL on the primary production origin,
 * independent of SITE_URL / SITE_BASE (so GitHub Pages builds also
 * point canonical, OG, sitemap, and JSON-LD to sanketpatil.pages.dev).
 */
export function canonicalUrl(pathname: string): string {
  const clean = pathname.startsWith('/') ? pathname : `/${pathname}`;
  const withTrailing =
    clean === '/' || clean.endsWith('/') || /\.[a-z0-9]+$/i.test(clean)
      ? clean
      : `${clean}/`;
  return `${CANONICAL_ORIGIN}${withTrailing}`;
}
