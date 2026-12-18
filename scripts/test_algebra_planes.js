const assert=require("node:assert/strict");
const {vectorData,complexData,polar,direction}=require("../_extras/_static/interactives/algebra-planes.js");
const near=(x,y)=>assert.ok(Math.abs(x-y)<1e-8,[x,y].join(" != "));
let vectors=0,complex=0;
for(let a=-8;a<=8;a++)for(let b=-8;b<=8;b++)for(let c=-8;c<=8;c++)for(let d=-8;d<=8;d++){
 const v=vectorData(a/2,b/2,c/2,d/2);
 near(v.magnitude**2,((a+c)**2+(b+d)**2)/4);
 near(v.dot**2+v.cross**2,(a*a+b*b)*(c*c+d*d)/16);
 if(a+c===0&&b+d===0)assert.equal(v.phase,null);
 vectors++;
}
for(let r=0;r<=8;r++)for(let s=0;s<=8;s++)for(let a=-180;a<=180;a+=15)for(let b=-180;b<=180;b+=15){
 const v=complexData(r/4,a,s/4,b),expected=polar(r*s/16,a+b);
 near(v.x,expected[0]);near(v.y,expected[1]);near(Math.hypot(v.x,v.y),v.magnitude);
 if(r*s===0)assert.equal(v.phase,null);
 else {const p=polar(v.magnitude,v.phase);near(p[0],v.x);near(p[1],v.y);}
 complex++;
}
assert.equal(direction(-1,0),180);
assert.throws(()=>polar(-1,0),RangeError);
console.log("Algebra planes: "+vectors+" vector combinations and "+complex+" complex products passed.");
