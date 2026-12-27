import Lenis from 'lenis';

export function initFudaliMotion(): () => void {
  const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const appearEls = Array.from(document.querySelectorAll<HTMLElement>('[data-appear]'));
  const revealEls = Array.from(document.querySelectorAll<HTMLElement>('[data-reveal]'));

  let observer: IntersectionObserver | null = null;

  if (prefersReduced) {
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

  const lenis = prefersReduced
    ? null
    : new Lenis({
        lerp: 0.16,
        wheelMultiplier: 1.3,
        smoothWheel: true,
        syncTouch: false,
      });

  const parallaxCols = Array.from(document.querySelectorAll<HTMLElement>('[data-parallax-col]'));
  const worksCurtains = Array.from(document.querySelectorAll<HTMLElement>('[data-works-curtain]'));
  const worksImgs = Array.from(document.querySelectorAll<HTMLElement>('[data-works-img]'));
  const heroSection = document.getElementById('top');
  const heroContent = heroSection?.querySelector<HTMLElement>('[data-hero-content]') ?? null;
  const finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  const cleanups: Array<() => void> = [];

  // Wire up Fudali-style prev/next arrow buttons, drag-to-scroll, and cursor "View" badge on Selected Work carousel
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

    // Mouse drag-to-scroll (suppress link click when dragged)
    let isPointerDown = false;
    let hasDragged = false;
    let startX = 0;
    let startScrollLeft = 0;
    let savedScrollBehavior = '';

    const onPointerDown = (e: PointerEvent) => {
      if (e.pointerType !== 'mouse' || e.button !== 0) return;
      isPointerDown = true;
      hasDragged = false;
      startX = e.clientX;
      startScrollLeft = viewport.scrollLeft;
      savedScrollBehavior = viewport.style.scrollBehavior;
      viewport.style.scrollBehavior = 'auto';
      viewport.classList.remove('scroll-smooth');
    };

    const onPointerMove = (e: PointerEvent) => {
      if (!isPointerDown) return;
      const dx = e.clientX - startX;
      if (Math.abs(dx) > 6) {
        hasDragged = true;
      }
      if (hasDragged) {
        viewport.scrollLeft = startScrollLeft - dx;
      }
    };

    const endDrag = () => {
      if (!isPointerDown) return;
      isPointerDown = false;
      viewport.style.scrollBehavior = savedScrollBehavior;
      viewport.classList.add('scroll-smooth');
    };

    const onClickCapture = (e: MouseEvent) => {
      if (hasDragged) {
        e.preventDefault();
        e.stopPropagation();
        hasDragged = false;
      }
    };

    const onDragStart = (e: DragEvent) => {
      e.preventDefault();
    };

    viewport.addEventListener('pointerdown', onPointerDown);
    window.addEventListener('pointermove', onPointerMove);
    window.addEventListener('pointerup', endDrag);
    window.addEventListener('pointercancel', endDrag);
    viewport.addEventListener('click', onClickCapture, true);
    viewport.addEventListener('dragstart', onDragStart);

    // Desktop cursor-following round "View" badge over project images
    const badge = section.querySelector<HTMLElement>('[data-view-badge]');
    const badgeCleanups: Array<() => void> = [];
    if (badge && !prefersReduced && finePointer) {
      let badgeX = 0;
      let badgeY = 0;
      let targetX = 0;
      let targetY = 0;
      let badgeVisible = false;
      let badgeRaf = 0;

      const renderBadge = () => {
        badgeX += (targetX - badgeX) * 0.22;
        badgeY += (targetY - badgeY) * 0.22;
        const scale = badgeVisible ? 1 : 0.7;
        badge.style.transform = `translate3d(${badgeX.toFixed(1)}px, ${badgeY.toFixed(1)}px, 0) translate(-50%, -50%) scale(${scale})`;
        badge.style.opacity = badgeVisible ? '1' : '0';

        if (Math.abs(targetX - badgeX) > 0.5 || Math.abs(targetY - badgeY) > 0.5) {
          badgeRaf = requestAnimationFrame(renderBadge);
        } else {
          badgeRaf = 0;
        }
      };

      const imgWraps = Array.from(section.querySelectorAll<HTMLElement>('[data-works-img-wrap]'));
      imgWraps.forEach((wrap) => {
        const onEnter = (e: PointerEvent) => {
          badgeVisible = true;
          badgeX = targetX = e.clientX;
          badgeY = targetY = e.clientY;
          badge.style.transition = 'opacity 0.2s var(--ease-fudali)';
          renderBadge();
        };
        const onMove = (e: PointerEvent) => {
          targetX = e.clientX;
          targetY = e.clientY;
          if (!badgeRaf) badgeRaf = requestAnimationFrame(renderBadge);
        };
        const onLeave = () => {
          badgeVisible = false;
          renderBadge();
        };
        wrap.addEventListener('pointerenter', onEnter);
        wrap.addEventListener('pointermove', onMove);
        wrap.addEventListener('pointerleave', onLeave);
        badgeCleanups.push(() => {
          wrap.removeEventListener('pointerenter', onEnter);
          wrap.removeEventListener('pointermove', onMove);
          wrap.removeEventListener('pointerleave', onLeave);
        });
      });

      badgeCleanups.push(() => {
        if (badgeRaf) cancelAnimationFrame(badgeRaf);
      });
    }

    cleanups.push(() => {
      prevBtn.removeEventListener('click', onPrev);
      nextBtn.removeEventListener('click', onNext);
      viewport.removeEventListener('scroll', updateButtons);
      window.removeEventListener('resize', updateButtons);
      viewport.removeEventListener('pointerdown', onPointerDown);
      window.removeEventListener('pointermove', onPointerMove);
      window.removeEventListener('pointerup', endDrag);
      window.removeEventListener('pointercancel', endDrag);
      viewport.removeEventListener('click', onClickCapture, true);
      viewport.removeEventListener('dragstart', onDragStart);
      badgeCleanups.forEach((fn) => fn());
    });
  });

  let lastY = -1;

  const updateScrollEffects = (force = false) => {
    const currentY = window.scrollY;
    if (!force && Math.abs(currentY - lastY) < 0.1) return;
    lastY = currentY;

    const vh = window.innerHeight || 1;

    if (!prefersReduced) {
      if (heroSection && heroContent) {
        const heroH = Math.max(1, heroSection.offsetHeight);
        const progress = Math.min(1, Math.max(0, currentY / heroH));
        const scale = 1 - progress * 0.06;
        const opacity = 1 - progress * 0.6;
        heroContent.style.transform = `scale(${scale.toFixed(4)})`;
        heroContent.style.opacity = opacity.toFixed(3);
      }

      parallaxCols.forEach((col) => {
        const speed = Number(col.dataset.parallaxSpeed ?? '0');
        const rect = col.getBoundingClientRect();
        const centerOffset = (rect.top + rect.height / 2 - vh / 2) / vh;
        const y = centerOffset * speed * 140;
        col.style.setProperty('--parallax-y', `${y.toFixed(2)}px`);
      });
    }

    // Scroll through builds: sits flat (0px radius) while viewing, then smoothly rounds
    // (0px -> 48px), insets slightly (1 -> 0.94), and frosts/blurs its backdrop as you scroll past.
    worksCurtains.forEach((curtain) => {
      const rect = curtain.getBoundingClientRect();
      const total = Math.max(1, rect.height);
      // Ramp smoothly 0 -> 1 as soon as the section enters view (so the rounded
      // frosted card effect is visible right as you land on it and as you scroll past).
      const through = Math.min(1, Math.max(0, (vh * 0.75 - rect.top) / (vh * 0.65)));
      const radius = through * 48;
      const scale = 1 - through * 0.04;
      curtain.style.borderRadius = `${radius.toFixed(1)}px`;
      curtain.style.transform = `scale(${scale.toFixed(4)})`;

      const bg = curtain.querySelector<HTMLElement>('[data-works-bg]');
      if (bg) {
        const blurPx = through * 20;
        const alpha = 1 - through * 0.12;
        bg.style.backdropFilter = `blur(${blurPx.toFixed(1)}px) saturate(160%)`;
        bg.style.setProperty('-webkit-backdrop-filter', `blur(${blurPx.toFixed(1)}px) saturate(160%)`);
        bg.style.backgroundColor = `rgba(223, 225, 234, ${alpha.toFixed(3)})`;
      }

      const cards = curtain.querySelectorAll<HTMLElement>('[data-works-card]');
      cards.forEach((card) => {
        card.style.transform = '';
        card.style.opacity = '';
      });

      const entry = Math.min(1, Math.max(0, (vh - rect.top) / (vh * 0.75)));
      const settleY = (1 - entry) * -6;
      const settleScale = 1 + (1 - entry) * 0.025;
      worksImgs.forEach((img) => {
        if (!curtain.contains(img)) return;
        img.style.transform = `translate3d(0, ${settleY.toFixed(2)}px, 0) scale(${settleScale.toFixed(4)})`;
      });
    });
  };

  const onScroll = () => updateScrollEffects(false);
  const onResize = () => updateScrollEffects(true);

  lenis?.on('scroll', onScroll);
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onResize, { passive: true });

  document.querySelectorAll<HTMLAnchorElement>('a[href^="#"]').forEach((anchor) => {
    const onAnchorClick = (e: MouseEvent) => {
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
    };
    anchor.addEventListener('click', onAnchorClick);
    cleanups.push(() => anchor.removeEventListener('click', onAnchorClick));
  });

  updateScrollEffects(true);

  let rafId = 0;
  if (lenis) {
    const raf = (time: number) => {
      lenis.raf(time);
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
