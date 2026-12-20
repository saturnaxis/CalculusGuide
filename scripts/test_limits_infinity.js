const assert=require('node:assert/strict');
const {poleSample,farError}=require('../_extras/_static/interactives/limits-infinity.js');
for(let i=0;i<=100;i++){let d=10**(-3*i/100);for(let side of [-1,1])for(let n of [1,2]){let p=poleSample(d,side,n);assert.equal(Math.sign(p.y),side**n);assert.ok(Math.abs(p.y)>=1);}}
for(let i=0;i<100;i++){let r=10**(2*i/100);assert.ok(farError(r)>farError(r*1.01));assert.ok(Math.abs(farError(r)-100*((1+1/r**2)**1.5-1))<1e-10);}
console.log('404 pole states and 100 far-field states passed');
