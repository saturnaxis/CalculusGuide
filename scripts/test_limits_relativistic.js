const assert = require('node:assert/strict');
const {momentum} = require('../_extras/_static/interactives/limits-relativistic.js');
for(let i=0;i<=95;i++) {
 const b=i/100, m=momentum(b), s=Math.sqrt(1-b*b);
 assert.ok(Math.abs(m.exact-b/s)<1e-12);
 assert.ok(Math.abs(m.classicalExcess-(1/s-1))<1e-12);
 assert.ok(Math.abs(m.exactError-(1-s))<1e-12);
 assert.ok(Math.abs(m.exactError*m.gamma-m.classicalExcess)<1e-12);
 assert.equal(m.extended,i===0);
 assert.equal(momentum(-b).exact,-m.exact);
 if(i) assert.ok(m.exactError>momentum((i-1)/100).exactError);
}
assert.throws(()=>momentum(1)); assert.throws(()=>momentum(-1)); assert.throws(()=>momentum(NaN));
assert.ok(Math.abs(momentum(.6).exactError-.2)<1e-12);
assert.ok(Math.abs(momentum(.6).classicalExcess-.25)<1e-12);
console.log('96 slider states and signed velocities verified');
