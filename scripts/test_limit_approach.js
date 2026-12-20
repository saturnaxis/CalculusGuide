const assert = require('node:assert/strict');
const {limitSample} = require('../_extras/_static/interactives/limit-approach.js');
for (const side of [-1,1]) for (let n=0;n<=3;n++) for (const value of ['1','4','undefined']) {
  const s=limitSample(side,n,value);
  assert.equal(Math.sign(s.x-2),side);
  assert.ok(Math.abs(Math.abs(s.y-4)-10**(-n))<1e-12);
  assert.equal(s.assigned,value==='undefined'?null:Number(value));
}
console.log('24 limit sample combinations passed');
