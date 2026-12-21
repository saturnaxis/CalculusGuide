'use strict';
function momentum(beta) {
  if (!Number.isFinite(beta) || Math.abs(beta) >= 1) throw new RangeError('Require |beta| < 1');
  const s = Math.sqrt(1-beta*beta), exactError = beta*beta/(1+s);
  return {classical: beta, exact: beta/s, gamma: 1/s, exactError, classicalExcess: exactError/s, extended: beta === 0};
}
if (typeof module !== 'undefined') module.exports = {momentum};
if (typeof document !== 'undefined') {
  const slider = document.getElementById('beta'), plot = document.getElementById('plot');
  const x = b => 45+275*b/.95;
  const y = (v, panel) => panel === 0 ? 102-76*v/3.1 : 225-76*v/230;
  function draw() {
    const b = Number(slider.value)/100, m = momentum(b);
    document.getElementById('beta-out').textContent = b.toFixed(2);
    document.getElementById('stats').innerHTML = `Classical p/(mc): ${m.classical.toFixed(4)}<br>Relativistic p/(mc): ${m.exact.toFixed(4)}<br>Momentum ratio: ${m.gamma.toFixed(4)}<br>Excess relative to classical: ${(100*m.classicalExcess).toFixed(3)}%<br>Error relative to exact: ${(100*m.exactError).toFixed(3)}%${m.extended ? '<br>At rest: ratio and errors are continuous extensions.' : ''}`;
    let svg = '<g fill="currentColor" font-size="10"><text x="45" y="13">Normalized momentum p/(mc)</text><text x="45" y="137">Relative error (%)</text><text x="45" y="244">0</text><text x="290" y="244">0.95</text><text x="160" y="244">v/c</text></g>';
    const series = [[0,'exact',1,'#0033a0',''],[0,'classical',1,'#9a5900','5 3'],[1,'classicalExcess',100,'#0033a0',''],[1,'exactError',100,'#9a5900','5 3']];
    for (const panel of [0,1]) {
      const bottom = panel===0?102:225, top=bottom-76;
      svg += `<path d="M45 ${top}V${bottom}H320" stroke="currentColor" fill="none"/><text x="40" y="${top+3}" text-anchor="end" font-size="10" fill="currentColor">${panel===0?'3.1':'230'}</text><text x="40" y="${bottom}" text-anchor="end" font-size="10" fill="currentColor">0</text>`;
    }
    for (const [panel,key,scale,color,dash] of series) {
      const d = Array.from({length:191},(_,i)=>{const t=i*.95/190;return `${i?'L':'M'}${x(t)} ${y(momentum(t)[key]*scale,panel)}`;}).join(' ');
      svg += `<path d="${d}" stroke="${color}" stroke-width="2" stroke-dasharray="${dash}" fill="none"/><circle cx="${x(b)}" cy="${y(m[key]*scale,panel)}" r="3" fill="${color}"/>`;
    }
    svg += '<g font-size="9" fill="currentColor"><text x="50" y="115">Solid: relativistic · Dashed: classical</text><text x="50" y="236">Solid: excess · Dashed: exact-reference error</text></g>';
    plot.innerHTML=svg;
  }
  slider.addEventListener('input',draw); document.getElementById('reset').addEventListener('click',()=>{slider.value=10;draw();}); draw();
}
