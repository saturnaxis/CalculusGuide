'use strict';
// Integer slider ticks avoid rounding ambiguity at equality.
function model(e,d) {
  if (!Number.isInteger(e)||!Number.isInteger(d)||e<1||e>30||d<1||d>20) throw new RangeError('Invalid slider ticks');
  return {epsilon:e/10,delta:d/20,bound:3*d/20,valid:3*d<=2*e};
}
if (typeof module !== 'undefined') module.exports={model};
if (typeof document !== 'undefined') {
  const $=id=>document.getElementById(id), e=$('epsilon'),d=$('delta');
  function render(){
    const m=model(+e.value,+d.value), X=x=>170+120*(x-2),Y=y=>120-30*(y-7);
    $('eout').textContent=m.epsilon.toFixed(1); $('dout').textContent=m.delta.toFixed(2);
    e.setAttribute('aria-valuetext',m.epsilon.toFixed(1)); d.setAttribute('aria-valuetext',m.delta.toFixed(2));
    $('stats').textContent=`3δ = ${m.bound.toFixed(2)}. ${m.valid?'Valid input tolerance.':'Too wide: some inputs violate the tolerance.'}`;
    $('plot').innerHTML=`<rect x="50" y="${Y(7+m.epsilon)}" width="240" height="${60*m.epsilon}" fill="#0033a0" opacity=".12"/><rect x="${X(2-m.delta)}" y="15" width="${240*m.delta}" height="210" fill="#9a5900" opacity=".15"/><path d="M50 225 V15 M50 225 H290" stroke="currentColor" fill="none"/><path d="M50 ${Y(4)} L290 ${Y(10)}" stroke="#3973c6" stroke-width="2"/><path d="M50 ${Y(7+m.epsilon)} H290 M50 ${Y(7-m.epsilon)} H290" stroke="#3973c6" stroke-dasharray="4 3"/><path d="M${X(2-m.delta)} 15 V225 M${X(2+m.delta)} 15 V225" stroke="#9a5900" stroke-dasharray="4 3"/><circle cx="170" cy="120" r="4" fill="white" stroke="#3973c6"/><g fill="currentColor" font-size="11"><text x="50" y="237">1</text><text x="166" y="237">2</text><text x="286" y="237">3</text><text x="15" y="124">7</text><text x="8" y="${Y(7+m.epsilon)+4}">7+ε</text><text x="8" y="${Y(7-m.epsilon)+4}">7−ε</text></g>`;
  }
  e.addEventListener('input',render); d.addEventListener('input',render); $('reset').addEventListener('click',()=>{e.value=15;d.value=10;render();}); render();
}
