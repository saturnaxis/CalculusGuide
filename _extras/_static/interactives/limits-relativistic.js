'use strict';
function momentum(beta) {
  if (!Number.isFinite(beta) || Math.abs(beta) >= 1) throw new RangeError('Require |beta| < 1');
  const s = Math.sqrt(1-beta*beta), exactError = beta*beta/(1+s);
  return {classical: beta, exact: beta/s, gamma: 1/s, exactError, classicalExcess: exactError/s, extended: beta === 0};
}
if (typeof module !== 'undefined') module.exports = {momentum};
if (typeof document !== 'undefined') {
  const slider=document.getElementById('beta');
  const x=b=>42+280*b/.95;
  function draw(){
    const b=Number(slider.value)/100,m=momentum(b);
    document.getElementById('beta-out').textContent=b.toFixed(2);
    slider.setAttribute('aria-valuetext',b.toFixed(2));
    const values=[['Classical p/(mc)',m.classical.toFixed(4)],['Relativistic p/(mc)',m.exact.toFixed(4)],['Momentum ratio',m.gamma.toFixed(4)],['Excess relative to classical',(100*m.classicalExcess).toFixed(3)+'%'],['Error relative to exact',(100*m.exactError).toFixed(3)+'%']];
    document.getElementById('stats').innerHTML=values.map(([label,value])=>`<span>${label}<strong>${value}</strong></span>`).join('')+(m.extended?'<span class="extension">At rest: ratio and errors are continuous extensions.</span>':'');
    for(const panel of [0,1]){
      const y=v=>180-160*v/(panel===0?3.2:240);
      let svg='';
      for(const v of (panel===0?[0,1,2,3]:[0,50,100,150,200])) svg+=`<path d="M42 ${y(v)}H322" stroke="var(--grid)"/><text x="36" y="${y(v)+4}" text-anchor="end" font-size="11" fill="currentColor">${v}</text>`;
      for(const t of [0,.25,.5,.75,.95]) svg+=`<path d="M${x(t)} 180v4" stroke="currentColor"/><text x="${x(t)}" y="196" text-anchor="middle" font-size="11" fill="currentColor">${t}</text>`;
      svg+='<path d="M42 20V180H322" stroke="currentColor" fill="none"/><text x="182" y="214" text-anchor="middle" font-size="12" fill="currentColor">v/c</text>';
      svg+=`<path d="M${x(b)} 20V180" stroke="currentColor" opacity=".4" stroke-dasharray="3 3"/>`;
      const series=panel===0?[['exact',1],['classical',1]]:[['classicalExcess',100],['exactError',100]];
      series.forEach(([key,scale],i)=>{const color=i?'var(--gold)':'var(--blue)',d=Array.from({length:191},(_,j)=>{const t=j*.95/190;return `${j?'L':'M'}${x(t)} ${y(momentum(t)[key]*scale)}`;}).join(' ');svg+=`<path d="${d}" stroke="${color}" stroke-width="2" stroke-dasharray="${i?'5 3':''}" fill="none"/><circle cx="${x(b)}" cy="${y(m[key]*scale)}" r="${i?3:4}" fill="${i?'var(--bg)':color}" stroke="${color}" stroke-width="1.5"/>`;});
      document.getElementById('plot'+panel).innerHTML=svg;
    }
  }
  slider.addEventListener('input',draw);document.getElementById('reset').addEventListener('click',()=>{slider.value=10;draw();});draw();
}
