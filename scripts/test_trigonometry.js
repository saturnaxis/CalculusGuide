"use strict";
const assert=require("node:assert/strict");
const {circleValues,radText,sinusoid,sinusoidStats,beats}=require("../book/_extras/_static/interactives/trigonometry.js");
const near=(a,b,tol=1e-10)=>assert.ok(Number.isFinite(a)&&Math.abs(a-b)<tol,`${a} != ${b}`);
let angleCases=0,sinusoidCases=0,beatCases=0;
for(let deg=-360;deg<=360;deg+=5){
  const v=circleValues(deg),r=circleValues(deg+360);
  near(v.sin*v.sin+v.cos*v.cos,1); near(v.sin,r.sin);near(v.cos,r.cos);
  near(v.sin,-circleValues(-deg).sin);
  near(v.cos,circleValues(-deg).cos);
  if((deg-90)%180===0) assert.equal(v.tan,null);
  else near(v.tan,v.sin/v.cos);
  angleCases++;
}
assert.equal(radText(0),"0");assert.equal(radText(45),"π/4");
assert.equal(radText(-225),"−5π/4");assert.equal(radText(360),"2π");
assert.equal(circleValues(90).tan,null);assert.equal(circleValues(-270).tan,null);
assert.equal(circleValues(180).sin,0);assert.equal(circleValues(180).cos,-1);
for(let ai=2;ai<=12;ai++)for(let fi=1;fi<=8;fi++)for(let p=-180;p<=180;p+=15)for(let qi=-4;qi<=4;qi++){
  const A=ai/4,f=fi/4,q0=qi/4,s=sinusoidStats(A,f,p,q0);
  near(s.period,1/f);near(s.omega,2*Math.PI*f);near(s.initial,sinusoid(0,A,f,p,q0));
  const shift=-p/(360*f);
  near(sinusoid(shift,A,f,p,q0),s.max);
  near(sinusoid(shift+s.period/2,A,f,p,q0),s.min);
  near(sinusoid(.37,A,f,p,q0),sinusoid(.37+s.period,A,f,p,q0));
  sinusoidCases++;
}
assert.throws(()=>sinusoid(0,1,0,0,0),RangeError);
assert.throws(()=>sinusoid(0,-1,1,0,0),RangeError);
assert.throws(()=>circleValues(NaN),RangeError);
for(let a=12;a<=24;a++)for(let b=12;b<=24;b++)for(let j=0;j<=100;j++){
  const f1=a/4,f2=b/4,t=j/25,s=beats(t,f1,f2);
  near(s.sum,2*Math.cos(Math.PI*(f2-f1)*t)*Math.cos(2*Math.PI*s.mean*t));
  assert.ok(Math.abs(s.sum)<=s.envelope+1e-10);
  near(s.beat,Math.abs(f2-f1));
  if(a===b){assert.equal(s.period,null);near(s.envelope,2);}
  else {near(s.period,1/Math.abs(f2-f1));near(s.envelope,beats(t+s.period,f1,f2).envelope);}
  beatCases++;
}
assert.throws(()=>beats(0,0,1),RangeError);
console.log(`Trig interactive models passed: ${angleCases} angles, ${sinusoidCases} sinusoid parameter combinations, ${beatCases} beat samples.`);
