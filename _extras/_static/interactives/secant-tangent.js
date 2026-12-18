"use strict";
const svg = document.getElementById("graph");
const slider = document.getElementById("h");
const NS = "http://www.w3.org/2000/svg";
const sx = x => 45 + (x + 1.5) * 105;
const sy = y => 263 - y * 30;
function item(tag, attrs, label) {
  const e = document.createElementNS(NS, tag);
  Object.entries(attrs).forEach(([k,v]) => e.setAttribute(k,v));
  if (label !== undefined) e.textContent = label;
  svg.appendChild(e); return e;
}
function line(x1,y1,x2,y2,stroke,width=1,dash="") {
  return item("line",{x1:sx(x1),y1:sy(y1),x2:sx(x2),y2:sy(y2),stroke,"stroke-width":width,"stroke-dasharray":dash});
}
function draw(){
  const h = Number(slider.value);
  svg.replaceChildren();
  // Plot ranges: -1.5 <= x <= 3, -1 <= y <= 8.
  for(let x=-1;x<=3;x++){
    line(x,-1,x,8,"var(--grid)");
    item("text",{x:sx(x),y:sy(0)+16,fill:"var(--fg)","font-size":11,"text-anchor":"middle"},String(x));
  }
  for(let y=0;y<=8;y++){
    line(-1.5,y,3,y,"var(--grid)");
    if(y) item("text",{x:sx(0)-9,y:sy(y)+4,fill:"var(--fg)","font-size":11,"text-anchor":"end"},String(y));
  }
  line(-1.5,0,3,0,"var(--fg)",1.5); line(0,-1,0,8,"var(--fg)",1.5);
  item("text",{x:sx(3),y:sy(0)-6,fill:"var(--fg)","font-size":12},"x");
  item("text",{x:sx(0)+8,y:sy(8),fill:"var(--fg)","font-size":12},"y");
  const pts=[];
  for(let x=-1.5;x<=Math.sqrt(8);x+=0.025) pts.push([sx(x),sy(x*x)].join(","));
  item("polyline",{points:pts.join(" "),stroke:"var(--curve)","stroke-width":3,fill:"none"});
  // Clip analytic lines to plot extent.
  function through(m,color,dash=""){
    const x0=Math.max(-1.5,1+(-1-1)/m),x1=Math.min(3,1+(8-1)/m);
    line(x0,1+m*(x0-1),x1,1+m*(x1-1),color,2.5,dash);
  }
  through(2,"var(--blue)","8 5");
  if(Math.abs(h)>1e-9){
    through(2+h,"var(--gold)");
    item("circle",{cx:sx(1+h),cy:sy((1+h)**2),r:4.5,fill:"var(--gold)"});
  }
  item("circle",{cx:sx(1),cy:sy(1),r:5,fill:"var(--fg)",stroke:"var(--bg)","stroke-width":1});
  document.getElementById("increment").textContent=h.toFixed(2);
  document.getElementById("sec").textContent=Math.abs(h)<1e-9?"undefined":(2+h).toFixed(2);
  slider.setAttribute("aria-valuetext",h.toFixed(2));
  svg.setAttribute("aria-label",Math.abs(h)<1e-9?"At h=0 the secant is undefined; the tangent slope is 2.":`Secant slope ${(2+h).toFixed(2)}; tangent slope 2.`);
}
slider.addEventListener("input",draw);
document.getElementById("reset").addEventListener("click",()=>{slider.value=1;draw();});
draw();
