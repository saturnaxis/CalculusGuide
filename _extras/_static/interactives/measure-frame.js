(() => {
  if (window.parent === window) return;
  let last = 0;
  function measure() {
    const height = Math.ceil(document.body.getBoundingClientRect().height);
    if (height !== last) { last = height; window.parent.postMessage({type:'calculus-frame-height', height}, location.origin); }
  }
  if ('ResizeObserver' in window) new ResizeObserver(measure).observe(document.body);
  window.addEventListener('load', measure);
  window.addEventListener('resize', measure);
  measure();
})();
