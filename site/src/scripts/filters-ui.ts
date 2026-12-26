export function initFilterPills(
  buttonAttr: string,
  itemSelector: string,
  itemAttr: string,
  emptyStateId?: string
): void {
  const buttons = Array.from(document.querySelectorAll<HTMLButtonElement>(`[${buttonAttr}]`));
  const items = Array.from(document.querySelectorAll<HTMLElement>(itemSelector));
  const emptyState = emptyStateId ? document.getElementById(emptyStateId) : null;

  const activeClasses =
    'rounded-full px-5 py-2.5 text-sm font-medium border transition-colors duration-150 bg-black text-white border-black';
  const inactiveClasses =
    'rounded-full px-5 py-2.5 text-sm font-medium border transition-colors duration-150 bg-white text-muted border-borderSubtle hover:border-accent-primary hover:text-black';

  buttons.forEach((btn) => {
    btn.addEventListener('click', () => {
      const target = btn.getAttribute(buttonAttr) ?? 'all';

      buttons.forEach((b) => {
        const active = b === btn;
        b.setAttribute('aria-selected', String(active));
        b.className = active ? activeClasses : inactiveClasses;
      });

      let visibleCount = 0;
      items.forEach((item) => {
        const match = target === 'all' || item.getAttribute(itemAttr) === target;
        item.style.display = match ? '' : 'none';
        if (match) {
          item.classList.add('is-visible');
          visibleCount += 1;
        }
      });

      if (emptyState) {
        emptyState.classList.toggle('hidden', visibleCount > 0);
      }
    });
  });
}
