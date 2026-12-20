(() => {
  function connectSidebarControls() {
    for (const side of ['primary', 'secondary']) {
      const dialog = document.getElementById(`pst-${side}-sidebar-modal`);
      const [themeTrigger, ...additionalTriggers] =
        document.querySelectorAll(`button.${side}-toggle`);
      if (!dialog || !themeTrigger) continue;

      // PyData binds its drawer to the first trigger. Sphinx Book Theme adds
      // article-header copies and can hide that first trigger at narrow widths.
      // Reuse the native handler so dialog dismissal, focus return, and the
      // desktop primary-sidebar toggle follow the theme's own behavior.
      for (const trigger of additionalTriggers) {
        trigger.addEventListener('click', event => {
          event.preventDefault();
          trigger.focus({ preventScroll: true });
          themeTrigger.click();
        });
      }

      // A section link keeps readers on the current page. Dismiss the drawer
      // before following the fragment so it does not cover the destination.
      dialog.addEventListener('click', event => {
        const link = event.target.closest('a[href^="#"]');
        if (dialog.open && link && link.hash && !event.defaultPrevented &&
            event.button === 0 && !event.metaKey && !event.ctrlKey &&
            !event.shiftKey && !event.altKey) {
          dialog.close();
        }
      });
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', connectSidebarControls, { once: true });
  } else {
    connectSidebarControls();
  }
})();

// Suppress duplicate desktop controls only while their sidebar equivalents
// are actually visible. Keep the theme's search dialog and mobile drawers.
(() => {
  function connectNavigationEconomy() {
    const root = document.documentElement;
    const desktop = window.matchMedia('(min-width: 1200px)');
    const primary = document.querySelector('.bd-sidebar-primary');
    const secondary = document.querySelector('.bd-sidebar-secondary');
    const header = document.querySelector('.bd-header');
    const visible = element => {
      if (!element || !element.getClientRects().length) return false;
      const rect = element.getBoundingClientRect();
      return rect.width > 0 && rect.height > 0 && rect.right > 0 &&
        rect.left < window.innerWidth && getComputedStyle(element).visibility === 'visible';
    };
    function update() {
      const search = primary?.querySelector('.search-button-field, .search-button');
      const hasSearch = desktop.matches && visible(search);
      root.classList.toggle('cg-sidebar-search-visible', hasSearch);
      root.classList.toggle('cg-contents-visible', desktop.matches && visible(secondary?.querySelector('nav')));
      // Do not remove a header containing other usable controls. Temporarily
      // reveal it for measurement, in case a resize exposes new controls.
      root.classList.remove('cg-empty-header');
      const other = header && [...header.querySelectorAll('button, a[href], input, select, [role="button"]')]
        .some(el => !el.closest('.search-button-field, .search-button, .search-button__wrapper') && visible(el));
      root.classList.toggle('cg-empty-header', Boolean(hasSearch && header && !other));
    }
    let scheduled = false;
    function schedule() {
      if (scheduled) return;
      scheduled = true;
      requestAnimationFrame(() => { scheduled = false; update(); });
    }
    desktop.addEventListener('change', schedule);
    window.addEventListener('resize', schedule);
    const observer = new ResizeObserver(schedule);
    for (const sidebar of [primary, secondary]) if (sidebar) observer.observe(sidebar);
    document.addEventListener('click', event => {
      if (event.target.closest('.primary-toggle, .secondary-toggle')) schedule();
    });
    update();
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', connectNavigationEconomy, { once: true });
  } else {
    connectNavigationEconomy();
  }
})();
