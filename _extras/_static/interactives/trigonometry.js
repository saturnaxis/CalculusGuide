"use strict";
const TAU=2*Math.PI;
const tidy = x=>Math.abs(x)<1e-12?0:x;
const fmt = x=>String(Number(tidy(x).toFixed(4)));
function requireFinite(...xs) { if(!xs.every(Number.isFinite)) throw new RangeError("Finite parameters required"); }
function circleValues(degrees) {
  requireFinite(degrees);
  const radians=degrees*Math.PI/180;
  const cos=tidy(Math.cos(radians)), sin=tidy(Math.sin(radians));
  // The control uses integer degrees, so its quadrant-pole cases are exact.
  const tan=(degrees-90)%180===0?null:tidy(Math.tan(radians));
  return {radians,cos,sin,tan};
}
function gcd(a,b){return b===0?Math.abs(a):gcd(b,a%b);}
function radText(degrees){
  if(!Number.isInteger(degrees)) return fmt(degrees*Math.PI/180);
  if(degrees===0)return "0";
  const g=gcd(degrees,180), n=degrees/g,d=180/g;
  return (n<0?"−":"")+(Math.abs(n)===1?"":Math.abs(n))+"π"+(d===1?"":"/"+d);
}
function sinusoid(t,A,f,phaseDegrees,offset){
  requireFinite(t,A,f,phaseDegrees,offset);
  if(A<=0||f<=0)throw new RangeError("Positive amplitude and frequency required");
  return offset+A*Math.cos(TAU*f*t+phaseDegrees*Math.PI/180);
}
function sinusoidStats(A,f,phaseDegrees,offset){
  return {period:1/f,omega:TAU*f,initial:tidy(sinusoid(0,A,f,phaseDegrees,offset)),
          min:offset-A,max:offset+A};
}
function beats(t,f1,f2){
  requireFinite(t,f1,f2);
  if(f1<=0||f2<=0)throw new RangeError("Positive frequencies required");
  const mean=(f1+f2)/2, beat=Math.abs(f2-f1);
  const c1=Math.cos(TAU*f1*t), c2=Math.cos(TAU*f2*t);
  const envelope=2*Math.abs(Math.cos(Math.PI*(f2-f1)*t));
  return {c1,c2,sum:c1+c2,envelope,mean,beat,period:beat===0?null:1/beat};
}
if(typeof module!=="undefined") module.exports={circleValues,radText,sinusoid,sinusoidStats,beats};

