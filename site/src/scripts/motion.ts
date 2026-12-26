import Lenis from 'lenis';

export function initFudaliMotion(): () => void {
  const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const appearEls = Array.from(document.querySelectorAll<HTMLElement>('[data-appear]'));
  const revealEls = Array.from(document.querySelectorAll<HTMLElement>('[data-reveal]'));

  if (prefersReduced) {
    appearEls.forEach((el) => el.classList.add('is-visible'));
    revealEls.forEach((el) => el.classList.add('is-visible'));
    return () => {};
  }

  requestAnimationFrame(() => {
    requestAnimationFrame(() => {
      appearEls.forEach((el) => el.classList.add('is-visible'));
    });
  });

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }
  );
  revealEls.forEach((el) => observer.observe(el));

  const lenis = new Lenis({
    lerp: 0.09,
    smoothWheel: true,
    syncTouch: false,
  });

  const tracks = Array.from(document.querySelectorAll<HTMLElement>('[data-scroll-track]'));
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
      // Scale track height so vertical scroll feels smooth and proportional
      track.style.minHeight = overflow > 0 ? `${Math.round(window.innerHeight + overflow)}px` : '';
    });
  };

  const updateScrollEffects = () => {
    const vh = window.innerHeight || 1;

    tracks.forEach((track) => {
      const rect = track.getBoundingClientRect();
      const total = Math.max(1, rect.height - vh);
      const raw = Math.min(1, Math.max(0, -rect.top / total));
      track.style.setProperty('--progress', raw.toFixed(4));
    });

    parallaxCols.forEach((col) => {
      const speed = Number(col.dataset.parallaxSpeed ?? '0');
      const rect = col.getBoundingClientRect();
      const centerOffset = (rect.top + rect.height / 2 - vh / 2) / vh;
      const y = centerOffset * speed * 140;
      col.style.setProperty('--parallax-y', `${y.toFixed(2)}px`);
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

  // Drive scroll math only on actual Lenis scroll events + resize (no idle layout thrash)
  lenis.on('scroll', updateScrollEffects);
  window.addEventListener('resize', () => {
    updateHorizontalMeasurements();
    updateScrollEffects();
  });

  // Smooth anchor scrolling for in-page #contact / #projects links
  document.querySelectorAll<HTMLAnchorElement>('a[href^="#"]').forEach((anchor) => {
    anchor.addEventListener('click', (e) => {
      const id = anchor.getAttribute('href');
      if (!id || id === '#') return;
      const target = document.querySelector<HTMLElement>(id);
      if (target) {
        e.preventDefault();
        lenis.scrollTo(target, { duration: 1.1 });
      }
    });
  });

  updateHorizontalMeasurements();
  updateScrollEffects();

  let rafId = 0;
  const raf = (time: number) => {
    lenis.raf(time);
    rafId = requestAnimationFrame(raf);
  };
  rafId = requestAnimationFrame(raf);

  return () => {
    cancelAnimationFrame(rafId);
    observer.disconnect();
    lenis.destroy();
  };
}
