"use strict";
const functions = {square: u=>u*u, abs: Math.abs, cube: u=>u*u*u};
function evaluate(family, x, A, B, h, k) {
  if (!Object.hasOwn(functions,family) || ![x,A,B,h,k].every(Number.isFinite) || A===0 || B===0)
    throw new RangeError("Invalid transformation");
  return A*functions[family](B*(x-h))+k;
}
function mapPoint(family, u, A, B, h, k) {
  return [h+u/B, evaluate(family,h+u/B,A,B,h,k)];
}
if(typeof module!=="undefined") module.exports={evaluate,mapPoint};

if(typeof document!=="undefined") {
  const $=id=>document.getElementById(id);
  const svgNS="http://www.w3.org/2000/svg", sx=x=>45+(x+5)*53, sy=y=>15+(5-y)*26.5;
  const add=(type,attrs,content)=>{
    const el=document.createElementNS(svgNS,type);
    for(const [key,val] of Object.entries(attrs)) el.setAttribute(key,val);
    if(content!==undefined)el.textContent=content;
    $("grid").append(el);
  };
  for(let i=-5;i<=5;i++){
    add("line",{x1:sx(i),y1:15,x2:sx(i),y2:280,stroke:i===0?"var(--fg)":"var(--grid)","stroke-width":i===0?1.5:1});
    add("line",{x1:45,y1:sy(i),x2:575,y2:sy(i),stroke:i===0?"var(--fg)":"var(--grid)","stroke-width":i===0?1.5:1});
    if(i%2===0) {
      add("text",{x:sx(i),y:299,fill:"var(--fg)","text-anchor":"middle","font-size":13},String(i));
      add("text",{x:36,y:sy(i)+4,fill:"var(--fg)","text-anchor":"end","font-size":13},String(i));
    }
  }
  add("text",{x:588,y:sy(0)-5,fill:"var(--fg)","font-size":14},"x");
  add("text",{x:sx(0)+8,y:13,fill:"var(--fg)","font-size":14},"y");
  const path=f=>Array.from({length:401},(_,i)=>{
    const x=-5+i/40; return (i?"L":"M")+sx(x).toFixed(2)+","+sy(f(x)).toFixed(2);
  }).join(" ");
  const fmt=n=>String(Number(n.toFixed(4)));
  function render(){
    const family=$("family").value;
    const [A,B,h,k]=["amp","freq","shift","lift"].map(id=>Number($(id).value));
    $("base-curve").setAttribute("d",path(functions[family]));
    $("new-curve").setAttribute("d",path(x=>evaluate(family,x,A,B,h,k)));
    const [px,py]=mapPoint(family,1,A,B,h,k);
    $("mapped-point").setAttribute("cx",sx(px));
    $("mapped-point").setAttribute("cy",sy(py));
    $("shift-out").textContent=fmt(h);
    $("lift-out").textContent=fmt(k);
    const inner=B+"(x "+(h<0?"+":"−")+" "+fmt(Math.abs(h))+")";
    const expr=family==="abs"?"|"+inner+"|":"["+inner+"]"+(family==="square"?"²":"³");
    $("formula").textContent="y = "+fmt(A)+" "+expr+" "+(k<0?"−":"+")+" "+fmt(Math.abs(k));
    $("point").textContent="(1, 1) → ("+fmt(px)+", "+fmt(py)+")";
    $("graph").setAttribute("aria-label","Original "+family+" and transformed graph. "+$("formula").textContent+". "+$("point").textContent);
  }
  ["family","amp","freq","shift","lift"].forEach(id=>$(id).addEventListener("input",render));
  $("reset").addEventListener("click",()=>{
    $("family").value="square";$("amp").value="1";$("freq").value="1";$("shift").value="0";$("lift").value="0";render();
  });
  // Follow the book's explicit theme toggle when embedded on the same origin.
  try {
    if(window.parent!==window){
      const host=window.parent.document.documentElement;
      const sync=()=>{const theme=host.getAttribute("data-theme");if(theme==="light"||theme==="dark")document.documentElement.dataset.theme=theme;else delete document.documentElement.dataset.theme;};
      sync();new MutationObserver(sync).observe(host,{attributes:true,attributeFilter:["data-theme"]});
    }
  } catch(_) { /* Standalone and cross-origin use prefers-color-scheme. */ }
  render();
}
