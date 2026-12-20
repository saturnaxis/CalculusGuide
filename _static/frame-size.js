(() => {
  window.addEventListener('message', event => {
    if (event.origin !== location.origin || !event.data || event.data.type !== 'calculus-frame-height') return;
    const height = event.data.height;
    if (!Number.isFinite(height) || height < 40 || height > 10000) return;
    for (const frame of document.querySelectorAll('iframe[data-auto-size]')) {
      if (frame.contentWindow === event.source && frame.getClientRects().length) { frame.style.height = `${Math.ceil(height)+4}px`; break; }
    }
  });
  function connect() {
    const frames = document.querySelectorAll('iframe[data-auto-size]');
    const request = frame => {
      if (frame.getClientRects().length && frame.contentWindow) {
        frame.contentWindow.postMessage({type:'calculus-frame-measure'}, location.origin);
      }
    };
    // A hidden tab has zero width. Request a fresh measurement when it becomes visible.
    const observer = new ResizeObserver(entries => {
      for (const entry of entries) if (entry.contentRect.width > 0) request(entry.target);
    });
    for (const frame of frames) {
      observer.observe(frame);
      frame.addEventListener('load', () => request(frame));
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', connect, {once:true});
  else connect();
})();
