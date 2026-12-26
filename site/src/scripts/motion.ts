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
        wheelMultiplier: 1.15,
        smoothWheel: true,
        syncTouch: false,
      });

  const tracks = Array.from(document.querySelectorAll<HTMLElement>('[data-scroll-track]'));
  const heroScrollCols = Array.from(document.querySelectorAll<HTMLElement>('[data-hero-col]'));
  const parallaxCols = Array.from(document.querySelectorAll<HTMLElement>('[data-parallax-col]'));
  const horizontalTracks = Array.from(
    document.querySelectorAll<HTMLElement>('[data-horizontal-track]')
  );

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
      const isSplitLayout = window.innerWidth >= 768;
      heroScrollCols.forEach((col) => {
        if (!track.contains(col)) return;
        if (!isSplitLayout) {
          col.style.transform = '';
          return;
        }
        const parent = col.parentElement;
        const overflow = Math.max(0, col.scrollHeight - (parent?.clientHeight ?? vh));
        const dir = col.dataset.dir ?? 'up';
        const y = dir === 'down' ? -overflow * (1 - raw) : -overflow * raw;
        col.style.transform = `translate3d(0, ${y.toFixed(1)}px, 0)`;
      });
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

  const onScroll = () => updateScrollEffects(true);
  const onResize = () => {
    updateHorizontalMeasurements();
    updateScrollEffects(true);
  };

  lenis?.on('scroll', onScroll);
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onResize, { passive: true });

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

  updateHorizontalMeasurements();
  updateScrollEffects(true);

  let rafId = 0;
  if (lenis) {
    const raf = (time: number) => {
      lenis.raf(time);
      // Keep hero & horizontal rails synced to every ProMotion frame during smooth glide
      updateScrollEffects(true);
      rafId = requestAnimationFrame(raf);
    };
    rafId = requestAnimationFrame(raf);
  }

  return () => {
    if (rafId) cancelAnimationFrame(rafId);
    window.removeEventListener('scroll', onScroll);
    window.removeEventListener('resize', onResize);
    observer?.disconnect();
    lenis?.destroy();
  };
}
