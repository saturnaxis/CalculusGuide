const assert=require('node:assert/strict');
const {model}=require('../_extras/_static/interactives/limits-epsilon-delta.js');
for(let e=1;e<=30;e++)for(let d=1;d<=20;d++){
 const m=model(e,d); assert.equal(m.valid,3*d<=2*e);
 if(m.valid) assert.ok(3*d<=2*e); else {const h=(3*d+2*e)/120; assert.ok(h<d/20 && 3*h>e/10);}
}
assert.equal(model(15,10).valid,true); assert.throws(()=>model(0,1));
console.log('600 epsilon-delta states verified');
