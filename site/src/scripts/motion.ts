import Lenis from 'lenis';

export function initFudaliMotion(): () => void {
  const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const appearEls = Array.from(document.querySelectorAll<HTMLElement>('[data-appear]'));
  const revealEls = Array.from(document.querySelectorAll<HTMLElement>('[data-reveal]'));

  let observer: IntersectionObserver | null = null;

  if (prefersReduced) {
    // Show elements immediately with no fade/slide delay
    appearEls.forEach((el) => el.classList.add('is-visible'));
    revealEls.forEach((el) => el.classList.add('is-visible'));
  } else {
    requestAnimationFrame(() => {
      requestAnimationFrame(() => {
        appearEls.forEach((el) => el.classList.add('is-visible'));
      });
    });

    observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            observer?.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.1, rootMargin: '0px 0px -30px 0px' }
    );
    revealEls.forEach((el) => observer?.observe(el));
  }

  // Only enable Lenis smooth-wheel hijacking when motion isn't reduced;
  // ALWAYS keep core scroll-linked navigation (hero icon wall & horizontal projects) working!
  const lenis = prefersReduced
    ? null
    : new Lenis({
        lerp: 0.16,
        wheelMultiplier: 1.3,
        smoothWheel: true,
        syncTouch: false,
      });

  const tracks = Array.from(document.querySelectorAll<HTMLElement>('[data-scroll-track]'));
  const heroScrollCols = Array.from(document.querySelectorAll<HTMLElement>('[data-hero-col]'));
  const parallaxCols = Array.from(document.querySelectorAll<HTMLElement>('[data-parallax-col]'));
  const horizontalTracks = Array.from(
    document.querySelectorAll<HTMLElement>('[data-horizontal-track]')
  );
  const worksCurtains = Array.from(document.querySelectorAll<HTMLElement>('[data-works-curtain]'));
  const worksImgs = Array.from(document.querySelectorAll<HTMLElement>('[data-works-img]'));

  // Wire up Fudali-style prev/next arrow buttons on Selected Work carousel
  const cleanups: Array<() => void> = [];
  worksCurtains.forEach((section) => {
    const viewport = section.querySelector<HTMLElement>('[data-works-viewport]');
    const prevBtn = section.querySelector<HTMLButtonElement>('[data-works-prev]');
    const nextBtn = section.querySelector<HTMLButtonElement>('[data-works-next]');
    if (!viewport || !prevBtn || !nextBtn) return;

    const updateButtons = () => {
      const maxScroll = Math.max(0, viewport.scrollWidth - viewport.clientWidth);
      prevBtn.disabled = viewport.scrollLeft <= 2;
      nextBtn.disabled = viewport.scrollLeft >= maxScroll - 2;
    };

    const step = () => Math.min(400, Math.max(280, Math.round(viewport.clientWidth * 0.72)));
    const onPrev = () => viewport.scrollBy({ left: -step(), behavior: 'smooth' });
    const onNext = () => viewport.scrollBy({ left: step(), behavior: 'smooth' });

    prevBtn.addEventListener('click', onPrev);
    nextBtn.addEventListener('click', onNext);
    viewport.addEventListener('scroll', updateButtons, { passive: true });
    window.addEventListener('resize', updateButtons, { passive: true });
    updateButtons();

    cleanups.push(() => {
      prevBtn.removeEventListener('click', onPrev);
      nextBtn.removeEventListener('click', onNext);
      viewport.removeEventListener('scroll', updateButtons);
      window.removeEventListener('resize', updateButtons);
    });
  });

  interface HeroColMeasurement {
    el: HTMLElement;
    track: HTMLElement;
    dir: string;
    overflow: number;
  }

  let heroColMeasurements: HeroColMeasurement[] = [];
  let isSplitLayout = window.innerWidth >= 768;

  const updateHeroMeasurements = () => {
    isSplitLayout = window.innerWidth >= 768;
    const vh = window.innerHeight || 1;
    heroColMeasurements = heroScrollCols
      .map((col) => {
        const track = tracks.find((t) => t.contains(col));
        if (!track) return null;
        const parentHeight = col.parentElement?.clientHeight ?? vh;
        return {
          el: col,
          track,
          dir: col.dataset.dir ?? 'up',
          overflow: Math.max(0, col.scrollHeight - parentHeight),
        };
      })
      .filter((item): item is HeroColMeasurement => item !== null);

    if (!isSplitLayout) {
      heroScrollCols.forEach((col) => {
        col.style.transform = '';
      });
    }
  };

  const updateHorizontalMeasurements = () => {
    horizontalTracks.forEach((track) => {
      const rail = track.querySelector<HTMLElement>('[data-horizontal-rail]');
      const viewport = track.querySelector<HTMLElement>('[data-horizontal-viewport]');
      if (!rail || !viewport) return;
      const overflow = Math.max(0, rail.scrollWidth - viewport.clientWidth + 48);
      track.dataset.maxShift = String(overflow);
      const speed = Number(track.dataset.scrollSpeed ?? '1');
      const runway = speed > 0 ? overflow / speed : overflow;
      track.style.minHeight = overflow > 0 ? `${Math.round(window.innerHeight + runway)}px` : '';
    });
  };

  let lastY = -1;

  const updateScrollEffects = (force = false) => {
    const currentY = window.scrollY;
    if (!force && Math.abs(currentY - lastY) < 0.1) return;
    lastY = currentY;

    const vh = window.innerHeight || 1;

    tracks.forEach((track) => {
      const rect = track.getBoundingClientRect();
      const total = Math.max(1, rect.height - vh);
      const raw = Math.min(1, Math.max(0, -rect.top / total));
      track.style.setProperty('--progress', raw.toFixed(4));

      // Scrub hero columns on tablet, split-pane preview, and desktop (>= 768px)
      if (isSplitLayout) {
        heroColMeasurements.forEach((item) => {
          if (item.track !== track) return;
          const travel = Math.min(item.overflow, total * 1.25);
          const y = item.dir === 'down' ? -travel * (1 - raw) : -travel * raw;
          item.el.style.transform = `translate3d(0, ${y.toFixed(1)}px, 0)`;
        });
      }
    });

    if (!prefersReduced) {
      parallaxCols.forEach((col) => {
        const speed = Number(col.dataset.parallaxSpeed ?? '0');
        const rect = col.getBoundingClientRect();
        const centerOffset = (rect.top + rect.height / 2 - vh / 2) / vh;
        const y = centerOffset * speed * 140;
        col.style.setProperty('--parallax-y', `${y.toFixed(2)}px`);
      });
    }

    // Fudali #works rounded arch entry (80px -> 0px) & subtle card image settle
    worksCurtains.forEach((curtain) => {
      const rect = curtain.getBoundingClientRect();
      // Progress goes 0 -> 1 as top edge travels from 92% of viewport height up to 8%
      const entry = Math.min(1, Math.max(0, (vh * 0.92 - rect.top) / (vh * 0.84)));
      const radius = prefersReduced ? 0 : (1 - entry) * 80;
      curtain.style.borderTopLeftRadius = `${radius.toFixed(1)}px`;
      curtain.style.borderTopRightRadius = `${radius.toFixed(1)}px`;

      if (!prefersReduced) {
        const settleY = (1 - entry) * -10;
        const settleScale = 1 + (1 - entry) * 0.04;
        worksImgs.forEach((img) => {
          if (!curtain.contains(img)) return;
          img.style.transform = `translate3d(0, ${settleY.toFixed(2)}px, 0) scale(${settleScale.toFixed(4)})`;
        });
      }
    });

    horizontalTracks.forEach((track) => {
      const rect = track.getBoundingClientRect();
      const total = Math.max(1, rect.height - vh);
      const progress = Math.min(1, Math.max(0, -rect.top / total));
      const maxShift = Number(track.dataset.maxShift ?? '0');
      const rail = track.querySelector<HTMLElement>('[data-horizontal-rail]');
      if (rail) {
        rail.style.transform = `translate3d(${(-progress * maxShift).toFixed(2)}px, 0, 0)`;
      }
      track.style.setProperty('--h-progress', progress.toFixed(4));
    });
  };

  const onScroll = () => updateScrollEffects(false);
  const onResize = () => {
    updateHeroMeasurements();
    updateHorizontalMeasurements();
    updateScrollEffects(true);
  };

  lenis?.on('scroll', onScroll);
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onResize, { passive: true });
  window.addEventListener('load', onResize, { once: true });

  document.querySelectorAll<HTMLAnchorElement>('a[href^="#"]').forEach((anchor) => {
    anchor.addEventListener('click', (e) => {
      const id = anchor.getAttribute('href');
      if (!id || id === '#') return;
      const target = document.querySelector<HTMLElement>(id);
      if (target) {
        e.preventDefault();
        if (lenis) {
          lenis.scrollTo(target, { duration: 1.1 });
        } else {
          target.scrollIntoView({ behavior: 'auto' });
        }
      }
    });
  });

  updateHeroMeasurements();
  updateHorizontalMeasurements();
  updateScrollEffects(true);

  let rafId = 0;
  if (lenis) {
    const raf = (time: number) => {
      lenis.raf(time);
      // Skip redundant DOM reads on idle frames
      updateScrollEffects(false);
      rafId = requestAnimationFrame(raf);
    };
    rafId = requestAnimationFrame(raf);
  }

  return () => {
    if (rafId) cancelAnimationFrame(rafId);
    window.removeEventListener('scroll', onScroll);
    window.removeEventListener('resize', onResize);
    cleanups.forEach((fn) => fn());
    observer?.disconnect();
    lenis?.destroy();
  };
}
