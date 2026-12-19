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
