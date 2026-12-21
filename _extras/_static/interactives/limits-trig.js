'use strict';
function squeezeSample(distance,side){const x=side*distance;return {x,lower:-distance,upper:distance,y:x*Math.sin(1/x)};}
function approximationErrors(t){return [[Math.sin(t),t],[Math.tan(t),t],[Math.cos(t),1],[Math.cos(t),1-t*t/2]].map(([exact,approx])=>100*Math.abs(exact-approx)/Math.abs(exact));}
if(typeof module!=='undefined')module.exports={squeezeSample,approximationErrors};
if(typeof document!=='undefined'){
 const input=document.getElementById('angle'), side=document.getElementById('side'), plot=document.getElementById('plot'), stats=document.getElementById('stats'), out=document.getElementById('angle-out');
 const squeeze=document.body.dataset.mode==='squeeze';
 const text=(x,y,t)=>`<text x="${x}" y="${y}" fill="var(--fg)" font-size="12">${t}</text>`;
 function render(){
  if(squeeze){const d=10**(-3*(100-Number(input.value))/99), s=squeezeSample(d,Number(side.value));out.textContent=d.toPrecision(4);input.setAttribute('aria-valuetext',d.toPrecision(4));stats.textContent=`x = ${s.x.toPrecision(4)}; lower = ${s.lower.toPrecision(4)}; function = ${s.y.toPrecision(4)}; upper = ${s.upper.toPrecision(4)}`;
   const px=x=>170+140*x, py=y=>100-85*y;
   const paths=[-1,1].map(sign=>Array.from({length:1600},(_,i)=>{const x=sign*(.002+.998*i/1599);return `${i?'L':'M'}${px(x)},${py(x*Math.sin(1/x))}`;}).join(' '));
   plot.innerHTML=`<path d="M30 15L170 100L310 15 M30 185L170 100L310 185" stroke="var(--gold)" stroke-dasharray="5 3" fill="none"/><path d="M20 100H320 M170 10V190" stroke="var(--grid)"/>${paths.map(p=>`<path d="${p}" stroke="var(--blue)" fill="none"/>`).join('')}<line x1="${px(s.x)}" x2="${px(s.x)}" y1="${py(s.lower)}" y2="${py(s.upper)}" stroke="var(--curve)" stroke-width="3"/><circle cx="${px(s.x)}" cy="${py(s.y)}" r="4" fill="var(--curve)"/>${text(24,202,'−1')}${text(166,202,'0')}${text(306,202,'1')}${text(230,25,'|x|')}${text(230,185,'−|x|')}`;
  }else{const t=Number(input.value), errors=approximationErrors(t), names=['Sine','Tangent','Constant cosine','Quadratic cosine'];out.textContent=t.toFixed(2);stats.textContent=names.map((n,i)=>`${n}: ${errors[i].toPrecision(4)}%`).join('; ');const pos=e=>120+190*Math.max(0,Math.min(1,(Math.log10(e)+8)/10));plot.innerHTML=errors.map((e,i)=>`${text(4,30+i*40,names[i])}<rect x="120" y="${15+i*40}" width="${pos(e)-120}" height="20" fill="var(--blue)"/>`).join('')+`<line x1="272" x2="272" y1="5" y2="165" stroke="var(--gold)" stroke-dasharray="4 3"/>${text(120,185,'10⁻⁸%')}${text(260,185,'1%')}${text(295,202,'100%')}`;}
 }
 input.addEventListener('input',render);if(side)side.addEventListener('change',render);document.getElementById('reset').addEventListener('click',()=>{input.value=input.defaultValue;if(side)side.value='1';render();});render();
}
