"use strict";
const clean = n => Math.abs(n)<1e-10 ? 0:n;
const degrees = a => a*180/Math.PI;
function direction(x,y){
  if(Math.hypot(x,y)<1e-10)return null;
  const a=degrees(Math.atan2(y,x));
  return a<=-180+1e-9?180:a;
}
function vectorData(ax,ay,bx,by){
  const x=ax+bx,y=ay+by;
  return {x,y,magnitude:Math.hypot(x,y),phase:direction(x,y),dot:ax*bx+ay*by,cross:ax*by-ay*bx};
}
function polar(r,a){
  if(!Number.isFinite(r)||r<0||!Number.isFinite(a))throw RangeError("Nonnegative magnitude and finite angle required");
  const t=a*Math.PI/180;
  return [clean(r*Math.cos(t)),clean(r*Math.sin(t))];
}
function complexData(r,a,s,b){
  const z=polar(r,a),w=polar(s,b);
  const x=clean(z[0]*w[0]-z[1]*w[1]),y=clean(z[0]*w[1]+z[1]*w[0]);
  return {z,w,x,y,magnitude:r*s,phase:direction(x,y)};
}
if(typeof module!=="undefined")module.exports={direction,vectorData,polar,complexData};
if(typeof document!=="undefined"){
  const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg";
  const mode=document.body.dataset.mode;
  const defaults=mode==="vector"?{a:3,b:1,c:-1,d:2}:{a:1,b:30,c:1,d:60};
  const fmt=n=>n===null?"undefined":String(Number(clean(n).toFixed(3)));
  const phase=n=>n===null?"undefined":fmt(n)+"°";
  const pair=(x,y)=>"("+fmt(x)+", "+fmt(y)+")";
  const svg=$("plane");
  function el(tag,attrs,text){
    const n=document.createElementNS(NS,tag);
    for(const [k,v] of Object.entries(attrs))n.setAttribute(k,String(v));
    if(text!==undefined)n.textContent=text;
    svg.append(n);return n;
  }
  const range=mode==="vector"?8:4,L=28,R=340,T=18,B=330;
  const X=x=>L+(x+range)*(R-L)/(2*range),Y=y=>T+(range-y)*(B-T)/(2*range);
  const line=(x1,y1,x2,y2,stroke,width=1,dash="")=>el("line",{x1:X(x1),y1:Y(y1),x2:X(x2),y2:Y(y2),stroke,"stroke-width":width,"stroke-dasharray":dash,"vector-effect":"non-scaling-stroke"});
  function graph(){
    svg.replaceChildren();
    const step=range===8?2:1;
    for(let k=-range;k<=range;k+=step){
      const color=k===0?"var(--fg)":"var(--grid)";
      line(k,-range,k,range,color,k===0?1.4:1);
      line(-range,k,range,k,color,k===0?1.4:1);
      if(k!==0){
        el("text",{x:X(k),y:B+16,fill:"var(--fg)","text-anchor":"middle","font-size":11},k);
        el("text",{x:L-7,y:Y(k)+4,fill:"var(--fg)","text-anchor":"end","font-size":11},k);
      }
    }
    el("text",{x:R+2,y:Y(0)-7,fill:"var(--fg)","font-size":12},mode==="vector"?"x":"Re");
    el("text",{x:X(0)+5,y:T-4,fill:"var(--fg)","font-size":12},mode==="vector"?"y":"Im");
  }
  function arrow(x1,y1,x2,y2,color,dash=""){
    line(x1,y1,x2,y2,color,2.5,dash);
    const xx=X(x2),yy=Y(y2),angle=Math.atan2(yy-Y(y1),xx-X(x1));
    if(Math.hypot(x2-x1,y2-y1)<1e-10){
      el("circle",{cx:xx,cy:yy,r:4,fill:"none",stroke:color,"stroke-width":2});return;
    }
    const points=[[xx,yy],[xx-9*Math.cos(angle-.45),yy-9*Math.sin(angle-.45)],[xx-9*Math.cos(angle+.45),yy-9*Math.sin(angle+.45)]];
    el("polygon",{points:points.map(p=>p.join(",")).join(" "),fill:color});
  }
  function render(){
    const [a,b,c,d]=["a","b","c","d"].map(id=>+$(id).value);
    for(const id of ["a","b","c","d"])$(id+"-out").textContent=$(id).value+(mode==="complex"&&(id==="b"||id==="d")?"°":"");
    graph();
    if(mode==="vector"){
      const v=vectorData(a,b,c,d);
      arrow(0,0,a,b,"var(--blue)");
      arrow(a,b,v.x,v.y,"var(--gold)","5 3");
      arrow(0,0,v.x,v.y,"var(--curve)");
      $("result").textContent=pair(v.x,v.y);
      $("magnitude").textContent=fmt(v.magnitude);
      $("direction").textContent=phase(v.phase);
      $("extra1").textContent=fmt(v.dot);
      $("extra2").textContent=fmt(v.cross);
      svg.setAttribute("aria-label","Vector A "+pair(a,b)+", B "+pair(c,d)+", resultant "+pair(v.x,v.y));
    }else{
      const v=complexData(a,b,c,d);
      arrow(0,0,...v.z,"var(--blue)");
      arrow(0,0,...v.w,"var(--gold)","5 3");
      arrow(0,0,v.x,v.y,"var(--curve)");
      $("result").textContent=pair(v.x,v.y);
      $("magnitude").textContent=fmt(v.magnitude);
      $("direction").textContent=phase(v.phase);
      $("extra1").textContent=pair(...v.z);
      $("extra2").textContent=pair(...v.w);
      svg.setAttribute("aria-label","Complex factors "+pair(...v.z)+" and "+pair(...v.w)+", product "+pair(v.x,v.y));
    }
  }
  for(const id of Object.keys(defaults))$(id).addEventListener("input",render);
  $("reset").addEventListener("click",()=>{for(const [id,v] of Object.entries(defaults))$(id).value=v;render();});
  try{
    if(window.parent!==window){
      const host=window.parent.document.documentElement;
      const sync=()=>{const theme=host.getAttribute("data-theme");if(theme==="light"||theme==="dark")document.documentElement.dataset.theme=theme;else delete document.documentElement.dataset.theme;};
      sync();new MutationObserver(sync).observe(host,{attributes:true,attributeFilter:["data-theme"]});
    }
  }catch(_){}
  render();
}
