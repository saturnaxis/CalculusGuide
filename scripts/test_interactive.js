"use strict";
// Dependency-free DOM smoke test for the starter interactive.
const assert = require("node:assert/strict");
const vm = require("node:vm");
const fs = require("node:fs");
const path = require("node:path");
function element(){
  return {
    value: "1", textContent: "", children: [], attrs: {}, events: {},
    setAttribute(k,v){this.attrs[k]=v;},
    appendChild(e){this.children.push(e);},
    replaceChildren(){this.children=[];},
    addEventListener(k,cb){this.events[k]=cb;}
  };
}
const ids=Object.fromEntries(["graph","h","increment","sec","reset"].map(k=>[k,element()]));
const document={getElementById:id=>ids[id],createElementNS:()=>element()};
const code=fs.readFileSync(path.join(__dirname,"../book/_extras/_static/interactives/secant-tangent.js"),"utf8");
vm.runInNewContext(code,{document});
assert.equal(ids.sec.textContent,"3.00");
for(const [h,expected] of [[-1.5,"0.50"],[-0.5,"1.50"],[-0.05,"1.95"],[0,"undefined"],[0.05,"2.05"],[1.5,"3.50"]]){
  ids.h.value=String(h); ids.h.events.input();
  assert.equal(ids.sec.textContent,expected);
  assert.ok(ids.graph.children.length>20,"graph should contain axes, grid, and lines");
  assert.ok(!ids.graph.children.some(e=>Object.values(e.attrs).some(v=>/NaN|Infinity/.test(String(v)))),"invalid plotted coordinate");
}
ids.reset.events.click();
assert.equal(ids.sec.textContent,"3.00");
console.log("Secant interactive: negative/positive limits, undefined h=0, plotted coordinates, and reset pass.");
