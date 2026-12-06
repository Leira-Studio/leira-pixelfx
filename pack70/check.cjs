const {chromium}=require(process.env.PLAYWRIGHT||'/opt/codex/runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const assert=require('node:assert/strict'), fs=require('node:fs'), cp=require('node:child_process'),path=require('node:path');
(async()=>{
let html=fs.readFileSync('out/leira-web-1.7.37.html','utf8');
if (!process.env.PACK_E2E_ONLY) {
  fs.writeFileSync('ref.mjs','export {createFx,createFrame,clearFrame,composite} from "./source/src/core/index.js";');
  cp.execFileSync(process.env.ESBUILD||'./es/package/bin/esbuild',['ref.mjs','--bundle','--minify','--format=iife','--global-name=LzReference70','--outfile=ref.js']);
}
let ref=process.env.PACK_E2E_ONLY?'':fs.readFileSync('ref.js','utf8');
let hook='window.__leiraOpen=I2;ROt();';
assert(html.includes(hook));
fs.writeFileSync('out/test.html',html.replace(hook,ref+';window.test70={CK,LzNewAll,up,QK,Bit,C2,qe,pp,origin:typeof LzReference70!=="undefined"?LzReference70:null};'+hook));
const b=await chromium.launch({executablePath:process.env.CHROMIUM||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
try {
const p=await b.newPage({acceptDownloads:true});const errors=[];
p.on('pageerror',e=>errors.push(String(e)));
const url='file://'+path.resolve('out/test.html');
await p.addInitScript(()=>{localStorage.setItem('leira.lang','en');localStorage.setItem('leira.cat','new:all');});
await p.goto(url);
await p.waitForFunction(()=>document.querySelector('#count')?.textContent==='622');
const summary=await p.evaluate(()=>{
 const {CK,LzNewAll,up,C2,origin}=test70;const fx=LzNewAll(), issues=[];
 const samples=[.2,.43,.63,.77];
 const sample=(engine,item,custom=false,extra={})=>{
   const m=item.meta,[w,h]=m.size,f=engine.createFrame(w,h),pixels=new Uint8ClampedArray(w*h*4);
   const options={x:m.origin[0],y:m.origin[1],...m.actor?{actor:C2.stockActor(m.actor)}:{},...extra};
   if(custom)options.palette=['#061500','#00380a','#066e11','#02b020','#50f742','#92ff65','#d5ffcc','#eaffdf'];
   const inst=engine.createFx(item.mod,options), result=[]; let curr=0, alpha=0;
   for(const rel of samples){
     const n=Math.floor(m.duration*m.fps*rel);
     for(;curr<n;curr++)inst.update(1/m.fps);
     inst.draw(engine.clearFrame(f));engine.composite(f,pixels,null,1);
     let hash=0x811c9dc5, painted=0, clear=0;
     for(let i=0;i<pixels.length;i++){hash=Math.imul(hash^pixels[i],16777619);if(i%4===3)pixels[i]?(painted++):(clear++);}
     alpha+=painted;
     result.push([hash,painted,clear]);
   }
   return {result,alpha};
 };
 let hashes=new Map(), imported=0; const diff=[];
 for(const a of fx){try{
    if(!a.id.startsWith('pack70-'))throw Error('wrong NEW flag');
    const x=sample(C2,a), y=sample(C2,a,true); if(!x.alpha||new Set(x.result.map(r=>r[0])).size<2||!(a.id.endsWith('/sea-foam')?sample(C2,a,false,{foamOnly:true}):x).result.some(r=>r[2]))throw Error('not animated/transparent');
    if(JSON.stringify(x.result)===JSON.stringify(y.result))throw Error('palette unchanged');
    if(origin){const r=sample(origin,a); if(JSON.stringify(x.result)!==JSON.stringify(r.result))diff.push(a.id);}
    const k=JSON.stringify(x.result);if(hashes.has(k))throw Error('duplicate '+hashes.get(k));hashes.set(k,a.id); imported++;
 }catch(e){issues.push([a.id,String(e)]);}}
 for(const [newid,oldid] of Object.entries({'pack70-alchemy/bubbling-cauldron':'original/bubbling-cauldron','pack70-cosmic/gravity-well':'original/gravity-well','pack70-party/star-rating':'original/star-rating','pack70-cyber/laser-grid':'scifi/laser-grid'})){
   const a=CK().find(x=>x.id===newid), b=CK().find(x=>x.id===oldid);
   if(!a||!b||JSON.stringify(sample(C2,a).result)===JSON.stringify(sample(C2,b).result))issues.push([newid,'duplicate old']);
 }
 return{all:CK().length,newCount:fx.length,imported,issues,diff,cats:up().leira.filter(x=>x.id.includes('pack70')).map(x=>[x.name,x.n]),old:CK().some(i=>i.id==='ariel-lights/wall-torch-lantern')};
});
console.log(JSON.stringify(summary));assert.equal(summary.all,622);assert.equal(summary.newCount,70);assert.equal(summary.imported,70);assert.deepEqual(summary.issues,[]);assert.equal(summary.cats.length,7);assert(summary.cats.every(c=>c[1]===10));assert(summary.old);
await p.getByText('Supernova',{exact:true}).first().click({timeout:10000});
await p.locator('.page .panel h2').filter({hasText:'Supernova'}).waitFor();
const canvas=p.locator('.page .stagewrap canvas');
const frame=()=>canvas.evaluate(c=>c.toDataURL());let first=await frame();await p.waitForTimeout(380);assert.notEqual(first,await frame());
let dim=await canvas.evaluate(c=>[c.width,c.height]);assert(dim[0]>208);
let palette=p.locator('.page .panel select').filter({has:p.locator('option[value="fire"]')});
if(!(await palette.count()))palette=p.locator('.page .panel select').first();
let value=await palette.locator('option').nth(1).getAttribute('value');
await palette.selectOption(value);
const d1=p.waitForEvent('download');await p.locator('.page .panel .export button').nth(1).click();await (await d1).saveAs('out/checked.png');
const d2=p.waitForEvent('download',{timeout:45000});await p.locator('.page .panel .export button').first().click();await (await d2).saveAs('out/checked.zip');
console.log('Exports: '+fs.statSync('out/checked.png').size+' PNG, '+fs.statSync('out/checked.zip').size+' ZIP');
assert.deepEqual(errors,[]);
await p.close();
for(const [lang,expected,folder] of [['pl','Supernowa','Kosmos'],['de','Komet','Kosmos'],['fr','Comète','Cosmos'],['es','Cometa','Cosmos'],['ru','Комета','Космос'],['zh','彗星','宇宙'],['ja','彗星','宇宙']]){
 const loc=await b.newPage();
 await loc.addInitScript(l=>{localStorage.setItem('leira.lang',l);localStorage.setItem('leira.cat','new:fx:leira-pack70-cosmic');},lang);
 await loc.goto(url);
 const found=await loc.waitForFunction(([expected,folder])=>window.test70&&test70.LzNewAll().find(x=>x.name===expected)&&test70.up().leira.some(x=>x.name===folder),[expected,folder]).catch(()=>null);
 function unused(){}
 if(!found){const ok=await loc.evaluate(([n,f])=>test70.LzNewAll().some(x=>x.name===n)&&test70.up().leira.some(x=>x.name===f),[expected,folder]);assert(ok,lang)}
 await loc.close();
}
}finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1;})
