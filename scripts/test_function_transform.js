const assert=require("node:assert/strict");
const {evaluate,mapPoint}=require("../book/_extras/_static/interactives/function-transform.js");
const near=(a,b)=>assert.ok(Math.abs(a-b)<1e-10,`${a} != ${b}`);
near(evaluate("square",1,-1,2,1,3),3);
near(evaluate("square",2,-1,2,1,3),-1);
near(evaluate("cube",2,1,-1,0,0),-8);
near(evaluate("abs",-2,2,0.5,0,1),3);
for(const family of ["square","abs","cube"])
for(const A of [-2,-1,-.5,.5,1,2])
for(const B of [-2,-1,-.5,.5,1,2])
for(const h of [-3,0,3])
for(const k of [-3,0,3]){
  const [x,y]=mapPoint(family,1,A,B,h,k);
  near(x,h+1/B);near(y,A+k);
  for(const v of [-5,0,5]) assert.ok(Number.isFinite(evaluate(family,v,A,B,h,k)));
}
assert.throws(()=>evaluate("square",0,1,0,0,0));
assert.throws(()=>evaluate("bad",0,1,1,0,0));
console.log("Function transformation tests passed (972 parameter combinations).");
