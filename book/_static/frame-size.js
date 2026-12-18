(() => {
  window.addEventListener('message', event => {
    if (event.origin !== location.origin || !event.data || event.data.type !== 'calculus-frame-height') return;
    const height = event.data.height;
    if (!Number.isFinite(height) || height < 40 || height > 10000) return;
    for (const frame of document.querySelectorAll('iframe[data-auto-size]')) {
      if (frame.contentWindow === event.source) { frame.style.height = `${Math.ceil(height)+4}px`; break; }
    }
  });
})();
