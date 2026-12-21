const assert=require('assert');
const {massBounds}=require('../_extras/_static/interactives/limits-mass-sums.js');
let prev={lower:-Infinity,upper:Infinity};
for(let n=1;n<=100;n++) {
 const m=massBounds(n), dx=3/n;
 let lo=0,hi=0;
 for(let j=0;j<n;j++){lo+=dx*(2+j*dx);hi+=dx*(2+(j+1)*dx);}
 assert(Math.abs(lo-m.lower)<1e-10 && Math.abs(hi-m.upper)<1e-10);
 assert(m.lower<=m.limit && m.limit<=m.upper);
 assert(m.lower>prev.lower && m.upper<prev.upper);
 assert(Math.abs(m.upper-m.lower-m.gap)<1e-10);prev=m;
}
for(const n of [0,101,1.5,NaN,Infinity,'6']) assert.throws(()=>massBounds(n),RangeError);
assert.strictEqual(massBounds(6).lower,9.75);assert.strictEqual(massBounds(6).upper,11.25);
console.log('Mass sums: 100 integer states passed');
