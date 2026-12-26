# Portfolio Website Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build Sanket Patil's Astro + Tailwind CSS + Motion portfolio website inside `site/` reproducing Fudali Studio's visual design, Lenis smooth scrolling, sticky scroll-linked animations, generated project showcase images matching reference dimensions, a dedicated `/journey` timeline page, and GitHub Pages deployment.

**Architecture:** Multi-page static Astro site living in `site/` (leaving root `README.md`, `assets/`, and `.github/workflows/activity.yml` untouched). All content lives in typed JSON files under `site/src/data/` so Phase 2 consultation offerings and Google Calendar links can be updated via GitHub Actions without touching components. Fudali Studio's scroll feel is reproduced with `lenis` + `cubic-bezier(0.44, 0, 0, 1)` entrance tweens + spring presets + `position: sticky` full-viewport showcase bands driven by scroll progress.

**Tech Stack:** Astro 5, Tailwind CSS, TypeScript, Lenis (`lenis`), Vitest (data/helper tests), Node.js 20+, GitHub Pages (`actions/deploy-pages`).

**Spec:** [2026-12-26-portfolio-website-design.md](file:///Users/prime/Documents/Projects/sanketp27/docs/superpowers/specs/2026-12-26-portfolio-website-design.md)

## Global Constraints

- Portfolio lives strictly inside `site/`; never modify root `README.md`, `assets/`, `scripts/`, or `.github/workflows/activity.yml`.
- Hosting target is **GitHub Pages** (`base: '/sanketp27'` in `astro.config.mjs`, configurable via env var `SITE_BASE` for future custom domains).
- Exact Fudali Studio color tokens: `--accent-soft: #9188ec`, `--accent-bright: #8481f8`, `--accent-primary: #7163f1`, `--accent-deep: #4d3dd9`, `--accent-royal: #3c30a3`, `--accent-ink: #241b4b`, `--accent-tint: #e0e3ff`, `--bg-light: #ffffff`, `--bg-dark: #000000`, `--surface-dark: #18181b`, `--border-subtle: #d1d3dd`, `--text-muted: #85838e`, `--text-silver: #bbbac0`, `--status-live: #12e110`, `--status-mint: #72e3a1`.
- Typography: `--font-display` defaults to `'Plus Jakarta Sans', 'Space Grotesk', sans-serif` (drop-in slot for licensed `Nohemi`); `--font-body` uses `'Mona Sans', 'Inter', system-ui, sans-serif`.
- Scroll/motion parity: Lenis smooth scrolling (auto-disabled under `prefers-reduced-motion: reduce`), nav slide-in (`y: -80 -> 0`, spring `0.5s`, bounce `0.2`), hero copy rise (`y: 30 -> 0`, spring `1.0s`, bounce `0.2`), flanking columns (`perspective(1200px)`, `x: ±126 -> 0`, `cubic-bezier(0.44, 0, 0, 1)`, `0.8s`, delays `0.5s`/`0.6s`), sticky floating nav (`top: 6px`), pinned `100vh` scroll-linked bands, and live `GMT+5:30` footer clock.
- Project card image dimensions must match the Fudali Studio reference PNGs: **585 × 780** (`3:4` portrait, exported at `585×780` or crisp `2x` `1170×1560`) for case-study cards, **672 × 431** (`1.56` wide) for featured hero/detail banners, and **300 × 400** / **160 × 160** for avatar/profile slots.
- Do not fabricate details for `tarmic-pharma` or `medlog`; mark them clearly as `status: "coming-soon"` placeholders.

## Review Focus

- **GitHub Pages base-path asset loading:** All internal links, CSS assets, and generated project images must resolve cleanly under `/sanketp27/` as well as `/` when `SITE_BASE=""` (no hardcoded root-relative `/images/...` that 404 on Pages).
- **Reduced motion (`prefers-reduced-motion: reduce`):** Lenis smooth scroll and scroll-linked parallax/sticky transforms must gracefully disable so users never get trapped in invisible `opacity: 0.001` elements.
- **Category & Journey filter empty states:** Filtering `/projects` by `Social` (initially empty or minimal) and `/journey` by `Jobs` / `Hackathons` / `Certifications` must render a clean message and keep URL/state consistent without layout collapse.
- **Missing/placeholder project details:** `tarmic-pharma` and `medlog` detail pages (`/projects/tarmic-pharma`, `/projects/medlog`) must render polished `"Details Coming Soon"` states without broken GitHub links or blank metric cards.
- **Image aspect-ratio lock & dimensions:** Every generated project card image must strictly match the reference `585 × 780` (ratio `0.75`) or `672 × 431` (ratio `1.56`) dimensions so sticky/parallax grids align identically to Fudali Studio with zero layout shift (CLS).

---

### Task 1: Scaffold Astro Project, Design Tokens & Vitest Setup

**Files:**
- Create: `site/package.json`
- Create: `site/astro.config.mjs`
- Create: `site/tsconfig.json`
- Create: `site/src/styles/tokens.css`
- Create: `site/src/styles/global.css`
- Create: `site/src/lib/paths.ts`
- Test: `site/tests/paths.test.ts`

**Interfaces:**
- Produces:
  - `withBase(path: string, base?: string): string` — prepends configured Astro `BASE_URL` safely without double slashes.
  - CSS custom properties in `tokens.css` matching all Fudali Studio palette, font, radius, and easing tokens (`--ease-fudali: cubic-bezier(0.44, 0, 0, 1)`).

- [ ] **Step 1: Initialize `site/` with Astro, Tailwind CSS v4 (or `@astrojs/tailwind`), `lenis`, and `vitest`**

Create `site/package.json`, `site/astro.config.mjs` (configured with `site: 'https://sanketp27.github.io'` and `base: process.env.SITE_BASE ?? '/sanketp27'`), and `site/tsconfig.json`. Install dependencies inside `site/`.

- [ ] **Step 2: Write failing test for `withBase`**

```ts
// site/tests/paths.test.ts
import { describe, it, expect } from 'vitest';
import { withBase } from '../src/lib/paths';

describe('withBase', () => {
  it('prefixes root-relative paths with GitHub Pages base', () => {
    expect(withBase('/journey', '/sanketp27/')).toBe('/sanketp27/journey');
    expect(withBase('images/projects/nischay.png', '/sanketp27')).toBe('/sanketp27/images/projects/nischay.png');
  });

  it('handles empty or root base without double slashes', () => {
    expect(withBase('/projects', '/')).toBe('/projects');
    expect(withBase('/projects/', '')).toBe('/projects/');
  });

  it('leaves external URLs untouched', () => {
    expect(withBase('https://github.com/sanketp27', '/sanketp27/')).toBe('https://github.com/sanketp27');
  });
});
```

- [ ] **Step 3: Run test to verify it fails**

Run: `cd site && npx vitest run tests/paths.test.ts`
Expected: FAIL (`Cannot find module '../src/lib/paths'`)

- [ ] **Step 4: Implement `withBase`, `tokens.css`, and `global.css`**

Implement `withBase(path: string, base?: string): string` in `site/src/lib/paths.ts`. Add Fudali Studio's exact CSS variables, font slots, Lenis base classes (`html.lenis`, `.lenis.lenis-smooth`, `.lenis.lenis-stopped`), and reduced-motion fallbacks in `site/src/styles/tokens.css` and `site/src/styles/global.css`.

- [ ] **Step 5: Run test to verify it passes**

Run: `cd site && npx vitest run tests/paths.test.ts`
Expected: PASS (3/3)

- [ ] **Step 6: Commit**

```bash
git add site/package.json site/package-lock.json site/astro.config.mjs site/tsconfig.json site/src/styles site/src/lib/paths.ts site/tests/paths.test.ts
git commit -m "feat(site): scaffold Astro app with Fudali design tokens"
```

---

### Task 2: Typed Data Layer (Profile, Projects, Journey, Services)

**Files:**
- Create: `site/src/lib/types.ts`
- Create: `site/src/lib/filters.ts`
- Create: `site/src/data/profile.json`
- Create: `site/src/data/projects.json`
- Create: `site/src/data/journey.json`
- Create: `site/src/data/services.json`
- Test: `site/tests/data.test.ts`

**Interfaces:**
- Produces:
  - Types: `ProjectCategory = 'personal' | 'social' | 'professional'`, `JourneyKind = 'job' | 'hackathon' | 'certification'`, `Project`, `JourneyEntry`, `ServiceOffering`, `Profile`.
  - `filterProjects(projects: Project[], category: ProjectCategory | 'all'): Project[]`
  - `filterJourney(entries: JourneyEntry[], kind: JourneyKind | 'all'): JourneyEntry[]`
  - `sortJourneyChronological(entries: JourneyEntry[]): JourneyEntry[]` (newest first by `sortDate`).

- [ ] **Step 1: Write failing tests validating filters, sorting, and required JSON entries**

```ts
// site/tests/data.test.ts
import { describe, it, expect } from 'vitest';
import projects from '../src/data/projects.json';
import journey from '../src/data/journey.json';
import services from '../src/data/services.json';
import { filterProjects, filterJourney, sortJourneyChronological } from '../src/lib/filters';

describe('portfolio data & filters', () => {
  it('contains personal projects and coming-soon professional placeholders', () => {
    const slugs = projects.map((p) => p.slug);
    expect(slugs).toEqual(
      expect.arrayContaining(['nischay', 'fillwise', 'aiden', 'data-quality-monitor', 'cbir', 'tarmic-pharma', 'medlog'])
    );
    const tarmic = projects.find((p) => p.slug === 'tarmic-pharma');
    const medlog = projects.find((p) => p.slug === 'medlog');
    expect(tarmic?.category).toBe('professional');
    expect(tarmic?.status).toBe('coming-soon');
    expect(medlog?.category).toBe('professional');
    expect(medlog?.status).toBe('coming-soon');
  });

  it('filters projects by category and returns empty array for social until added', () => {
    expect(filterProjects(projects as any, 'all').length).toBe(projects.length);
    expect(filterProjects(projects as any, 'personal').length).toBeGreaterThanOrEqual(5);
    expect(filterProjects(projects as any, 'professional').length).toBe(2);
    expect(filterProjects(projects as any, 'social')).toBeInstanceOf(Array);
  });

  it('sorts and filters journey entries across job, hackathon, and certification', () => {
    const sorted = sortJourneyChronological(journey as any);
    expect(sorted[0].sortDate >= sorted[sorted.length - 1].sortDate).toBe(true);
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
});
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd site && npx vitest run tests/data.test.ts`
Expected: FAIL (`Cannot find module '../src/data/projects.json'`)

- [ ] **Step 3: Create `types.ts`, `filters.ts`, and populate JSON data from `README.md`**

Populate real details verbatim from root [README.md](file:///Users/prime/Documents/Projects/sanketp27/README.md) (Sanket Patil, AI Engineer at L&T, Nischay, Fillwise, AIDEN, Data Quality Monitor, CBIR, L&T SuFin Newcomer of the Year May 2025, Hack2skill Agentic AI Day Jul 2025 Credential `2025H2S06AID-F00690`, NVIDIA/Microsoft/Oracle/Google/AWS/MongoDB/Alteryx certifications) and add clean placeholder records for `tarmic-pharma` and `medlog` (`status: "coming-soon"`). Reference project image paths matching Task 3 (`images/projects/<slug>.png` and `images/projects/<slug>-wide.png`).

- [ ] **Step 4: Run test to verify it passes**

Run: `cd site && npx vitest run tests/data.test.ts`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add site/src/lib/types.ts site/src/lib/filters.ts site/src/data site/tests/data.test.ts
git commit -m "feat(site): add typed portfolio data layer and filters"
```

---

### Task 3: Generate Project Showcase Images Matching Reference Dimensions

**Files:**
- Create: `site/public/images/projects/nischay.png` (`585×780` or exact `3:4` `1170×1560`)
- Create: `site/public/images/projects/fillwise.png` (`585×780` or exact `3:4` `1170×1560`)
- Create: `site/public/images/projects/aiden.png` (`585×780` or exact `3:4` `1170×1560`)
- Create: `site/public/images/projects/data-quality-monitor.png` (`585×780` or exact `3:4` `1170×1560`)
- Create: `site/public/images/projects/cbir.png` (`585×780` or exact `3:4` `1170×1560`)
- Create: `site/public/images/projects/tarmic-pharma.png` (`585×780` or exact `3:4` `1170×1560`)
- Create: `site/public/images/projects/medlog.png` (`585×780` or exact `3:4` `1170×1560`)
- Create: `site/public/images/projects/hero-featured-wide.png` (`672×431` or exact `1.56` `1344×862`)
- Copy: `site/public/images/profile-avatar.png` (from root `profile-avatar.png`, resized/cropped cleanly for `300×400` and `160×160` slots if needed)
- Create: `site/tests/assets.test.ts`

**Interfaces:**
- Produces: Static PNG assets under `site/public/images/projects/` matching the Fudali Studio reference image dimensions (`585×780` ratio `0.75` for all 7 project cards; `672×431` ratio `1.56` for wide banner slots).

- [ ] **Step 1: Generate cohesive Fudali-styled project showcase artwork**

Use the `image-generator` subagent (or a crisp programmatic resize/crop step with `sips` / `Pillow` after generation so final pixel dimensions are **exact**) to produce 7 distinct `3:4` vertical showcase cards in Fudali Studio's sleek electric-violet (`#7163f1`, `#9188ec`, `#241b4b`, `#e0e3ff`), obsidian black (`#000000`), and crisp white editorial aesthetic—one tailored visually to each project:
- `nischay.png` (multilingual voice interview coach, soundwave + subtle violet UI motif)
- `fillwise.png` (document-grounded resume/application autofill assistant)
- `aiden.png` (multi-agent orchestration & tracing graph)
- `data-quality-monitor.png` (automated data pipeline anomaly monitoring cards)
- `cbir.png` (computer vision image retrieval / embedding grid)
- `tarmic-pharma.png` (minimal dark-violet "coming soon" pharma tech visual)
- `medlog.png` (minimal dark-violet "coming soon" medical log visual)
- `hero-featured-wide.png` (wide `672×431` hero/banner visual)

- [ ] **Step 2: Resize/crop generated PNGs to exact reference pixel dimensions**

Normalize every card image to exact **`585×780`** (ratio `0.75`, or exact `2x` `1170×1560`) and `hero-featured-wide.png` to exact **`672×431`** (or `2x` `1344×862`) using Python/Pillow or `sips` so aspect ratios match Fudali Studio 1:1.

- [ ] **Step 3: Add asset dimension verification test**

```ts
// site/tests/assets.test.ts
import { describe, it, expect } from 'vitest';
import { execFileSync } from 'node:child_process';
import { existsSync } from 'node:fs';
import { resolve } from 'node:path';

const cards = [
  'nischay.png',
  'fillwise.png',
  'aiden.png',
  'data-quality-monitor.png',
  'cbir.png',
  'tarmic-pharma.png',
  'medlog.png',
];

function getDims(file: string): { w: number; h: number } {
  const out = execFileSync('sips', ['-g', 'pixelWidth', '-g', 'pixelHeight', file], { encoding: 'utf8' });
  const w = Number(out.match(/pixelWidth:\s*(\d+)/)?.[1]);
  const h = Number(out.match(/pixelHeight:\s*(\d+)/)?.[1]);
  return { w, h };
}

describe('project showcase image dimensions', () => {
  it('matches 3:4 portrait ratio (585x780 or 1170x1560) for all project cards', () => {
    for (const name of cards) {
      const full = resolve('public/images/projects', name);
      expect(existsSync(full), `missing ${name}`).toBe(true);
      const { w, h } = getDims(full);
      expect(Math.abs(w / h - 585 / 780)).toBeLessThan(0.01);
      expect(w).toBeGreaterThanOrEqual(585);
    }
  });

  it('matches 672x431 wide banner ratio for hero-featured-wide.png', () => {
    const full = resolve('public/images/projects/hero-featured-wide.png');
    expect(existsSync(full)).toBe(true);
    const { w, h } = getDims(full);
    expect(Math.abs(w / h - 672 / 431)).toBeLessThan(0.02);
    expect(w).toBeGreaterThanOrEqual(672);
  });
});
```

- [ ] **Step 4: Run test to verify dimensions**

Run: `cd site && npx vitest run tests/assets.test.ts`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add site/public/images site/tests/assets.test.ts
git commit -m "feat(site): add Fudali-styled project showcase images matching reference dimensions"
```

---

### Task 4: Base Layout, Sticky Floating Nav, Footer & Lenis Scroll Engine

**Files:**
- Create: `site/src/scripts/motion.ts`
- Create: `site/src/layouts/BaseLayout.astro`
- Create: `site/src/components/Nav.astro`
- Create: `site/src/components/Footer.astro`
- Create: `site/src/components/CopyEmailButton.astro`

**Interfaces:**
- Produces:
  - `initFudaliMotion(): () => void` in `site/src/scripts/motion.ts` — initializes `Lenis`, runs `[data-appear]` entrances (matching nav `y:-80->0`, hero `y:30->0`, flank `x:±126->0` with `perspective(1200px)` and `cubic-bezier(0.44, 0, 0, 1)`), updates `--scroll-progress` CSS custom properties on `[data-scroll-track]` sticky sections, and honors `prefers-reduced-motion: reduce`.
  - `<BaseLayout title={string} description?: string>` wrapping every page with Google Fonts (`Plus Jakarta Sans`, `Mona Sans`, `Inter`), sticky pill `Nav`, `Footer` with live `GMT+5:30` clock, and `CopyEmailButton`.

- [ ] **Step 1: Implement `site/src/scripts/motion.ts`**

Wire `Lenis` (`lerp: 0.1`, `smoothWheel: true`), `IntersectionObserver` reveal classes for below-the-fold elements, and a single `requestAnimationFrame` scroll loop updating CSS variables (`--progress`, `--parallax-y`, `--scale`) on `[data-scroll-track]` and `[data-parallax-col]` nodes. Guard everything with `window.matchMedia('(prefers-reduced-motion: reduce)').matches` so reduced-motion users see final states immediately.

- [ ] **Step 2: Build `Nav.astro`, `Footer.astro`, and `CopyEmailButton.astro`**

- `Nav.astro`: Floating pill nav pinned `position: sticky; top: 6px; z-index: 7`, glass/backdrop subtle border, brand mark (`sanket.`), links (`About`, `Projects`, `Journey`, `Services`), live `#12e110` availability dot, and CTA button using `withBase`.
- `CopyEmailButton.astro`: Copies email from `profile.json`, swaps label cleanly to `"Copied"` with checkmark for 2s.
- `Footer.astro`: Bold `Ready. Set. build.` closing band, `CopyEmailButton`, social links (GitHub, LinkedIn), and live `GMT+5:30` clock updated every 30s.

- [ ] **Step 3: Build `BaseLayout.astro`**

Loads `tokens.css`, `global.css`, font links, OG meta tags, `Nav`, `<slot />`, `Footer`, and initializes `initFudaliMotion()`.

- [ ] **Step 4: Run build check**

Run: `cd site && npm run build`
Expected: Exit code `0` with zero TypeScript or Astro errors.

- [ ] **Step 5: Commit**

```bash
git add site/src/scripts/motion.ts site/src/layouts/BaseLayout.astro site/src/components/Nav.astro site/src/components/Footer.astro site/src/components/CopyEmailButton.astro
git commit -m "feat(site): add BaseLayout, Lenis scroll engine, sticky nav, and footer"
```

---

### Task 5: Home Page (`/`) with Fudali Studio Scroll Choreography

**Files:**
- Create: `site/src/components/Hero.astro`
- Create: `site/src/components/MetricsStrip.astro`
- Create: `site/src/components/ProjectCard.astro`
- Create: `site/src/components/ProcessBand.astro`
- Create: `site/src/components/FaqAccordion.astro`
- Create: `site/src/pages/index.astro`

**Interfaces:**
- Consumes: `profile.json`, `projects.json`, `journey.json`, `withBase`, `BaseLayout`, `initFudaliMotion`.
- Produces: Complete `/` page reproducing Fudali Studio's section flow, pinned `100vh` hero & showcase bands, multi-column parallax gallery, rotating word slot (`build` / `evaluate` / `deploy` / `scale`), Selected Work cards (`585×780` ratio), Process band, Recognition proof band linking to `/journey`, FAQ accordion, and closing CTA.

- [ ] **Step 1: Build `Hero.astro` and `MetricsStrip.astro`**

`Hero.astro` uses a sticky `100vh` container with left/right flanking showcase columns (`x: ±126 -> 0`, `perspective(1200px)`, delays `0.5s`/`0.6s`, `cubic-bezier(0.44, 0, 0, 1)`), rotating action word slot (`build` / `evaluate` / `deploy` / `scale`), primary CTA (`Explore Work`), and secondary CTA (`View Journey`). `MetricsStrip.astro` displays `tabular-nums` stat tiles (projects, certifications, badges, awards) echoing Fudali's numeric stat callouts.

- [ ] **Step 2: Build `ProjectCard.astro`, `ProcessBand.astro`, and `FaqAccordion.astro`**

- `ProjectCard.astro`: Locks image container to `aspect-[585/780]` (matching Task 3 PNG dimensions exactly), displays category pill (`Personal` / `Social` / `Professional`), `Coming Soon` badge for placeholder entries, metric callout, stack tags, and hover-lift violet glow.
- `ProcessBand.astro`: Dark `#000` / `#241b4b` high-contrast pinned header band adapting Fudali's `"From idea to reality in 4 weeks"` into `Discover → Build → Evaluate & Guard → Deploy & Observe`.
- `FaqAccordion.astro`: Accessible `<details>`/`<summary>` or animated accordion for common engineering & Phase 2 consultation FAQs.

- [ ] **Step 3: Assemble `site/src/pages/index.astro`**

Compose Hero → Impact/Engineering Focus bento grid → Selected Work (with quick filter links to `/projects`) → Pinned Process Band → Recognition & Certifications teaser (linking to `/journey`) → FAQ Accordion.

- [ ] **Step 4: Run build check**

Run: `cd site && npm run build`
Expected: Exit code `0`, generates `site/dist/index.html`.

- [ ] **Step 5: Commit**

```bash
git add site/src/components/Hero.astro site/src/components/MetricsStrip.astro site/src/components/ProjectCard.astro site/src/components/ProcessBand.astro site/src/components/FaqAccordion.astro site/src/pages/index.astro
git commit -m "feat(site): implement Home page with Fudali Studio scroll choreography"
```

---

### Task 6: Projects Catalog (`/projects`) & Case Study Pages (`/projects/[slug]`)

**Files:**
- Create: `site/src/pages/projects/index.astro`
- Create: `site/src/pages/projects/[slug].astro`

**Interfaces:**
- Consumes: `projects.json`, `filterProjects`, `ProjectCard.astro`, `BaseLayout`.
- Produces: Static `/projects` filterable catalog (`All`, `Personal`, `Social`, `Professional`) and `/projects/[slug]` case study detail routes for every entry including polished `coming-soon` views for `tarmic-pharma` and `medlog`.

- [ ] **Step 1: Implement `/projects/index.astro` with client-side category filtering**

Use filter pill buttons (`All`, `Personal`, `Social`, `Professional`) matching Fudali pill styling; toggle visibility smoothly and show a clean Fudali-styled empty state card when a category (e.g., `Social`) has no entries yet.

- [ ] **Step 2: Implement `/projects/[slug].astro` with `getStaticPaths()`**

Echo Fudali's case study desktop layout: Hero summary + wide `672/431` or portrait `585/780` showcase image, metadata strip (Category, Role, Status, Stack), Problem → Approach → Outcomes sections, safe conditional GitHub/Demo buttons (or `"Details Coming Soon"` notice when `status === 'coming-soon'`), and Next Project link.

- [ ] **Step 3: Build & verify generated routes**

Run: `cd site && npm run build && ls site/dist/projects`
Expected: Folders exist for `nischay`, `fillwise`, `aiden`, `data-quality-monitor`, `cbir`, `tarmic-pharma`, `medlog`.

- [ ] **Step 4: Commit**

```bash
git add site/src/pages/projects
git commit -m "feat(site): add filterable Projects catalog and case study pages"
```

---

### Task 7: Dedicated Professional Journey Page (`/journey`)

**Files:**
- Create: `site/src/components/JourneyTimeline.astro`
- Create: `site/src/pages/journey.astro`

**Interfaces:**
- Consumes: `journey.json`, `sortJourneyChronological`, `filterJourney`, `BaseLayout`.
- Produces: Dedicated `/journey` screen featuring summary metrics, instant filter pills (`All`, `Jobs`, `Hackathons`, `Certifications`), a vertical violet gradient scroll-linked timeline spine, and a grouped **Certifications & Badges** issuer grid.

- [ ] **Step 1: Build `JourneyTimeline.astro`**

Desktop displays a vertical violet spine (`#7163f1` -> `#9188ec`) with scroll-linked progress fill and year markers; cards subtly distinguish `job` (violet), `hackathon` (mint `#72e3a1`), and `certification` (soft indigo `#e0e3ff`). Stacks cleanly on mobile. Includes credential verification links and related project links when present.

- [ ] **Step 2: Implement `site/src/pages/journey.astro`**

Header band with display title + summary metrics row (Roles, Hackathons, Verified Certifications, Badges/Trophies), interactive filter pills (`All`, `Jobs`, `Hackathons`, `Certifications`), `JourneyTimeline`, and grouped issuer showcase (**Microsoft**, **NVIDIA**, **Oracle**, **Google Cloud**, **AWS / MongoDB / Alteryx**).

- [ ] **Step 3: Run build check**

Run: `cd site && npm run build && test -f site/dist/journey/index.html`
Expected: Exit code `0`.

- [ ] **Step 4: Commit**

```bash
git add site/src/components/JourneyTimeline.astro site/src/pages/journey.astro
git commit -m "feat(site): add dedicated Professional Journey timeline page"
```

---

### Task 8: Phase 2-Ready Services Page (`/services`) & GitHub Pages Deploy Workflow

**Files:**
- Create: `site/src/pages/services.astro`
- Create: `.github/workflows/deploy-site.yml`

**Interfaces:**
- Consumes: `services.json`, `BaseLayout`, `CopyEmailButton`.
- Produces: Data-driven `/services` page pre-modeling **Project Consultation**, **AI Consultation**, and **AI Adoption Consultation** (clean `"Discussion & Booking Coming Soon"` state while `enabled: false`, ready for Phase 2 Google Calendar links updated by GitHub Actions), plus `.github/workflows/deploy-site.yml` deploying `site/dist` to GitHub Pages on pushes affecting `site/**`.

- [ ] **Step 1: Implement `site/src/pages/services.astro`**

Render the three offerings from `services.json` in Fudali's crisp sprint/tier card layout. When `services.enabled` is `false` (Phase 1), display a tasteful `"Coming Soon · Open for discussion"` badge with `CopyEmailButton`; when toggled `true` in Phase 2, render each offering's `bookingUrl` button automatically.

- [ ] **Step 2: Create `.github/workflows/deploy-site.yml`**

Configure `actions/checkout@v4`, `actions/setup-node@v4` (Node 20, npm cache `site/package-lock.json`), `npm ci && npm test && npm run build` inside `site/`, `actions/upload-pages-artifact@v3` (`path: site/dist`), and `actions/deploy-pages@v4`. Trigger on pushes to `main` touching `site/**` or `.github/workflows/deploy-site.yml`, plus `workflow_dispatch`. Leave `.github/workflows/activity.yml` untouched.

- [ ] **Step 3: Run full verification suite**

Run: `cd site && npx vitest run && npm run build`
Expected: All tests pass (`paths.test.ts`, `data.test.ts`, `assets.test.ts`) and `site/dist/` builds cleanly.

- [ ] **Step 4: Commit**

```bash
git add site/src/pages/services.astro .github/workflows/deploy-site.yml
git commit -m "feat(site): add Phase 2 services page and GitHub Pages workflow"
```

---

## Self-Review Summary

- **Spec coverage:** Every spec section is covered — design tokens & fonts (Task 1), typed data layer & placeholders (Task 2), matching reference project images (Task 3), Lenis + exact entrance/sticky scroll engine + Nav/Footer/clock (Task 4), Home `/` (Task 5), Projects & Case Studies (Task 6), Professional Journey `/journey` (Task 7), Services `/services` & GitHub Pages workflow (Task 8).
- **Review Focus coverage:** Base-path asset loading (`paths.test.ts`), reduced motion (Task 4), filter empty states (Task 2 & Task 6), placeholder `coming-soon` pages (Task 2 & Task 6), image aspect-ratio/dimensions (`assets.test.ts`).
- **Root repo safety:** Root `README.md`, `assets/`, `scripts/`, and `.github/workflows/activity.yml` remain completely untouched.
