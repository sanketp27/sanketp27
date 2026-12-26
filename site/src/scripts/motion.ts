import Lenis from 'lenis';

export function initFudaliMotion(): () => void {
  const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Reveal all immediate appear elements right away if reduced motion is enabled
  const appearEls = Array.from(document.querySelectorAll<HTMLElement>('[data-appear]'));
  const revealEls = Array.from(document.querySelectorAll<HTMLElement>('[data-reveal]'));

  if (prefersReduced) {
    appearEls.forEach((el) => el.classList.add('is-visible'));
    revealEls.forEach((el) => el.classList.add('is-visible'));
    return () => {};
  }

  // Trigger hero/nav entrance choreography on next frame
  requestAnimationFrame(() => {
    requestAnimationFrame(() => {
      appearEls.forEach((el) => el.classList.add('is-visible'));
    });
  });

  // Below-the-fold scroll reveals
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

  // Smooth scrolling via Lenis (matching Fudali Studio reference)
  const lenis = new Lenis({
    lerp: 0.1,
    smoothWheel: true,
    syncTouch: false,
  });

  // Scroll-linked tracks & parallax columns
  const tracks = Array.from(document.querySelectorAll<HTMLElement>('[data-scroll-track]'));
  const parallaxCols = Array.from(document.querySelectorAll<HTMLElement>('[data-parallax-col]'));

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
      const y = centerOffset * speed * 100;
      col.style.setProperty('--parallax-y', `${y.toFixed(2)}px`);
    });
  };

  let rafId = 0;
  const raf = (time: number) => {
    lenis.raf(time);
    updateScrollEffects();
    rafId = requestAnimationFrame(raf);
  };
  updateScrollEffects();
  rafId = requestAnimationFrame(raf);

  return () => {
    cancelAnimationFrame(rafId);
    observer.disconnect();
    lenis.destroy();
  };
}
