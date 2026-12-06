from pathlib import Path
import json,re,hashlib
V='1.7.35'
def j(d):return json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
def rep(s,a,b,n=1):
 assert s.count(a)==n,(s.count(a),n,a)
 return s.replace(a,b)
base=Path('leira-web-1.7.34.html').read_bytes()
d=json.loads(Path('latest.json').read_text())
assert len(base)==d['web']['size'] and hashlib.sha256(base).hexdigest()==d['web']['sha256']
s=base.decode()
a=s.index('<script id="lpx-hd-engine">')+len('<script id="lpx-hd-engine">');b=s.index('</script>',a)
engine=s[a:b]
engine=rep(engine,'  const palNames = [];','  const palNames = [];\n  const flamePalette = (name) => S.customPalette ? ctx.fp : (FIRE[name] || FIRE.ogien).map(effectCol);')
engine=rep(engine,'const pals = palNames.map((p) => ramp(FIRE[p] || FIRE.ogien));','const pals = palNames.map(flamePalette);')
engine=rep(engine,'const blueBase = col(S.pal === "zielony" || S.pal === "chemiczny" ? "#2a6aff" : "#3050ff");','const blueBase = S.customPalette ? rampAt(ctx.fp, 0.55) : effectCol(S.pal === "zielony" || S.pal === "chemiczny" ? "#2a6aff" : "#3050ff");')
engine=rep(engine,'if (BB[i] > 0 && hv < 0.75) { const bf = BB[i] * 0.4 * sstep(0.2, 0.45, hv); c = [lerp(c[0], blueBase[0] * 0.55, bf), lerp(c[1], blueBase[1] * 0.6, bf), lerp(c[2], blueBase[2] * 0.9 + 0.05, bf)]; }','if (BB[i] > 0 && hv < 0.75) { const bf = BB[i] * 0.4 * sstep(0.2, 0.45, hv); const base = (S.customPalette || S.effectColor) ? blueBase.map(v=>v*0.68) : [blueBase[0]*0.55,blueBase[1]*0.6,blueBase[2]*0.9+0.05]; c = [lerp(c[0],base[0],bf),lerp(c[1],base[1],bf),lerp(c[2],base[2],bf)]; }')
engine=rep(engine,'const pal = ramp(FIRE[tongues[0].pal] || FIRE.ogien);','const pal = flamePalette(tongues[0].pal);')
Path('fixed-engine.js').write_text(engine)
s=s[:a]+engine+s[b:]
from controls import controls
s=controls(s,rep)
notes={
"pl":"Własna paleta zmienia teraz kolor płomieni i iskier w efektach HD, nie tylko oświetlenie. Przywrócono pełne opcje pakietu HD w standardowym edytorze.",
"en":"Custom palettes now recolor the flames and sparks of HD effects, not just their lighting. Restored the original HD controls in the standard editor.",
"de":"Eigene Paletten ändern bei HD-Effekten nun auch die Farbe von Flammen und Funken, nicht nur das Licht. Die ursprünglichen HD-Einstellungen sind im Standardeditor wieder verfügbar.",
"fr":"Les palettes personnalisées recolorent désormais les flammes et les étincelles des effets HD, pas seulement la lumière. Les réglages HD d’origine sont de nouveau disponibles dans l’éditeur standard.",
"es":"Las paletas personalizadas ahora cambian el color de las llamas y chispas de los efectos HD, no solo el de la iluminación. Se restauraron los controles HD originales en el editor estándar.",
"ru":"Пользовательская палитра теперь меняет цвет пламени и искр в HD-эффектах, а не только освещения. Исходные настройки HD восстановлены в стандартном редакторе.",
"zh":"自定义调色板现在会改变高清特效中的火焰和火花颜色，而不只是照明。原有高清控制已恢复至标准编辑器。",
"ja":"カスタムパレットが照明だけでなく HD エフェクトの炎と火花にも反映されます。元の HD 設定を標準エディターに復元しました。"}
s=rep(s,'var oit="1.7.34",','var oit="'+V+'",')
s=rep(s,'LzHistoryI18n={','LzHistoryI18n={["'+V+'"]:'+j({k:[v] for k,v in notes.items()})+',')
s=rep(s,'$k=[{v:oit,date:"2026-12-06",items:[','$k=[{v:oit,date:"2026-12-06",items:['+j(notes['pl'])+']},{v:"1.7.34",date:"2026-12-06",items:[')
s,n=re.subn(r'(window\.leiraChannel==="test"&&n\.current===oit\?DDt\()\{[^}]+\}',lambda x:x[1]+j(notes),s)
assert n==1
o=s.encode();fn=f'leira-web-{V}.html';Path(fn).write_bytes(o)
d['web'].update(version=V,url=f'https://github.com/Leira-Studio/leira-pixelfx/releases/download/beta-{V}/{fn}',size=len(o),sha256=hashlib.sha256(o).hexdigest(),notes={k:'• '+v for k,v in notes.items()})
Path('new-latest.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
effects=json.loads(Path('effects.json').read_text());effects['version']=V
Path('new-effects.json').write_text(json.dumps(effects,ensure_ascii=False,indent=2)+'\n')
Path('notes.md').write_text('## Leira PixelFX beta 1.7.35\n\n- Poprawiono wybór palety dla właściwego płomienia, iskier i oświetlenia efektów HD.\n- Przywrócono HD 320×240 i klasyczną rozdzielczość 160×120, style, oryginalne palety, sterowanie ruchem, warstwy i dodatkowe formaty eksportu bez zmiany standardowego panelu.\n- Bez nowych instalatorów. Wersja testowa administratora.\n')
for i,c in enumerate(re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',s,re.S)):
 Path(f'check-{i}.js').write_text(c)
print(fn,len(o),d['web']['sha256'])
