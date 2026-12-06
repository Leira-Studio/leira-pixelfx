from pathlib import Path
import json,re,hashlib
V="1.7.33"
def j(x):
 return json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
def rep(s,a,b,n=1):
 assert s.count(a)==n, (s.count(a),n,a)
 return s.replace(a,b)
g=Path('gallery.html').read_text()
assert hashlib.sha256(Path('gallery.html').read_bytes()).hexdigest()=="b902a573c50d2be6bf277af7636f7b906186760a86936887ed97b55e7f23829c"
a=g.index('<script>'); e=g.index('\n(function () {\n"use strict";\nconst E = PF.EFFECTS, $',a)
h=g[:a]; engine=g[a+8:e]; u=g[e:g.index('</script>',e)]
assert '</script' not in engine.lower()
h=rep(h,'<title>','<meta http-equiv="Content-Security-Policy" content="connect-src \'none\'; form-action \'none\'"><title>')
h=rep(h,'</style>',"""header,#tabs,#grid,#eclose,#eprev,#enext{display:none!important}
#editor{position:static!important;height:auto!important;min-height:100vh!important;padding:12px!important;background:#15111d!important}
#editor>div{max-width:none!important;margin:0!important}
#ecv{touch-action:none}
</style>""")
u=rep(u,'  P("Wszystko", true, true, true); P("Bez rekwizytu", false, true, true); P("Samo światło", false, false, true); P("Bez światła", true, true, false);','''  P("Wszystko", true, true, true); P("Bez rekwizytu", false, true, true); P("Bez światła", true, true, false);
  const only=document.createElement("button"); only.textContent="Samo światło";
  only.onclick=()=>{Object.assign(S.show,{prop:false,fire:false,light:true,glow:true,smoke:false,sparks:false,haze:false,obstacle:false});buildControls();};
  pres.prepend(only);''')
u=rep(u,'b2.onclick = () => ecv.toBlob((bl) => dl(bl, cur.fx.id + "-klatka.png"));','b2.onclick = exportCurrent;')
u=rep(u,'hint.textContent = "Wskazówka: tło „przezroczyste” daje sprite z kanałem alfa, „mapa-swiatla” daje samo światło do nałożenia trybem Add/Screen w silniku gry.";','hint.textContent = "PNG i ZIP zawsze eksportują przezroczyste tło. Ściany i podłoga są tylko w podglądzie; zostają wybrane warstwy, kolor i pozycja. Włącz „Światło na podłodze”, jeśli plama światła ma wejść do eksportu.";')
u=rep(u,'b1.onclick = () => exportSheet();','b1.onclick = () => exportSheet(false); const b6=document.createElement("button"); b6.textContent="Arkusz PNG + JSON (ZIP)"; b6.onclick=()=>exportSheet(true);')
u=rep(u,'g5.append(b1, b5, b2, b3, b4, hint);','g5.append(b1, b6, b5, b2, b3, b4, hint);')
u=rep(u,'function exportSheet() {','function exportSheet(pack) {')
i=u.index('  cv.toBlob((bl) => dl(bl, fx.id + "-arkusz.png"));')
end=u.index('\n}',i)
u=u[:i]+'''  const pngName=fx.id+"-arkusz.png", jsonName=fx.id+"-arkusz.json";
  const meta=JSON.stringify({frames,meta:{image:pngName,size:{w:cv.width,h:cv.height},frameSize:{w:FW,h:FH},fps:PF.FPS,loop:true,settings:stateOut()}},null,1);
  cv.toBlob(async (blob)=>{
    if(!blob)return;
    if(!pack){dl(blob,pngName);return;}
    dl(makeZip([{name:pngName,data:new Uint8Array(await blob.arrayBuffer())},{name:jsonName,data:new TextEncoder().encode(meta)}]),fx.id+"-arkusz.zip");
  },"image/png");'''+u[end:]
