# Fudali Studio Homepage Alignment & Code Review Fix Plan

**Date:** 2026-12-26  
**Branch:** `features/portfolio`  
**Commits target:** 3 cohesive commits (not too many commits)

## 1. Two-Axis Code Review Summary (`main..HEAD`)

- **Standards:** 4 hard defects + 4 judgement-call smells. Worst defect: `site/tests/assets.test.ts` calls macOS-only `sips`, which fails on `ubuntu-latest` CI.
- **Spec (+ Screenshot Feedback):** 4 missing/partial items + 2 minor scope/alignment items. Worst gap: `Hero.astro` is light/centered instead of the reference screenshot's pure-black split hero, and Projects on `/` scrolls vertically instead of horizontally.

## 2. Step-by-Step Change Plan (3 Commits)

### Commit 1 — `fix(site): cross-platform asset test, scroll perf, labels, and availability data`
- Replace `sips` in `site/tests/assets.test.ts` with cross-platform `sharp(file).metadata()`.
- Add `site/src/lib/labels.ts` exporting shared category labels & status badge helpers; reuse in `ProjectCard.astro` and `projects/[slug].astro`.
- Add `badgeCounts` to `site/src/data/profile.json` and consume from `index.astro` / `journey.astro`.
- Add `site/src/data/availability.json` (Phase 2 Google Calendar link store per Spec §5.4).
- Refactor `site/src/scripts/motion.ts` to update scroll transforms on Lenis `scroll` + `resize` (eliminating idle `rAF` `getBoundingClientRect()` thrash) and support horizontal scroll tracks (`[data-horizontal-track]`).
- Update `site/src/components/Nav.astro` to remove duplicate `Journey` pill, keep subtle floating nav on inner pages, and expose a top-right **`Let’s Talk`** pill linking to `#contact`.

### Commit 2 — `feat(site): rebuild pure-black split Hero matching Fudali reference`
- Rebuild `site/src/components/Hero.astro` as a full-bleed `#000000` split hero:
  - Top-left stacked uppercase wordmark (`SANKET` / `PATIL ©`).
  - Top-right white pill **`Let’s Talk`** CTA with live dot/badge pointing to `#contact`.
  - Left column: giant uppercase display headline (`AI SYSTEMS FOR / TEAMS READY TO / [START UP / BUILD / DEPLOY / SCALE]`) in white with electric violet rotating word, bottom-left **`Awards & Recognition`** 3-item stat row (`121×` MS Learn Badges, `2×` Awards & Hackathons, `7+` Verified Certs), and underlined `View Projects or Explore Services ↳` links.
  - Right column: **2-column staggered vertical parallax gallery** using project showcase PNGs translating smoothly in opposite vertical directions on scroll.
- Update `site/src/pages/index.astro` so the Home page uses the clean hero top bar without a redundant double header on top of the black hero.

### Commit 3 — `feat(site): add 4-week sprint band and horizontal-scroll Projects section`
- Create `site/src/components/SprintBand.astro` (*"From idea to reality in 4 weeks"*) with subtle Phase 2 Connect & Consult CTA placeholder linking to `/services` / `#contact`.
- Create `site/src/components/HorizontalProjects.astro` — pinned sticky section where vertical scroll smoothly translates all `585×780` portrait project cards horizontally across the viewport, with progress indicator bar and final `"View all projects ↗"` card.
- Update `site/src/pages/index.astro` flow: `Hero` → `SprintBand` → `HorizontalProjects` → `ProcessBand` *(kept unchanged as approved)* → Recognition teaser → FAQ Accordion → `Footer` (`id="contact"`).
- Add `id="contact"` to `Footer.astro` and timer cleanup guard in `CopyEmailButton.astro`.

## 3. Verification
- Run `npm test --prefix site` (all tests pass cross-platform without `sips`).
- Run `ASTRO_TELEMETRY_DISABLED=1 npm run build --prefix site` (all 11 routes build cleanly).
- Verify 3 clean commits on `features/portfolio` and push? (Ask/note if pushing to remote.)
