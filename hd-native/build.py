from pathlib import Path
import json,re,hashlib
V='1.7.34'
def j(d):return json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
def rep(s,a,b,n=1):
 assert s.count(a)==n,(s.count(a),n,a)
 return s.replace(a,b)
base=Path('leira-web-1.7.33.html').read_bytes()
d=json.loads(Path('latest.json').read_text())
assert len(base)==d['web']['size'] and hashlib.sha256(base).hexdigest()==d['web']['sha256']
s=base.decode()
meta=json.loads(Path('meta.json').read_text()); ids={r[0] for r in meta}
names={'en':json.loads(Path('en.json').read_text()),**json.loads(Path('west.json').read_text()),**json.loads(Path('east.json').read_text())}
assert set(names)=={'en','de','fr','es','ru','zh','ja'} and len(ids)==250
for code,group in names.items():
 assert set(group)==ids and len(set(group.values()))==250,code
a=s.index('<script id="lpx-hd-engine">')+len('<script id="lpx-hd-engine">')
b=s.index('</script>',a)
engine=s[a:b]
engine=rep(engine,'  const ctx = { t, u, D, k:', '  const effectCol=S.effectColor?c=>S.effectColor(col(c)):col;\n  const ctx = { t, u, D, k:')
engine=rep(engine,'fp: ramp(FIRE[S.pal] || FIRE.ogien), fl: FIRE_LIGHT[S.pal] || FIRE_LIGHT.ogien, lc: S.lcol ? LIGHT_COL[S.lcol] : (E.lcolDef ? LIGHT_COL[E.lcolDef] : "#ffc47a")','fp: (S.customPalette || FIRE[S.pal] || FIRE.ogien).map(effectCol), fl: S.customPalette?.at(-3) || FIRE_LIGHT[S.pal] || FIRE_LIGHT.ogien, lc: S.lightOverride || (S.lcol ? LIGHT_COL[S.lcol] : (E.lcolDef ? LIGHT_COL[E.lcolDef] : "#ffc47a"))')
engine=rep(engine,'c = col(c); const b = this.','c = this.effectCol ? this.effectCol(c) : col(c); const b = this.',2)
engine=rep(engine,'  P.clear();\n  if (E.prop) E.prop(P, ctx);','  P.clear(); P.effectCol = S.effectColor ? effectCol : null;\n  if (E.prop) E.prop(P, ctx);')
engine=rep(engine,'col: col(ld.col), I: ld.int','col: effectCol(S.lightOverride || ld.col), I: ld.int')
engine=rep(engine,'x0: w.rect[0] * SC, y0: w.rect[1] * SC, x1: w.rect[2] * SC, y1: w.rect[3] * SC,','x0: (w.rect[0]+(S.lx||0))*SC, y0: (w.rect[1]+(S.ly||0))*SC, x1: (w.rect[2]+(S.lx||0))*SC, y1: (w.rect[3]+(S.ly||0))*SC,')
engine=rep(engine,'if (lc === "fire") lc = FIRE_LIGHT[S.pal] || FIRE_LIGHT.ogien;','if (lc === "fire") lc = ctx.fl;')
engine=rep(engine,'col: col(lc), I, rad:','col: effectCol(S.lightOverride || lc), I, rad:')
s=s[:a]+engine+s[b:]
a=s.index('const LpxHDHead=')
b=s.index('var Vit=Object.definePro',a)
s=s[:a]+'const LpxHDNames='+j(names)+';\n'+Path('native.js').read_text()+'\n'+s[b:]
s=rep(s,'if(n.it.hdFx)return LpxHDThumb(n);','if(n.it.hdFx){n.player=QK(n.it,n.cv,Nit(n),1,{hdThumb:true});return;}')
s=rep(s,'if(n.hdFx)return LpxHDOpen(n);','')
s=rep(s,'Bn.forEach(a=>{a.root.hidden=a.key!==n;LpxHDActive(a,a.key===n)});','Bn.forEach(a=>a.root.hidden=a.key!==n);')
s=rep(s,'function QK(n,t,a,e,o){if(n.kind==="fx"){','function QK(n,t,a,e,o){if(n.hdFx)return new LpxHDPlayer(t,n,a,e,o);if(n.kind==="fx"){')
s=rep(s,'let t=pp.find(a=>a.id===n.baseId)||qe.mine.find','let t=pp.find(a=>a.id===n.baseId)||LpxHDFx.find(a=>a.id===n.baseId)||qe.mine.find')
s=rep(s,'Wit.map(([Q,C])=>At("option",{value:Q,textContent:rt("','(t.hdFx?LpxHDBgList():Wit).map(([Q,C])=>At("option",{value:Q,textContent:rt("')
s=rep(s,'m.onchange=()=>{f.setBg(m.value),', 't.hdFx&&(m.dataset.lpxHdBg="1");m.onchange=()=>{f.setBg(m.value),')
s=rep(s,'if (!sel || sel.dataset.sceneUi) return;', 'if (!sel || sel.dataset.sceneUi || sel.dataset.lpxHdBg) return;')
s=rep(s,'!LzIsL(t)||!Array.isArray(e.palette)||r.push', '(t.hdFx||LzIsL(t)&&Array.isArray(e.palette))&&r.push')
s=rep(s,'b.append(...E,P,...D,O,j);','b.append(...E,P,...D,...(t.hdFx?[LpxHDExtra(f,s,t)]:[]),O,j);')
s=rep(s,'function Bit(n,t){return t.kind==="fx"?','function Bit(n,t){if(t.hdFx)return LpxHDExport(n,t);return t.kind==="fx"?')
s=rep(s,'credit:h,id:t.id},A);','credit:h,id:t.id,extra:f.extra},A);')
s=rep(s,'async function Jrt(n){','async function Jrt(n,hd=false){')
s=rep(s,'new Blob([await xK(s)],{type:"image/png"})','new Blob([hd?LpxHDEncode(s):await xK(s)],{type:"image/png"})')
s=rep(s,'qk(await Jrt(f.frames),`${c()}.png`)','qk(await Jrt(f.frames,!!t.hdFx),`${c()}.png`)')
s=rep(s,'data:await xK(u)}),x.frames.push','data:t.extra?.hdSettings?LpxHDEncode(u):await xK(u)}),x.frames.push')
s=rep(s,'let m=new TextEncoder,y=await xK(l);','let m=new TextEncoder,y=t.extra?.hdSettings?LpxHDEncode(l):await xK(l);')
s=rep(s,'if(Tit=n,C1==="lib")for(let a of qe.tiles)a.visible&&a.player&&a.player.tick(t);else{','if(Tit=n,C1==="lib"){for(let a of qe.tiles)a.visible&&a.player&&!a.player.thumb&&a.player.tick(t);LpxHDTickTiles(qe.tiles,n)}else{')
s=rep(s,'var oit="1.7.33",','var oit="'+V+'",')
notes={
"pl":"Efekty HD mają animowane kafelki, tłumaczenia nazw i folderów oraz ten sam edytor, kolory i eksport co pozostałe efekty.",
"en":"HD effects now have animated tiles, translated names and folders, and the same editor, color controls and export as the rest of the library.",
"de":"HD-Effekte haben jetzt animierte Kacheln, übersetzte Namen und Ordner sowie denselben Editor, dieselben Farbeinstellungen und denselben Export wie die übrigen Effekte.",
"fr":"Les effets HD ont désormais des vignettes animées, des noms et dossiers traduits, et le même éditeur, les mêmes couleurs et le même export que les autres effets.",
"es":"Los efectos HD tienen vistas previas animadas, nombres y carpetas traducidos y el mismo editor, controles de color y exportación que el resto.",
"ru":"HD-эффекты теперь имеют анимированные миниатюры, переведённые названия и папки, а также тот же редактор, цвета и экспорт, что и остальные эффекты.",
"zh":"高清特效现已支持动画缩略图、本地化名称和文件夹，并与其他特效共用同一编辑器、颜色设置和导出功能。",
"ja":"HD エフェクトにアニメーション付きサムネイルと翻訳済みの名前・フォルダを追加。他のエフェクトと同じエディター、色設定、書き出しを使用できます。"}
s=rep(s,'LzHistoryI18n={','LzHistoryI18n={["'+V+'"]:'+j({k:[v] for k,v in notes.items()})+',')
s=rep(s,'$k=[{v:oit,date:"2026-12-06",items:[','$k=[{v:oit,date:"2026-12-06",items:['+j(notes['pl'])+']},{v:"1.7.33",date:"2026-12-06",items:[')
s,n=re.subn(r'(window\.leiraChannel==="test"&&n\.current===oit\?DDt\()\{[^}]+\}',lambda x:x[1]+j(notes),s)
assert n==1
o=s.encode();fn=f'leira-web-{V}.html';Path(fn).write_bytes(o)
d['web'].update(version=V,url=f'https://github.com/Leira-Studio/leira-pixelfx/releases/download/beta-{V}/{fn}',size=len(o),sha256=hashlib.sha256(o).hexdigest(),notes={k:'• '+v for k,v in notes.items()})
Path('new-latest.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
effects=json.loads(Path('effects.json').read_text())
effects['version']=V
for r in effects['effects']:
 if r['slug'].startswith('fire-hd/'):
  id=r['slug'].split('/')[1];r['names']={'pl':r['name'],**{l:g[id] for l,g in names.items()}}
assert sum(r['slug'].startswith('fire-hd/') for r in effects['effects'])==250
Path('new-effects.json').write_text(json.dumps(effects,ensure_ascii=False,indent=2)+'\n')
Path('notes.md').write_text('## Leira PixelFX beta 1.7.34\n\n- Animowane kafelki dla efektów Ogień i Światło HD.\n- Tłumaczenia nazw i folderów w ośmiu językach.\n- Wspólny edytor z animacją, ustawieniami kolorów, eksportem PNG/ZIP i zapisanymi wariantami.\n- Dodatki HD: przesuwanie obiektu i światła, ustawienia podłogi i osobne warstwy.\n- Bez nowych instalatorów. Wersja testowa administratora.\n')
for i,c in enumerate(re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',s,re.S)):
 Path(f'check-{i}.js').write_text(c)
print(fn,len(o),d['web']['sha256'])
