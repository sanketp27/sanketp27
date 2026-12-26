# Portfolio Website Design — Fudali Studio System

**Date:** 2026-12-26  
**Owner:** Sanket Patil (`sanketp27`)  
**Reference:** `Fudali Studio _ Digital & Brand Design for Startups.html`

---

## 1. Intent & Why

Build a professional portfolio website for **Sanket Patil** (AI Engineer at L&T) that faithfully reproduces the visual language, layout rhythm, and interactive feel of the saved **Fudali Studio** reference site—adapted from a design agency site into an AI engineering portfolio with a dedicated **Professional Journey** page and a future-ready **Services & Consultation** layer.

### Goals
- Mirror Fudali Studio’s visual identity (electric-violet accent system, crisp light/dark contrast, bold display typography, bento/metric cards, clean motion, availability status dot, copy-email CTA, live local-timezone footer).
- Present Sanket’s profile, core engineering focus (Applied AI, AI Engineering, AI / LLM Ops), recognition, and projects clearly.
- Organize projects into three distinct categories: **Personal**, **Social**, and **Professional** deliveries (with placeholder entries ready for `tarmic-pharma` and `medlog` until full details are supplied).
- Ship a **new dedicated `/journey` screen** designed in the same Fudali Studio aesthetic covering **Jobs**, **Hackathons**, and **Certifications** as an interactive chronological timeline.
- Structure content as typed data files (`src/data/*.json` / Markdown) so **Phase 2** can plug in **Services** (**Project Consultation**, **AI Consultation**, **AI Adoption Consultation**) and Google Calendar booking links updated via GitHub Actions.

