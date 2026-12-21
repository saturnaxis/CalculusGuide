const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const root=path.join(__dirname,'../_extras/_static/interactives');
for(const [html,js,id,initial,max] of [['limits-relativistic-regime','limits-relativistic','beta',10,95],['limits-mass-sums','limits-mass-sums','n',6,100]]){
 const markup=fs.readFileSync(path.join(root,html+'.html'),'utf8');
 assert.ok(markup.indexOf('graph-pair')<markup.indexOf('graph-controls'));
 const nodes=Object.fromEntries([id,id+'-out','plot0','plot1','stats','reset'].map(k=>[k,{value:initial,setAttribute(k,v){this[k]=v;},addEventListener(type,fn){this[type]=fn;}}]));
 for(const k of Object.keys(nodes))assert.ok(markup.includes(`id="${k}"`));
 vm.runInNewContext(fs.readFileSync(path.join(root,js+'.js'),'utf8'),{document:{getElementById:k=>nodes[k]}});
 for(let i=id==='n'?1:0;i<=max;i++){nodes[id].value=i;nodes[id].input();for(const k of ['plot0','plot1','stats'])assert.ok(nodes[k].innerHTML&&!/NaN|Infinity/.test(nodes[k].innerHTML));if(id==='beta')assert.equal(nodes[id]['aria-valuetext'],(i/100).toFixed(2));if(id==='n')for(const k of ['plot0','plot1'])assert.equal((nodes[k].innerHTML.match(/<rect /g)||[]).length,i);}
 nodes.reset.click();assert.equal(nodes[id].value,initial);
 if(id==='beta'){nodes[id].value=0;nodes[id].input();assert.match(nodes.stats.innerHTML,/continuous extensions/);}
}
console.log('Graph-first DOM simulation: both plots, all slider states and resets passed');
