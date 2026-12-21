'use strict';
function massBounds(n) {
  if (!Number.isInteger(n) || n<1 || n>100) throw new RangeError('Require integer n from 1 to 100');
  return {width:3/n, lower:10.5-4.5/n, upper:10.5+4.5/n, limit:10.5, gap:9/n};
}
if (typeof module !== 'undefined') module.exports={massBounds};
if (typeof document !== 'undefined') {
  const slider=document.getElementById('n');
  function draw(){
    const n=Number(slider.value),m=massBounds(n);
    document.getElementById('n-out').textContent=n;
    const values=[['Lower mass',m.lower,'kg'],['Upper mass',m.upper,'kg'],['Limiting mass',m.limit,'kg'],['Bound width',m.gap,'kg'],['Segment width',m.width,'m']];
    document.getElementById('stats').innerHTML=values.map(([label,value,unit])=>`<span>${label}<strong>${value.toFixed(3)} ${unit}</strong></span>`).join('');
    for(const right of [0,1]){
      const x=t=>42+280*t/3,y=v=>180-30*v,w=280/n,color=right?'var(--gold)':'var(--blue)';let svg='';
      for(let v=0;v<=5;v++)svg+=`<path d="M42 ${y(v)}H322" stroke="var(--grid)"/><text x="36" y="${y(v)+4}" text-anchor="end" font-size="11" fill="currentColor">${v}</text>`;
      for(let j=0;j<n;j++){const h=30*(2+3*(j+right)/n);svg+=`<rect x="${42+j*w}" y="${180-h}" width="${w}" height="${h}" fill="${color}" fill-opacity=".25" stroke="${color}" stroke-width="${n>40?.35:.8}"/>`;}
      svg+=`<path d="M42 ${y(2)}L322 ${y(5)}" stroke="currentColor" stroke-width="2" fill="none"/><path d="M42 20V180H322" stroke="currentColor" fill="none"/>`;
      for(const t of [0,1,2,3])svg+=`<path d="M${x(t)} 180v4" stroke="currentColor"/><text x="${x(t)}" y="196" text-anchor="middle" font-size="11" fill="currentColor">${t}</text>`;
      svg+='<text x="182" y="214" text-anchor="middle" font-size="12" fill="currentColor">Position (m)</text>';
      document.getElementById('plot'+right).innerHTML=svg;
    }
  }
  slider.addEventListener('input',draw);document.getElementById('reset').addEventListener('click',()=>{slider.value=6;draw();});draw();
}