### Non-Goals
- Modifying or replacing the existing GitHub profile [README.md](file:///Users/prime/Documents/Projects/sanketp27/README.md) or [activity.yml](file:///Users/prime/Documents/Projects/sanketp27/.github/workflows/activity.yml) workflow.
- Directly editing the minified Framer export HTML/JS bundle.
- Building a live backend API or database in Phase 1.
- Inventing unverified details for `tarmic-pharma` or `medlog` (use clearly labeled placeholder metadata until the user provides real info).

### Anti-Goals (Failure Modes to Avoid)
- Generic developer-portfolio template look that drifts from Fudali Studio’s violet/monochrome aesthetic and typography hierarchy.
- Hardcoding project, journey, or consultation data inside UI components (breaks easy Phase 2 GitHub Actions updates).
- Copying Fudali Studio’s third-party agency imagery, brand logos, or copy verbatim.
- Shipping heavy client-side JavaScript that degrades load speed or breaks static GitHub Pages deployment.

---

## 2. Constraints & Assumptions

- **Existing repo:** `sanketp27` is a GitHub profile README repo with automated daily asset refreshes (`.github/workflows/activity.yml`). The portfolio will live isolated inside `site/` *(my call, following the user's "Continue" on the recommended option)*.
- **Font licensing:** Fudali Studio uses **Nohemi** (Light/Regular/Bold) for display headlines paired with **Mona Sans** / **Inter**. Because Nohemi is a commercial font, we will use a free geometric display substitute (**Space Grotesk** or **Plus Jakarta Sans**) paired with **Mona Sans** / **Inter** from Google Fonts, while structuring `--font-display` as a single CSS variable so a licensed Nohemi `.woff2` can be dropped in later with one change *(my call)*.
- **Hosting:** Static build deployed to **GitHub Pages** via a new `.github/workflows/deploy-site.yml` workflow *(my call)*.

---

## 3. Approaches Considered

| Approach | Summary | Trade-offs | Decision |
| --- | --- | --- | --- |
| **A. Astro + Tailwind CSS + Motion** | Multi-page static site (`/`, `/projects`, `/journey`, `/services`) with typed JSON/Markdown data files and optional React islands for interactive pieces. | Smaller JS bundle, crisp per-page SEO, natural fit for GitHub Pages and GitHub Actions data refreshes. Slightly less React boilerplate for future dynamic widgets (mitigated by Astro islands). | **Selected (Recommended)** |
| **B. Next.js (App Router) + Tailwind + Framer Motion** | Full React framework with static export or Vercel hosting. | Best-in-class motion/React ecosystem and server API path for live calendar availability; heavier than needed for a static GitHub Pages portfolio. | Not selected |
| **C. Vite + React SPA** | Single-page React app with client-side routing. | Simple dev setup and seamless SPA transitions, but weaker per-route SEO/social previews without pre-rendering. | Not selected |

**Why Astro:** Matches the repo’s existing static + GitHub Actions pattern, gives `/journey` and `/projects/[slug]` clean static routes and fast loads, and keeps all Phase 2 data (consultation offers, calendar links) cleanly decoupled.

---

## 4. Visual System (Derived from Fudali Studio)

### Color Tokens (`site/src/styles/tokens.css`)
Extracted directly from `Fudali Studio _ Digital & Brand Design for Startups.html`:
- **Primary violet scale:**
  - `--accent-soft`: `#9188ec`
  - `--accent-bright`: `#8481f8`
  - `--accent-primary`: `#7163f1`
  - `--accent-deep`: `#4d3dd9`
  - `--accent-royal`: `#3c30a3`
  - `--accent-ink`: `#241b4b`
  - `--accent-tint`: `#e0e3ff`
- **Neutrals:**
  - `--bg-light`: `#ffffff`
  - `--bg-dark`: `#000000`
  - `--surface-dark`: `#18181b`
  - `--border-subtle`: `#d1d3dd`
  - `--text-muted`: `#85838e`
  - `--text-silver`: `#bbbac0`
- **Status / semantic accents:**
  - `--status-live`: `#12e110` (pulsing availability dot)
  - `--status-mint`: `#72e3a1`

### Typography
- `--font-display`: `'Plus Jakarta Sans', 'Space Grotesk', sans-serif` (drop-in slot for licensed `Nohemi` later)
- `--font-body`: `'Mona Sans', 'Inter', system-ui, sans-serif`
- Large tight-tracked hero headlines, crisp numeric metric callouts (`tabular-nums`), light uppercase pill labels for categories/statuses.

### Signature Motion, Scroll Choreography & UI Details
Reproduced directly from the Fudali Studio reference HTML:
- **Smooth scrolling:** **Lenis** (`lenis` package, matching Fudali’s `lenis-smooth` root scrolling), disabled gracefully when `prefers-reduced-motion: reduce` is active.
- **Exact entrance/appear choreography:**
  - **Sticky floating nav:** Slides in from top (`y: -80 → 0`, `opacity: 0 → 1`), spring (`duration: 0.5s`, `bounce: 0.2`).
  - **Hero primary copy:** Slides up (`y: 30 → 0`, `opacity: 0 → 1`), spring (`duration: 1.0s`, `bounce: 0.2`).
  - **Flanking hero/showcase columns:** Glide inward with `perspective(1200px)` (`x: ±126 → 0`, `opacity: 0 → 1`), tween `cubic-bezier(0.44, 0, 0, 1)` (`duration: 0.8s`, staggered delays `0.5s` / `0.6s`).
  - **Accent/badge fades:** Spring (`duration: 0.4s`, `bounce: 0.2`).
- **Scroll-linked & sticky mechanics (`position: sticky; top: 0`):**
  - **Sticky floating pill navigation** pinned at `top: 6px` (`z-index: 7`).
  - **Pinned full-viewport showcase bands (`100vh`)** with scroll-linked progress transforms (`y`, `scale`, `opacity`) driving card reveals and parallax layers as the user scrolls past.
  - **Multi-column sticky parallax showcase** translating adjacent columns at different speeds on scroll.
  - **Pinned section headers** that stay anchored while case-study / journey cards stack and scroll past.
  - **Rotating hero word slot** (`build` / `evaluate` / `deploy` / `scale`, echoing Fudali’s `grow / start up / rebrand`).
  - **Marquee / continuous ticker** where used for badges/stack highlights.
- **Micro-interactions:** Hover-lift bento & case-study cards with subtle violet border/glow shift, interactive copy-email button with inline `"Copied"` state transition, and live local-timezone clock in footer (`GMT+5:30`, echoing Fudali’s `Based in Wrocław, Poland GMT+1`).
- **Accessibility & performance:** GPU-composited `transform`/`opacity` only, `prefers-reduced-motion` fallback disabling Lenis and scroll-linked shifts, and `will-change` applied selectively during active scroll bands.

---

## 5. Information Architecture & Page Designs

### Routes
1. **`/` — Home (Fudali Studio Rhythm)**
   - **Floating Nav:** Brand mark (`sanket.`), links (`About`, `Projects`, `Journey`, `Services` [Phase 2 badge or anchor]), live status dot + CTA button.
   - **Hero:** Bold display headline with rotating action word (`AI Engineering for teams ready to [build / deploy / scale]`), short subline, primary CTA (`Explore Work`), secondary CTA (`View Journey`), and subtle animated background gradient inspired by Fudali’s `BG_animation`.
   - **Impact / Benefits Bento Grid:** 3–4 crisp cards echoing Fudali’s value grid (Applied AI, AI Engineering, AI / LLM Ops, Reliable Data & Agents) with tech pills.
   - **Selected Work (Case Studies):** Asymmetric/2-column Fudali-style cards with metric callouts, category badge (`Personal` / `Social` / `Professional`), stack tags, and links to `/projects/[slug]`. Includes a category filter bar (`All`, `Personal`, `Social`, `Professional`).
   - **Process / Sprint Band:** Adapts Fudali’s `"From idea to reality in 4 weeks"` dark/violet contrast band into how Sanket delivers AI systems (`Discover → Build → Evaluate & Guard → Deploy & Observe`).
   - **Recognition & Proof Band:** Highlights **Newcomer of the Year (L&T SuFin, May 2025)**, **Agentic AI Day (Hack2skill, Jul 2025)**, and certification counts (`NVIDIA`, `Microsoft AI-103`, `Oracle OCI GenAI`, `Google Cloud`). Links directly to `/journey`.
   - **FAQ / Discussion Accordion:** Expandable Q&A items answering common recruiter/client questions (Phase 2 ready for consultation FAQs).
   - **Closing CTA & Footer:** Bold headline (`Ready. Set. build.`), copy-email interaction, quick links, GitHub/LinkedIn, and live `GMT+5:30` local clock.

2. **`/journey` — Professional Journey (New Dedicated Screen)**
   - Designed strictly with Fudali’s violet/black/white visual language:
   - **Header Band:** Display title, summary metrics row (Roles, Hackathons, Verified Certifications, Badges/Trophies—echoing Fudali’s numeric stat cards).
   - **Filter Pills:** `All` · `Jobs` · `Hackathons` · `Certifications` (instant client-side filtering with smooth transitions).
   - **Interactive Timeline Spine:** Vertical violet gradient line on desktop (stacked clean rail on mobile) with year markers and alternating/left-aligned bento entry cards showing:
     - Type badge (color-coded subtly within the Fudali palette: violet for Jobs, mint for Hackathons, soft indigo for Certifications)
     - Role/Title, Organization/Issuer, Date range
     - Key outcome / metric / credential ID & verification link
     - Related project links where applicable
   - **Certifications & Badges Showcase Grid:** Clean card grid grouped by issuer (**Microsoft**, **NVIDIA**, **Oracle**, **Google Cloud**, **AWS / MongoDB / Alteryx**) pulling from `src/data/journey.json`.

3. **`/projects` & `/projects/[slug]` — Projects & Case Studies**
   - Full catalog filterable by category:
     - **Personal:** Nischay, Fillwise, AIDEN, Data Quality Monitor, Content-Based Image Retrieval
     - **Social:** Ready for social/community projects (empty-state or tagged entries as added)
     - **Professional:** Placeholder cards marked `Details Coming Soon` for **`tarmic-pharma`** and **`medlog`** (easily populated in `src/data/projects.json` later)
   - Dedicated case-study page per project following Fudali’s case study layout: Hero summary, Category/Role/Stack metadata strip, Problem → Approach → Architecture/Outcomes, links (GitHub/Demo/Private badge), and Next Project navigation.

4. **`/services` — Services & Consultation (Phase 2 Ready)**
   - Built as a data-driven route/section controlled by a feature flag in `site/src/data/services.json` (`enabled: false` in Phase 1, or shown as `"Coming Soon / Discussion Open"`—*my call: show a clean subtle card/route marked "Discussion & Booking Coming Soon" so the architecture is wired without dead links*).
   - Offerings pre-modeled in `services.json`:
     1. **Project Consultation**
     2. **AI Consultation**
     3. **AI Adoption Consultation**
   - **Google Calendar + GitHub Actions Hook (Phase 2):**
     - `site/src/data/availability.json` stores booking URLs (Google Calendar Appointment Schedule links) and optional next-available metadata.
     - A future workflow (`.github/workflows/update-availability.yml`) can fetch/refresh public calendar status or rotate links via secrets and commit updates, triggering automatic GitHub Pages rebuilds—matching the existing `activity.yml` pattern.

---

## 6. Proposed Directory Layout (`site/`)

```text
sanketp27/
├── README.md                          # Unchanged GitHub profile README
├── assets/                            # Unchanged README SVG/PNG/GIF assets
├── .github/workflows/
│   ├── activity.yml                   # Unchanged
│   └── deploy-site.yml                # Phase 1: Build & deploy site/ to GitHub Pages
├── docs/superpowers/specs/            # Design specs
└── site/
    ├── package.json
    ├── astro.config.mjs
    ├── tailwind.config.mjs
    ├── public/                        # Favicons, copied avatar, optional Nohemi fonts
    └── src/
        ├── styles/
        │   ├── tokens.css             # Fudali Studio palette & typography tokens
        │   └── global.css
        ├── data/
        │   ├── profile.json           # Bio, stats, links, contact email
        │   ├── projects.json          # Personal / Social / Professional projects
        │   ├── journey.json           # Jobs, Hackathons, Certifications timeline
        │   └── services.json          # Phase 2 consultation offerings & feature flag
        ├── layouts/
        │   └── BaseLayout.astro       # Shared nav, footer, SEO meta, font loading
        ├── components/
        │   ├── Hero.astro
        │   ├── MetricsStrip.astro
        │   ├── ProjectCard.astro
        │   ├── JourneyTimeline.astro
        │   ├── FaqAccordion.astro
        │   └── CopyEmailButton.astro
        └── pages/
            ├── index.astro            # Home
            ├── journey.astro          # Professional Journey (new screen)
            ├── services.astro         # Phase 2 Services & Consultation
            └── projects/
                ├── index.astro        # Filterable project catalog
                └── [slug].astro       # Case study detail page
```

---

## 7. What’s Left to the User Later
- Full project descriptions, tech stacks, screenshots, and links for **`tarmic-pharma`**, **`medlog`**, and any **Social** projects.
- Detailed job timeline entries (dates, roles, bullet highlights beyond L&T SuFin) and any additional hackathon entries for `/journey`.
- Contact email address, domain (if using a custom domain instead of GitHub Pages URL), and whether to supply licensed **Nohemi** `.woff2` files.
- Phase 2 Google Calendar Appointment Schedule URLs and desired consultation descriptions/pricing/durations.
