from pathlib import Path
import collections, hashlib, json, os, re, subprocess, shutil
V = "1.7.37"
BASE = "1.7.36"
LANG = "pl en de fr es ru zh ja".split()
NOTES = dict(zip(LANG, [
    "Dodano 70 edytowalnych efektów w siedmiu kategoriach. Tylko ta paczka ma plakietkę NEW.",
    "Added 70 editable effects in seven categories. Only this pack is marked NEW.",
    "70 bearbeitbare Effekte in sieben Kategorien hinzugefügt. Nur dieses Paket ist als NEW markiert.",
    "70 effets modifiables ajoutés dans sept catégories. Seul ce pack porte le badge NEW.",
    "Se añadieron 70 efectos editables en siete categorías. Solo este paquete lleva la etiqueta NEW.",
    "Добавлено 70 редактируемых эффектов в семи категориях. Только этот пакет отмечен NEW.",
    "新增 70 个可编辑特效，分为七类。仅本素材包带有 NEW 标记。",
    "7 カテゴリーに編集可能なエフェクトを 70 種類追加。NEW バッジはこのパックのみに表示されます。"
]))
CATEGORY_DESC = ["Efekty z paczki 70", "Effects from the 70-effect pack", "Effekte aus dem 70er-Paket", "Effets du pack de 70", "Efectos del paquete de 70", "Эффекты из набора из 70", "70 特效包中的特效", "70 種エフェクトパックの素材"]
def J(x):
    return json.dumps(x,ensure_ascii=False,separators=(",",":")).replace("</script","<\\/script")
def read_json(p): return json.loads(p.read_text())
def write_json(p,x): p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+"\n")
base=Path("base")
src=Path("source")
out=Path("out")
out.mkdir(exist_ok=True)
local={}
for line in Path("locales.psv").read_text().splitlines():
    k,*names=line.split("|")
    assert len(names)==8 and all(names) and k not in local
    local[k]=names
mods=sorted(p for p in (src/"src/fx").glob("*/*.js") if not p.stem.startswith("_") and p.stem!="sea-foam-preview")
assert len(mods)==70 and len({p.stem for p in mods})==70
cats=sorted({p.parent.name for p in mods})
assert len(cats)==7 and set(cats)|{p.stem for p in mods}==set(local)
assert set(collections.Counter(p.parent.name for p in mods).values())=={10}
ids=[f"pack70-{p.parent.name}/{p.stem}" for p in mods]
imports="\n".join(f'import * as m{i} from "./{p.as_posix()}";' for i,p in enumerate(mods))
entries="\n".join(f'  {J(id)}:m{i},' for i,id in enumerate(ids))
Path("entry.mjs").write_text(imports+"\nexport const effects={\n"+entries+"\n};\n")
# The shoreline is the only full-frame scene in this pack. Keep the original default,
# but expose a native checkbox to export its moving foam without the painted shore.
foam=(src/"src/fx/ocean/sea-foam.js").read_text()
foam_edits={
  "sand: SAND, seed: 6":"sand: SAND, seed: 6, foamOnly: false",
  "const dry = retreating":"const foamOnly = !!o.foamOnly;\n  const dry = retreating",
  "if (y >= F) {":"if (y >= F) {\n      if (foamOnly) return Math.abs(y - reach) < 0.6 && dry < 0.4 && T !== 0 ? C[6] : undefined;",
  "if (bd > -4 && bd <= -1.5) return C[5];":"if (bd > -4 && bd <= -1.5) return C[5];\n    if (foamOnly) return;",
}
for old,new in foam_edits.items():
    assert foam.count(old)==1,old
    foam=foam.replace(old,new,1)
