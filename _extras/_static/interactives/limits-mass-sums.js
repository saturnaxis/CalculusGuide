'use strict';
function massBounds(n) {
  if (!Number.isInteger(n) || n<1 || n>100) throw new RangeError('Require integer n from 1 to 100');
  return {width:3/n, lower:10.5-4.5/n, upper:10.5+4.5/n, limit:10.5, gap:9/n};
}
if (typeof module !== 'undefined') module.exports={massBounds};
if (typeof document !== 'undefined') {
  const slider=document.getElementById('n'), plot=document.getElementById('plot');
  function draw() {
    const n=Number(slider.value), m=massBounds(n);
    document.getElementById('n-out').textContent=n;
    document.getElementById('stats').innerHTML=`Segment width: ${m.width.toFixed(3)} m<br>Lower mass: ${m.lower.toFixed(3)} kg<br>Upper mass: ${m.upper.toFixed(3)} kg<br>Limiting mass: ${m.limit.toFixed(3)} kg<br>Bound width: ${m.gap.toFixed(3)} kg`;
    let svg='';
    for (const right of [false,true]) {
      const base=right?260:125, w=275/n, color=right?'#9a5900':'#0033a0';
      svg+=`<text x="45" y="${base-111}" font-size="11" fill="currentColor">${right?'Right':'Left'} endpoints · density (kg/m)</text>`;
      for(let j=0;j<n;j++) {
        const h=18*(2+3*(j+Number(right))/n);
        svg+=`<rect x="${45+j*w}" y="${base-h}" width="${w}" height="${h}" fill="${color}" fill-opacity=".25" stroke="${color}" stroke-width=".5"/>`;
      }
      svg+=`<path d="M45 ${base-36}L320 ${base-90}" stroke="currentColor" stroke-width="2" fill="none"/><path d="M45 ${base-100}V${base}H320" stroke="currentColor" fill="none"/><g font-size="10" fill="currentColor"><text x="38" y="${base-87}" text-anchor="end">5</text><text x="38" y="${base-33}" text-anchor="end">2</text><text x="45" y="${base+12}">0</text><text x="320" y="${base+12}" text-anchor="end">3 m</text></g>`;
    }
    plot.innerHTML=svg;
  }
  slider.addEventListener('input',draw); document.getElementById('reset').addEventListener('click',()=>{slider.value=6;draw();}); draw();
}
