'use strict';
function limitSample(side, exponent, assigned) {
  const distance = 10 ** (-exponent);
  const x = 2 + side * distance;
  return {distance, x, y: x + 2, assigned: assigned === 'undefined' ? null : Number(assigned)};
}
if (typeof module !== 'undefined') module.exports = {limitSample};
if (typeof document !== 'undefined') {
  const $ = id => document.getElementById(id);
  function render() {
    const s = limitSample(Number($('side').value), Number($('distance').value), $('assigned').value);
    $('distance-out').textContent = String(s.distance);
    $('distance').setAttribute('aria-valuetext', String(s.distance));
    $('sample').setAttribute('cx', 40 + 70*s.x);
    $('sample').setAttribute('cy', 195 - 30*s.y);
    $('assigned-point').setAttribute('visibility', s.assigned === null ? 'hidden' : 'visible');
    if (s.assigned !== null) $('assigned-point').setAttribute('cy', 195 - 30*s.assigned);
    $('sample-out').textContent = `x = ${s.x.toFixed(3)}, f(x) = ${s.y.toFixed(3)}`;
    $('target-out').textContent = `f(2) = ${s.assigned === null ? 'undefined' : s.assigned}; limit = 4`;
  }
  for (const id of ['side','distance','assigned']) $(id).addEventListener('input',render);
  $('reset').addEventListener('click',()=>{ $('side').value='-1'; $('distance').value='0'; $('assigned').value='1'; render(); });
  render();
  try {
    const host=window.parent.document.documentElement;
    const sync=()=>{const theme=host.getAttribute('data-theme');if(theme==='light'||theme==='dark')document.documentElement.dataset.theme=theme;else delete document.documentElement.dataset.theme;};
    if(window.parent!==window){sync();new MutationObserver(sync).observe(host,{attributes:true,attributeFilter:['data-theme']});}
  } catch (_) { /* Cross-origin embedding uses the system theme. */ }
}
