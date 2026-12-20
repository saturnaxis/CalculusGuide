const assert=require('node:assert/strict');
const {matching,bracket}=require('../_extras/_static/interactives/limits-continuity.js');
for(let i=-8;i<=8;i++){const c=i/4,s=matching(c);assert.equal(s.right-s.left,c);assert.equal(s.value,s.right);assert.equal(s.continuous,i===0);}
for(let n=0;n<=12;n++){const s=bracket(n);assert.ok(s.a**3<=2&&s.b**3>=2);assert.equal(s.b-s.a,2**(-n));assert.equal(s.error,2**(-n-1));assert.ok(Math.abs(s.m-Math.cbrt(2))<=s.error);}
console.log('17 matching states and 13 bisection states passed');
