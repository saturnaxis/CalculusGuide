'use strict';
function poleSample(d,side,n){const x=side*d;return {x,y:1/x**n};}
function farError(r){return 100*Math.expm1(1.5*Math.log1p(1/r**2));}
if(typeof module!=='undefined')module.exports={poleSample,farError};
if(typeof document!=='undefined')document.addEventListener('DOMContentLoaded',()=>{
 const mode=document.body.dataset.mode, slider=document.getElementById('distance'), side=document.getElementById('side'), power=document.getElementById('power'), stats=document.getElementById('stats'), plot=document.getElementById('plot');
 function update(){const u=Number(slider.value)/100, pole=mode==='pole', d=pole?10**(-3*u):10**(2*u), n=Number(power?.value||1), s=Number(side?.value||1), sample=poleSample(d,s,n); document.getElementById('distance-out').textContent=d.toPrecision(4); slider.setAttribute('aria-valuetext',d.toPrecision(4));
 const X=x=>pole?170+45*x:40+135*Math.log10(x), Y=y=>pole?100-10*y:30+40*(2-Math.log10(y));
 const paths=pole?[-1,1].map(sign=>Array.from({length:300},(_,i)=>{const x=sign*(.001+2.999*i/299);return `${X(x)},${Y(1/x**n)}`;})): [Array.from({length:300},(_,i)=>{const r=10**(2*i/299);return `${X(r)},${Y(farError(r))}`;})];
 const px=X(pole?sample.x:d), py=Y(pole?sample.y:farError(d));
 plot.innerHTML=`<defs><clipPath id="clip"><rect x="35" y="10" width="285" height="180"/></clipPath></defs><path d="M35 10 V190 H320" fill="none" stroke="currentColor"/><g clip-path="url(#clip)"><path d="${pole?'M170 10 V190 M35 100 H320':'M35 110 H320'}" stroke="#aa5200" stroke-dasharray="5 4"/>${paths.map(p=>`<path d="M${p.join(' L')}" fill="none" stroke="currentColor" stroke-width="2"/>`).join('')}${py>=10&&py<=190?`<circle cx="${px}" cy="${py}" r="5" fill="#aa5200"/>`:``}</g>${(pole?[-8,-4,0,4,8]:[.01,.1,1,10,100]).map(v=>`<text x="32" y="${Y(v)+3}" text-anchor="end" font-size="9" fill="currentColor">${v}</text>`).join('')}${(pole?[-3,-2,-1,0,1,2,3]:[1,10,100]).map(v=>`<text x="${X(v)}" y="200" text-anchor="middle" font-size="9" fill="currentColor">${v}</text>`).join('')}<text x="170" y="214" text-anchor="middle" fill="currentColor" font-size="12">${pole?'x (linear scale)':'r/a (log scale)'}</text><text x="45" y="22" fill="currentColor" font-size="12">${pole?'f(x)':'Error (%)'}</text>`;
 stats.textContent=pole?`x = ${sample.x.toPrecision(4)}; f(x) = ${sample.y.toPrecision(5)}${py<10||py>190?' (outside plot range)':''}`:`Relative error: ${farError(d).toPrecision(5)}%; ${farError(d)<=1?'within':'above'} 1% tolerance`;
 }
 [slider,side,power].filter(Boolean).forEach(el=>el.addEventListener('input',update)); document.getElementById('reset').addEventListener('click',()=>{slider.value=50;if(side)side.value=1;if(power)power.value=1;update();});update();
});
