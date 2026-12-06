from pathlib import Path
import json, hashlib, re
V="1.7.32"
base=Path("base.html").read_bytes()
d=json.loads(Path("translated.json").read_text())
assert len(base)==d["web"]["size"] and hashlib.sha256(base).hexdigest()==d["web"]["sha256"]
data={
"pl":"Opisy aktualizacji są wyświetlane w języku wybranym w ustawieniach aplikacji.",
"en":"Update notes are now displayed in the language selected in the app settings.",
"de":"Aktualisierungshinweise werden jetzt in der in der App ausgewählten Sprache angezeigt.",
"fr":"Les notes de mise à jour s’affichent désormais dans la langue choisie dans les paramètres de l’application.",
"es":"Las notas de actualización se muestran ahora en el idioma seleccionado en los ajustes de la aplicación.",
"ru":"Примечания к обновлению теперь отображаются на языке, выбранном в настройках приложения.",
"zh":"更新说明现在会按照应用设置中选择的语言显示。",
"ja":"アップデート情報がアプリの設定で選んだ言語で表示されるようになりました。"}
def j(x): return json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
old={k:v.splitlines() for k,v in d["web"]["notes"].items()}
by_version={"1.7.32":{k:[v] for k,v in data.items()}}
for ver,sl in [('1.7.31',slice(0,1)),('1.7.30',slice(1,4))]:
 by_version[ver]={k:[x.removeprefix('• ') for x in lines[sl]] for k,lines in old.items() if k!='pl'}
s=base.decode()
a='var oit="1.7.31",$k=['
b=f'var oit="{V}",LzHistoryI18n={j(by_version)},$k=[{{v:oit,date:"2026-12-06",items:[{j(data["pl"])}]}},'
assert s.count(a)==1
s=s.replace(a,b)
a='let g=$k.find(u=>u.v===c)||$k[0];'
b=a+'const items=entry=>LzHistoryI18n[entry.v]?.[E2]||entry.items;'
assert s.count(a)==1
s=s.replace(a,b)
for a,b in [('g.items.map(u=>Dt("li"','items(g).map(u=>Dt("li"'),('u.items.map(d=>Dt("li"','items(u).map(d=>Dt("li"')]:
 assert s.count(a)==1
 s=s.replace(a,b)
# Honor the user's chosen language when showing the installed test notes, without changing the public updater or its availability check.
a='n.kind==="shell"||n.kind==="web"?DDt(n.notes):"",Ct.go=null'
b='n.kind==="shell"||n.kind==="web"?DDt(n.notes):n.kind==="none"&&window.leiraChannel==="test"&&n.current===oit?DDt('+j(data)+'):"",Ct.go=null'
assert s.count(a)==1
s=s.replace(a,b)
out=s.encode()
f=f"leira-web-{V}.html"
Path(f).write_bytes(out)
d["web"].update(version=V,url=f"https://github.com/Leira-Studio/leira-pixelfx/releases/download/beta-{V}/{f}",size=len(out),sha256=hashlib.sha256(out).hexdigest(),notes={k:'• '+v for k,v in data.items()})
Path("latest.json").write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
Path("notes.md").write_text("## Leira PixelFX beta 1.7.32 (testowa)\n\nMała aktualizacja bez reinstalacji. Najpierw dostępna dla administratora z jego panelu; nie zmienia kanału publicznego.\n\n- Opisy aktualizacji 1.7.32 i ostatnich dwóch wersji w aplikacji mają tłumaczenia dla wszystkich 8 języków.\n- Biblioteka efektów i instalatory bez zmian.\n")
scripts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',s,re.S)
assert scripts
for i, script in enumerate(scripts):Path(f'check-{i}.js').write_text(script)
print(f,len(out),d['web']['sha256'])
