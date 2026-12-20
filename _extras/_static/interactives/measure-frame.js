(() => {
  if (window.parent === window) return;
  let last = 0;
  function measure(force = false) {
    const height = Math.ceil(document.body.getBoundingClientRect().height);
    if (height >= 40 && (force === true || height !== last)) { last = height; window.parent.postMessage({type:'calculus-frame-height', height}, location.origin); }
  }
  if ('ResizeObserver' in window) new ResizeObserver(measure).observe(document.body);
  window.addEventListener('load', measure);
  window.addEventListener('resize', measure);
  window.addEventListener('message', event => {
    if (event.origin === location.origin && event.source === window.parent && event.data?.type === 'calculus-frame-measure') measure(true);
  });
  measure();
})();