(src/"src/fx/ocean/sea-foam-preview.js").write_text(foam)
entry=Path("entry.mjs")
entry.write_text(entry.read_text().replace('ocean/sea-foam.js','ocean/sea-foam-preview.js'))
cli=os.environ.get("ESBUILD","./es/package/bin/esbuild")
subprocess.run([cli,"entry.mjs","--bundle","--minify","--format=iife","--global-name=LzPack70","--charset=ascii","--legal-comments=inline","--outfile=pack.js"],check=True)
raw=subprocess.check_output(["node","--input-type=module","-e","import {effects} from './entry.mjs'; console.log(JSON.stringify(Object.fromEntries(Object.entries(effects).map(([k,v])=>[k,v.meta]))))"])
catalog=read_json(base/"effects.json")
meta=json.loads(raw)
assert list(meta)==ids
# Keep the original module IDs out of this pack’s namespace; reject actual name or slug collisions.
existing_names={r["name"].casefold() for r in catalog["effects"]}
existing_slugs={r["slug"] for r in catalog["effects"]}
for id in ids:
    assert id.replace("/","-") not in existing_slugs
    assert local[id.split("/")[-1]][1].casefold() not in existing_names, meta[id]["name"]
    assert meta[id]["options"]["palette"] and meta[id]["duration"]>0
categories={c:"pack70-"+c for c in cats}
def element(id):
    cat,slug=id.split("/")
    explicit={
      "acid-rain":"water","bubbling-cauldron":"nature","crystal-growth":"earth","elixir-swirl":"arcane","fizz-pop":"water",
      "smoke-bomb":"shadow","toxic-geyser":"nature","venom-spit":"nature","solar-flare":"fire","star-birth":"light",
      "supernova":"fire","pulsar":"light","wormhole":"arcane","gravity-well":"shadow","bioluminescence":"light",
      "caustic-light":"light","jellyfish-glow":"light","pearl-shine":"light","kraken-ink":"shadow","depth-charge":"water",
      "disco-ball":"light","sparkle-trail":"light","star-rating":"light","rainbow-arc":"light","clockwork-portal":"tech",
      "tesla-coil":"lightning","welding-sparks":"fire","steam-vent":"water","smokestack":"shadow"
    }
    return explicit.get(slug,{"pack70-alchemy":"arcane","pack70-cosmic":"arcane","pack70-cyber":"tech","pack70-horror":"shadow","pack70-ocean":"water","pack70-party":"physical","pack70-steampunk":"tech"}[cat])

s=(base/f"leira-web-{BASE}.html").read_text()
def replace(before,after):
    global s
    assert s.count(before)==1,(before[:110],s.count(before))
    s=s.replace(before,after,1)
def prepend_dict(start, data):
    replace(start,start+J(data)[1:-1]+",")