if(typeof document!=="undefined"){
  const $=id=>document.getElementById(id), NS="http://www.w3.org/2000/svg";
  function add(parent,tag,attrs={},content){
    const el=document.createElementNS(NS,tag);
    for(const [k,v] of Object.entries(attrs)) el.setAttribute(k,v);
    if(content!==undefined)el.textContent=content;
    parent.append(el);return el;
  }
  function line(parent,x1,y1,x2,y2,attrs={}){
    return add(parent,"line",{x1,y1,x2,y2,"vector-effect":"non-scaling-stroke",...attrs});
  }
  function label(parent,x,y,value,attrs={}){
    return add(parent,"text",{x,y,fill:"var(--fg)","font-size":14,"text-anchor":"middle",...attrs},value);
  }
  function plot(svg,{xmin,xmax,ymin,ymax,xticks,yticks,xlabel,ylabel}){
    const [, , w,h]=svg.getAttribute("viewBox").split(" ").map(Number);
    const L=48,R=w-17,T=24,B=h-44;
    const sx=x=>L+(x-xmin)/(xmax-xmin)*(R-L),sy=y=>T+(ymax-y)/(ymax-ymin)*(B-T);
    svg.replaceChildren();
    add(svg,"rect",{x:L,y:T,width:R-L,height:B-T,fill:"none",stroke:"var(--grid)"});
    for(const [x,text] of xticks){
      line(svg,sx(x),T,sx(x),B,{stroke:x===0?"var(--fg)":"var(--grid)","stroke-width":x===0?1.2:1});
      label(svg,sx(x),B+21,text);
    }
    for(const y of yticks){
      line(svg,L,sy(y),R,sy(y),{stroke:y===0?"var(--fg)":"var(--grid)","stroke-width":y===0?1.2:1});
      label(svg,L-7,sy(y)+4,String(y),{"text-anchor":"end"});
    }
    label(svg,(L+R)/2,h-4,xlabel);
    label(svg,L-12,T-3,ylabel);
    const id=svg.id+"-clip",defs=add(svg,"defs"),clip=add(defs,"clipPath",{id});
    add(clip,"rect",{x:L,y:T,width:R-L,height:B-T});
    const data=add(svg,"g",{"clip-path":"url(#"+id+")"});
    function curve(f,color,dash="",count=900,width=2){
      const d=Array.from({length:count+1},(_,i)=>{
        const x=xmin+(xmax-xmin)*i/count;
        return (i?"L":"M")+sx(x).toFixed(2)+","+sy(f(x)).toFixed(2);
      }).join(" ");
      add(data,"path",{d,fill:"none",stroke:color,"stroke-width":width,"stroke-dasharray":dash,"vector-effect":"non-scaling-stroke","stroke-linejoin":"round"});
    }
    function point(x,y,color){
      add(data,"circle",{cx:sx(x),cy:sy(y),r:4,fill:color,stroke:"var(--bg)","stroke-width":1.3});
    }
    return {curve,point,marker:x=>line(data,sx(x),T,sx(x),B,{stroke:"var(--fg)","stroke-width":1,"stroke-dasharray":"3 3"})};
  }
  const blue="var(--blue)",gold="var(--gold)",teal="var(--curve)";
  const timeTicks=Array.from({length:5},(_,i)=>[i,String(i)]);
  const numeric = id=>Number($(id).value);
  const val=(id,text)=>{$(id).textContent=text;};
  function bind(defaults,render){
    Object.keys(defaults).forEach(id=>$(id).addEventListener("input",render));
    $("reset").addEventListener("click",()=>{for(const [id,v] of Object.entries(defaults))$(id).value=v;render();});
    render();
  }
  function circleRender(){
    const angle=numeric("angle"),v=circleValues(angle);
    const circle=$("circle"), cx=150,cy=150,r=111;
    const px=cx+r*v.cos,py=cy-r*v.sin;
    circle.replaceChildren();
    line(circle,20,cy,280,cy,{stroke:"var(--fg)",opacity:.65});
    line(circle,cx,20,cx,280,{stroke:"var(--fg)",opacity:.65});
    add(circle,"circle",{cx,cy,r,fill:"none",stroke:"var(--fg)","stroke-width":1.4});
    label(circle,277,cy-9,"x");label(circle,cx+13,21,"y");
    label(circle,cx+r,cy+16,"1");label(circle,cx-r,cy+16,"−1");
    label(circle,cx-11,cy-r+4,"1");label(circle,cx-11,cy+r+4,"−1");
    // Show a signed arc for the actual rotation, including complete turns.
    const ar=28;
    if(angle!==0){
      const count=Math.max(2,Math.ceil(Math.abs(angle)/4)+1);
      const d=Array.from({length:count},(_,i)=>{
        const th=v.radians*i/(count-1);
        return (i?"L":"M")+(cx+ar*Math.cos(th)).toFixed(2)+","+(cy-ar*Math.sin(th)).toFixed(2);
      }).join(" ");
      add(circle,"path",{d,fill:"none",stroke:teal,"stroke-width":2});
    }
    line(circle,cx,cy,px,py,{stroke:"var(--fg)","stroke-width":1.5});
    line(circle,cx,cy,px,cy,{stroke:blue,"stroke-width":4});
    line(circle,px,cy,px,py,{stroke:gold,"stroke-width":3,"stroke-dasharray":"5 3"});
    add(circle,"circle",{cx:px,cy:py,r:5.5,fill:teal,stroke:"var(--bg)","stroke-width":1.5});
    // Avoid labels covering the point or edge at quadrantal positions.
    label(circle,150,294,"θ = "+angle+"°");
    circle.setAttribute("aria-label","Unit circle at angle "+angle+" degrees, cosine "+fmt(v.cos)+", sine "+fmt(v.sin));
    const wave=plot($("wave"),{xmin:-TAU,xmax:TAU,ymin:-1.24,ymax:1.24,
      xticks:[[-TAU,"−2π"],[-Math.PI,"−π"],[0,"0"],[Math.PI,"π"],[TAU,"2π"]],
      yticks:[-1,0,1],xlabel:"θ (rad)",ylabel:"value"});
    wave.curve(Math.cos,blue);wave.curve(Math.sin,gold,"6 4");
    wave.marker(v.radians);wave.point(v.radians,v.cos,blue);wave.point(v.radians,v.sin,gold);
    val("angle-out",angle+"°");val("radians",radText(angle));
    val("cosine",fmt(v.cos));val("sine",fmt(v.sin));val("tangent",v.tan===null?"undefined":fmt(v.tan));
    $("wave").setAttribute("aria-label","Cosine and sine curves, marked at "+angle+" degrees.");
  }
  function sinusoidRender(){
    const A=numeric("amplitude"),f=numeric("frequency"),phase=numeric("phase"),q0=numeric("offset");
    const s=sinusoidStats(A,f,phase,q0);
    const wave=plot($("wave"),{xmin:0,xmax:4,ymin:-4.4,ymax:4.4,xticks:timeTicks,
      yticks:[-4,-2,0,2,4],xlabel:"t (s)",ylabel:"q"});
    wave.curve(t=>Math.cos(TAU*t),blue,"6 4",500,1.7);
    wave.curve(()=>q0,gold,"3 4",1,1.4);
    wave.curve(t=>sinusoid(t,A,f,phase,q0),teal,"",900,2.5);
    wave.point(0,s.initial,teal);
    val("amplitude-out",fmt(A));val("frequency-out",fmt(f)+" Hz");
    val("phase-out",phase+"°");val("offset-out",fmt(q0));
    val("period",fmt(s.period)+" s");val("omega",fmt(s.omega)+" rad/s");val("initial",fmt(s.initial));
    val("extent","["+fmt(s.min)+", "+fmt(s.max)+"]");
    const angular=(2*f===1?"":fmt(2*f))+"πt";
    const phasePart=phase===0?"":(phase<0?" − ":" + ")+radText(Math.abs(phase));
    val("formula","q(t) = "+(q0===0?"":fmt(q0)+" + ")+fmt(A)+" cos("+angular+phasePart+")");
    $("wave").setAttribute("aria-label",$("formula").textContent+"; period "+fmt(s.period)+" seconds; initial value "+fmt(s.initial)+".");
  }
  function beatsRender(){
    const f1=numeric("f1"),f2=numeric("f2"),s=beats(0,f1,f2);
    const top=plot($("components"),{xmin:0,xmax:4,ymin:-1.2,ymax:1.2,xticks:timeTicks,
      yticks:[-1,0,1],xlabel:"t (s)",ylabel:"q"});
    top.curve(t=>Math.cos(TAU*f1*t),blue,"",1200,1.6);
    top.curve(t=>Math.cos(TAU*f2*t),gold,"5 3",1200,1.6);
    const wave=plot($("wave"),{xmin:0,xmax:4,ymin:-2.3,ymax:2.3,xticks:timeTicks,
      yticks:[-2,-1,0,1,2],xlabel:"t (s)",ylabel:"sum"});
    wave.curve(t=>beats(t,f1,f2).sum,teal,"",1200,2);
    wave.curve(t=>beats(t,f1,f2).envelope,gold,"4 3",800,1.5);
    wave.curve(t=>-beats(t,f1,f2).envelope,gold,"4 3",800,1.5);
    val("f1-out",fmt(f1)+" Hz");val("f2-out",fmt(f2)+" Hz");
    val("mean",fmt(s.mean)+" Hz");val("beat",fmt(s.beat)+" Hz");
    val("beat-period",s.period===null?"No beats":fmt(s.period)+" s");
    val("beat-note",s.beat===0?"Equal frequencies: the components coincide and the resultant has constant amplitude 2.":
      "The envelope magnitude repeats every "+fmt(s.period)+" s. "+(s.beat/s.mean>0.25?"For widely separated frequencies the slow-envelope interpretation is less distinct.":"The sum oscillates rapidly inside the slower envelope."));
    $("components").setAttribute("aria-label","Two unit-amplitude cosines of "+f1+" and "+f2+" hertz.");
    $("wave").setAttribute("aria-label","Sum of "+f1+" and "+f2+" hertz cosines; beat frequency "+fmt(s.beat)+" hertz.");
  }
  try {
    if(window.parent!==window){
      const host=window.parent.document.documentElement;
      const sync=()=>{const theme=host.getAttribute("data-theme");if(theme==="light"||theme==="dark")document.documentElement.dataset.theme=theme;else delete document.documentElement.dataset.theme;};
      sync();new MutationObserver(sync).observe(host,{attributes:true,attributeFilter:["data-theme"]});
    }
  } catch(_) { /* Standalone and cross-origin use prefers-color-scheme. */ }
  switch(document.body.dataset.trig){
    case "circle": bind({angle:45},circleRender);break;
    case "sinusoid": bind({amplitude:1.5,frequency:.5,phase:45,offset:0},sinusoidRender);break;
    case "beats": bind({f1:4,f2:5},beatsRender);break;
  }
}