u=rep(u,'function stateOut() { const S = Object.assign({}, cur.S); delete S.vx; delete S.vy; delete S.preview;','''function exportState() {return {...cur.S,show:{...cur.S.show},bg:"przezroczyste",vx:0,vy:0,preview:false};}
function exportCurrent() {
  const {fx,sc}=cur, W=fx.W*sc,H=fx.H*sc;
  const r=new PF.Renderer(W,H,sc), c=document.createElement("canvas");
  c.width=W;c.height=H;
  PF.render(r,fx,exportState(),cur.lastT||0);
  c.getContext("2d").putImageData(new ImageData(r.out,W,H),0,0);
  c.toBlob(blob=>{if(blob) dl(blob,fx.id+"-klatka.png");},"image/png");
}
function stateOut() { const S = exportState(); delete S.vx; delete S.vy; delete S.preview;''')
u=rep(u,'Object.assign({}, cur.S, { vx: 0, vy: 0, preview: false })','exportState()',2)
u=rep(u,'if (e.key === "ArrowRight") $("#enext").click(); if (e.key === "ArrowLeft") $("#eprev").click(); if (e.key === "Escape") $("#eclose").click();','')
u=rep(u,'ecv.addEventListener("pointerup", () => { drag = null; });','for(const kind of ["pointerup","pointercancel","lostpointercapture"]) ecv.addEventListener(kind,()=>{drag=null;});')
u=rep(u,'let thumbIdx = 0;','''let thumbIdx = 0;
let active=true;
window.addEventListener("message",e=>{if(e.source===parent&&typeof e.data?.lpxHdActive==="boolean") active=e.data.lpxHdActive;});''')
u=rep(u,'  if (cur && ed.classList.contains("open")) {','  if (active && !document.hidden && cur && ed.classList.contains("open")) {')
u=rep(u,'    PF.render(cur.R, cur.fx, cur.S, t);','    cur.lastT=t; PF.render(cur.R, cur.fx, cur.S, t);')
u=rep(u,'\nbuildGrid();\nrequestAnimationFrame(loop);','\nconst selection=E.findIndex(f=>f.id===LPX_SELECTED); if(selection>=0) openEditor(selection);\nrequestAnimationFrame(loop);')
base=Path('base.html').read_bytes()
d=json.loads(Path('base-manifest.json').read_text())
assert len(base)==d['web']['size'] and hashlib.sha256(base).hexdigest()==d['web']['sha256']
s=base.decode()
adapter='const LpxHDHead='+j(h)+';const LpxHDUI='+j(u)+';\n'+Path('adapter.js').read_text()
s=rep(s,'<script>(()=>{', '<script id="lpx-hd-engine">'+engine+'</script><script>(()=>{\n'+adapter)
s=rep(s,'CK=()=>[...pp,...sE].filter(fOt)','CK=()=>[...pp,...LpxHDFx,...sE].filter(fOt)')
s=rep(s,'return[...pp,...sE].filter(a=>ee.hidden[ei(a)])','return[...pp,...LpxHDFx,...sE].filter(a=>ee.hidden[ei(a)])')
s=rep(s,'leiSrc=LzLCATS,','leiSrc=[...LzLCATS,...LpxHDCats],')
s=rep(s,'async function gOt(n){n.loading=!0;','async function gOt(n){if(n.it.hdFx)return LpxHDThumb(n);n.loading=!0;')
s=rep(s,'if(Bn.find(i=>i.key===a))return lc(a);let o;','if(Bn.find(i=>i.key===a))return lc(a);if(n.hdFx)return LpxHDOpen(n);let o;')
s=rep(s,'Bn.forEach(a=>a.root.hidden=a.key!==n);let t=','Bn.forEach(a=>{a.root.hidden=a.key!==n;LpxHDActive(a,a.key===n)});let t=')
s=rep(s,'LzADD=/*LEIRA_ADDED_IN*/{','LzADD=/*LEIRA_ADDED_IN*/{["'+V+'"]:LpxHDFx.map(f=>f.id),')
m={'pl':'Dodano 250 efektów Ogień i Światło HD. Zachowano oryginalne tła w podglądzie, sterowanie pozycją i przezroczysty eksport wybranych warstw.',
'en':'Added 250 Fire & Light HD effects. Original preview backgrounds, position controls, and transparent export of selected layers are included.',
'de':'250 Feuer- und Lichteffekte in HD mit Originalhintergründen in der Vorschau, Positionssteuerung und transparentem Export ausgewählter Ebenen.',
'fr':'Ajout de 250 effets Feu et lumière HD avec décors d’origine en aperçu, contrôle de position et export transparent des calques choisis.',
'es':'Se añadieron 250 efectos de Fuego y luz HD con fondos originales, controles de posición y exportación transparente de las capas seleccionadas.',
'ru':'Добавлены 250 HD-эффектов огня и света с исходным фоном в предпросмотре, настройкой позиции и прозрачным экспортом выбранных слоёв.',
'zh':'新增 250 个高清火焰和光效，保留原始预览背景、位置控制和所选图层的透明导出。',
'ja':'炎と光の HD エフェクト 250 種を追加。元のプレビュー背景、位置調整、選択したレイヤーの透過書き出しに対応しています。'}
s=rep(s,'var oit="1.7.32",','var oit="'+V+'",')
s=rep(s,'LzHistoryI18n={','LzHistoryI18n={["'+V+'"]:'+j({k:[v] for k,v in m.items()})+',')
s=rep(s,'$k=[{v:oit,date:"2026-12-06",items:[','$k=[{v:oit,date:"2026-12-06",items:['+j(m['pl'])+']},{v:"1.7.32",date:"2026-12-06",items:[')
s,n=re.subn(r'(window\.leiraChannel==="test"&&n\.current===oit\?DDt\()\{[^}]+\}',lambda x:x[1]+j(m),s)
assert n==1
o=s.encode(); fn=f'leira-web-{V}.html';Path(fn).write_bytes(o)
d['web'].update(version=V,url=f'https://github.com/Leira-Studio/leira-pixelfx/releases/download/beta-{V}/{fn}',size=len(o),sha256=hashlib.sha256(o).hexdigest(),notes={k:'• '+v for k,v in m.items()})
Path('latest.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
meta=json.loads(Path('meta.json').read_text())
old=json.loads(Path('base-effects.json').read_text())
assert len(meta)==250 and len(set(x[0] for x in meta))==250
assert not ({e['slug'].split('/')[-1] for e in old['effects']} & {x[0] for x in meta})
cat_obj=re.search(r'const LpxHDCategory=(\{[\s\S]*?\});',Path('adapter.js').read_text())[1]
cat_ids=dict(re.findall(r'"([^"]+)":"([^"]+)"',cat_obj))
for id,name,cat,kind,bg,w,h_ in meta:
 group=cat_ids[cat]
 counts=old['counts']['byCategory']['leira']
 counts[group]=counts.get(group,0)+1
 old['effects'].append(dict(slug=f'fire-hd/{id}',name=name,category=group,legacyCategory="lighting",element="fire" if kind=="fire" else "physical",source="leira",author="Leira Studio",license="© 2026 Leira Studio",playback="loop",addedIn=V))
old['version']=V;old['newIn']=V
for k in ('leira','total'):
 if k in old['counts']: old['counts'][k]+=250
Path('effects.json').write_text(json.dumps(old,ensure_ascii=False,indent=2)+'\n')
Path('notes.md').write_text('## Leira PixelFX beta 1.7.33\n\n- 250 nowych efektów Ogień i Światło HD w osobnych kategoriach.\n- Oryginalne tła i przesuwanie obiektu lub światła w edytorze HD.\n- Eksport PNG i ZIP ma przezroczyste tło i zachowuje wybrany kolor, pozycję i warstwy.\n- Bez nowych instalatorów. Wersja testowa, do sprawdzenia najpierw przez administratora.\n')
for i,c in enumerate(re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',s,re.S)):
 Path(f'check-{i}.js').write_text(c)
print(fn,len(o),d['web']['sha256'],old['counts'])
