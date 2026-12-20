'use strict';
function matching(c){return {left:2,right:2+c,value:2+c,continuous:c===0};}
function bracket(n){let a=1,b=2;for(let i=0;i<n;i++){const m=(a+b)/2;if(m**3-2>0)b=m;else a=m;}return {a,b,m:(a+b)/2,error:(b-a)/2};}
if(typeof module!=='undefined')module.exports={matching,bracket};
if(typeof document!=='undefined')document.addEventListener('DOMContentLoaded',()=>{
 const piece=document.body.dataset.mode==='piecewise-continuity',input=document.getElementById('value'),plot=document.getElementById('plot'),stats=document.getElementById('stats');
 function update(){const v=Number(input.value), X=x=>piece?180+65*x:50+260*(x-1),Y=y=>piece?180-25*y:160-23*y;
 const line=(x,y,u,w,color='var(--blue)')=>`<path d="M${X(x)} ${Y(y)} L${X(u)} ${Y(w)}" stroke="${color}" stroke-width="2.5" fill="none"/>`;
 const dot=(x,y,closed=true)=>`<circle cx="${X(x)}" cy="${Y(y)}" r="4" stroke="var(--blue)" stroke-width="2" fill="${closed?'var(--blue)':'var(--bg)'}"/>`;
 let content='';
 if(piece){const s=matching(v);content=line(-2,0,0,s.left)+line(0,s.right,2,4+v)+dot(0,s.left,false)+dot(0,s.value);stats.textContent=`Left limit = ${s.left}; right limit = ${s.right}; f(0) = ${s.value}. ${s.continuous?'Continuous':'Jump discontinuity'}.`;}
 else{const s=bracket(v);content=`<rect x="${X(s.a)}" y="15" width="${X(s.b)-X(s.a)}" height="175" fill="var(--gold)" opacity=".18"/><path d="M${Array.from({length:201},(_,i)=>{const x=1+i/200;return `${X(x)} ${Y(x**3-2)}`;}).join(' L')}" stroke="var(--blue)" stroke-width="2.5" fill="none"/>`+dot(s.a,s.a**3-2)+dot(s.b,s.b**3-2);stats.textContent=`Bracket [${s.a}, ${s.b}]; midpoint ${s.m}; guaranteed error ≤ ${s.error}.`;}
 plot.innerHTML=`<path d="M50 15 V190 H310 M50 ${Y(0)} H310" stroke="currentColor" fill="none"/>${content}${(piece?[-2,-1,0,1,2]:[1,1.25,1.5,1.75,2]).map(x=>`<text x="${X(x)}" y="205" text-anchor="middle" font-size="11" fill="currentColor">${x}</text>`).join('')}${(piece?[0,2,4,6]:[-1,0,2,4,6]).map(y=>`<text x="44" y="${Y(y)+3}" text-anchor="end" font-size="11" fill="currentColor">${y}</text>`).join('')}<text x="180" y="219" text-anchor="middle" font-size="11" fill="currentColor">x</text><text x="55" y="12" font-size="11" fill="currentColor">f(x)</text>`;
 document.getElementById('readout').textContent=String(v);
 }
 input.addEventListener('input',update);document.getElementById('reset').addEventListener('click',()=>{input.value=piece?1:2;update();});update();
});
