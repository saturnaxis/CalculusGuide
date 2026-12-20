const assert=require('node:assert/strict');
const {squeezeSample,approximationErrors}=require('../_extras/_static/interactives/limits-trig.js');
for(let i=1;i<=100;i++){const d=10**(-3*(100-i)/99);for(const side of [-1,1]){const s=squeezeSample(d,side);assert.equal(Math.sign(s.x),side);assert.ok(s.lower<=s.y&&s.y<=s.upper);}}
for(let i=1;i<=80;i++){const t=i/100,e=approximationErrors(t);assert.ok(e.every(x=>Number.isFinite(x)&&x>=0));assert.ok(e[3]<e[2]);assert.ok(e[1]<=100*(1-Math.cos(t))+1e-10);}
console.log('200 squeeze samples and 80 approximation states passed');