tr={f"pack70.{k}":[f"pack70.{k}",*v] for k,v in local.items()}
tr["pack70.foamOnly"]=["pack70.foamOnly","Tylko piana (bez piasku i wody)","Foam only (no sand or water)","Nur Schaum (ohne Sand und Wasser)","Écume seule (sans sable ni eau)","Solo espuma (sin arena ni agua)","Только пена (без песка и воды)","仅泡沫（无沙滩和海水）","泡のみ（砂と海水なし）"]
tr["pack70.cat.desc"]=["pack70.cat.desc",*CATEGORY_DESC]
replace("mDt=new Map(Yrt.map(n=>[n[0],n]));","mDt=new Map(Yrt.map(n=>[n[0],n]));for(const row of "+J(list(tr.values()))+")mDt.set(row[0],row);")
replace("LzLCATS=[","LzLCATS=[ "+",".join(J(dict(id="leira-"+categories[c],name=f"pack70.{c}",blurb="pack70.cat.desc")) for c in cats)+",")
prepend_dict("Lcat={",{id:id.split("/")[0] for id in ids})
prepend_dict("var LzELEM=/*LEIRA_ELEM*/{",{id:element(id) for id in ids})
prepend_dict("var LzADD=/*LEIRA_ADDED_IN*/{",{V:ids})
license_text=(src/"LICENSE").read_text().strip()
notice_text=(src/"NOTICE.md").read_text().strip()
js="/* Original 70-effect pack.\n"+license_text+"\n\n"+notice_text+"\n*/\n"+Path("pack.js").read_text().replace("</script","<\\/script")
replace("var Od={",js+";var Od={...LzPack70.effects,")
replace('pp=Object.entries(Od).map(([n,t])=>Kit(n,t))','pp=Object.entries(Od).map(([n,t])=>{if(!n.startsWith("pack70-"))return Kit(n,t);let a=rt("pack70."+n.split("/")[1]);return Kit(n,{...t,meta:{...t.meta,name:a}},{license:"MIT",author:"Leira Studio"})})')
replace('jd=n=>Sit[n]?', 'jd=n=>n==="foamOnly"?rt("pack70.foamOnly"):Sit[n]?')
replace('c=()=>(a.name||"efekt").toLowerCase()', 'c=()=>t.id?.startsWith("pack70-")?t.id.split("/")[1]:(a.name||"efekt").toLowerCase()')
replace(f'var oit="{BASE}",LzHistoryI18n={{',f'var oit="{V}",LzHistoryI18n={{'+J(V)+":"+J({k:[v] for k,v in NOTES.items()})+",")
replace('$k=[{v:oit,date:"2026-12-06",items:[','$k=[{v:oit,date:"2026-12-06",items:['+J(NOTES["pl"])+']},{v:"'+BASE+'",date:"2026-12-06",items:[')
m=re.search(r'(window\.leiraChannel==="test"&&n\.current===oit\?DDt\()\{[^}]+\}',s)
assert m
replace(m[0],m[1]+J(NOTES))
filename=f"leira-web-{V}.html"
b=s.encode("utf-8")
(out/filename).write_bytes(b)
assert len(re.findall(r'<script\b[^>]*>.*?</script\s*>',s,re.S|re.I))==len(re.findall(r'<script\b[^>]*>.*?</script\s*>',(base/f"leira-web-{BASE}.html").read_text(),re.S|re.I))
manifest=read_json(base/"latest.json")
assert manifest["web"]["version"]==BASE and set(manifest["web"]["notes"])==set(LANG)
manifest["web"].update(version=V,url=f"https://github.com/Leira-Studio/leira-pixelfx/releases/download/beta-{V}/{filename}",size=len(b),sha256=hashlib.sha256(b).hexdigest(),notes={k:"• "+v for k,v in NOTES.items()})
write_json(out/"latest.json",manifest)
catalog.update(version=V,generated="2026-12-06T22:30:00Z")
for id,m in meta.items():
    c,slug=id.split("/")
    assert "pack70-"+slug in id.replace("/","-") or c.startswith("pack70-")
    catalog["effects"].append(dict(slug=id.replace("/","-"),name=local[slug][1],names=dict(zip(LANG,local[slug])),category=c,legacyCategory=c,element=element(id),source="leira",author="Leira Studio",license="MIT",playback="loop" if m["loop"] else "oneshot",addedIn=V))
catalog["effects"].sort(key=lambda r:(r["source"],r["category"],r["slug"]))
catalog["counts"]["total"]+=len(ids)
catalog["counts"]["leira"]+=len(ids)
catalog["counts"]["byCategory"]["leira"].update({c:10 for c in categories.values()})
assert len(catalog["effects"])==catalog["counts"]["total"]==622
write_json(out/"effects.json",catalog)
for f in ("CREDITS-OpenGameArt.txt","LICENSE-pixelfx.txt","LICENSE-PixelifySans-OFL.txt","NOTICE"):
    shutil.copyfile(base/f,out/f)
(out/"NOTICE-efekty-70.txt").write_text(license_text+"\n\n"+notice_text+"\n")
with (out/"NOTICE").open("a") as f: f.write("\nNotices for the 70-effect pack: see NOTICE-efekty-70.txt.\n")
(out/"notes.md").write_text("## Leira PixelFX beta "+V+"\n\n- "+NOTES["pl"]+"\n- Kosmos, cybernetyka, alchemia, groza, steampunk, impreza i ocean.\n- Oryginalne efekty kodowe w standardowym edytorze z paletami, wariantami i przezroczystym eksportem.\n- Wersja testowa administratora. Bez reinstalacji.\n")
print(manifest["web"]["sha256"])
