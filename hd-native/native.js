const LpxHDCore=window.PF;
const LpxHDKeys=["Pochodnie","Kosze, śmieci i ogniska","Świece, lampy i palniki","Żarówki i lampy elektryczne","Magia i efekty specjalne","Iskry, natura i zjawiska","Żarówki, neony i LED","Poświaty","Odblaski i refleksy","Latarki"];
const LpxHDIds=["hd-torches","hd-fires","hd-candles","hd-electric","hd-magic","hd-sparks","hd-neon","hd-glows","hd-reflections","hd-flashlights"];
const LpxHDFolders={
pl:LpxHDKeys,en:["Torches","Campfires & burning props","Candles, lamps & burners","Bulbs & electric lamps","Magic & special effects","Sparks & natural phenomena","Neon, bulbs & LED","Glows","Reflections & highlights","Flashlights"],
de:["Fackeln","Lagerfeuer & brennende Objekte","Kerzen, Lampen & Brenner","Glühbirnen & Elektrolampen","Magie & Spezialeffekte","Funken & Naturphänomene","Neon, Glühbirnen & LEDs","Lichtschein","Spiegelungen & Reflexe","Taschenlampen"],
fr:["Torches","Feux de camp et objets en feu","Bougies, lampes et brûleurs","Ampoules et lampes électriques","Magie et effets spéciaux","Étincelles et phénomènes naturels","Néons, ampoules et LED","Lueurs","Reflets et éclats","Lampes torches"],
es:["Antorchas","Hogueras y objetos en llamas","Velas, lámparas y quemadores","Bombillas y lámparas eléctricas","Magia y efectos especiales","Chispas y fenómenos naturales","Neón, bombillas y LED","Resplandores","Reflejos y destellos","Linternas"],
ru:["Факелы","Костры и горящие предметы","Свечи, лампы и горелки","Лампочки и электролампы","Магия и спецэффекты","Искры и природные явления","Неон, лампочки и светодиоды","Свечение","Отражения и блики","Фонари"],
zh:["火把","篝火和燃烧物件","蜡烛、灯具和燃烧器","灯泡和电灯","魔法和特效","火花和自然现象","霓虹灯、灯泡和 LED","光晕","反射和高光","手电筒"],
ja:["たいまつ","焚き火と燃える小物","ろうそく・ランプ・バーナー","電球と電気ランプ","魔法と特殊効果","火花と自然現象","ネオン・電球・LED","光のにじみ","映り込みと反射","懐中電灯"]};
const LpxHDUIWords={
pl:["Ogień i światło HD","Rekwizyt","Płomień / źródło","Światło","Poświata","Dym","Iskry / ćmy","Falowanie powietrza","Cień przeszkody","Światło na podłodze","Mokra podłoga","Samo światło","Pokaż wszystko","Przeciąganie","Obiekt","Przeszkoda","Wysokość podłogi","Zasięg","Wiatr","Kołysanie","Tryb pracy","Kolor światła","Tekst neonu","Przesunięcie światła X","Przesunięcie światła Y","Głębokość światła","Wielkość ognia","Oryginalne otoczenie","Cegła","Lochy","Kamień","Drewno","Beton","Jaskinia","Noc","Las","Przezroczyste","Animacja napisu","Kolor neonu"],
en:["Fire & Light HD","Prop","Flame / source","Light","Bloom","Smoke","Sparks / moths","Heat haze","Shadow obstacle","Floor light","Wet floor","Light only","Show all","Drag","Object","Obstacle","Floor height","Light range","Wind","Swing","Mode","Light color","Neon text","Light offset X","Light offset Y","Light depth","Flame size","Original scenery","Brick","Dungeon","Stone","Wood","Concrete","Cave","Night","Forest","Transparent","Text animation","Neon color"],
de:["Feuer & Licht HD","Objektgrafik","Flamme / Quelle","Licht","Lichtschein","Rauch","Funken / Motten","Hitzeflimmern","Schattenhindernis","Bodenlicht","Nasser Boden","Nur Licht","Alles anzeigen","Ziehen","Objekt","Hindernis","Bodenhöhe","Lichtreichweite","Wind","Schwingen","Modus","Lichtfarbe","Neontext","Lichtversatz X","Lichtversatz Y","Lichttiefe","Flammengröße","Originalkulisse","Ziegel","Verlies","Stein","Holz","Beton","Höhle","Nacht","Wald","Transparent","Textanimation","Neonfarbe"],
fr:["Feu et lumière HD","Accessoire","Flamme / source","Lumière","Halo","Fumée","Étincelles / papillons","Brume de chaleur","Obstacle d’ombre","Lumière au sol","Sol mouillé","Lumière seule","Tout afficher","Déplacer","Objet","Obstacle","Hauteur du sol","Portée","Vent","Balancement","Mode","Couleur de la lumière","Texte néon","Décalage lumière X","Décalage lumière Y","Profondeur lumière","Taille de la flamme","Décor d’origine","Brique","Donjon","Pierre","Bois","Béton","Grotte","Nuit","Forêt","Transparent","Animation du texte","Couleur du néon"],
es:["Fuego y luz HD","Atrezzo","Llama / fuente","Luz","Resplandor","Humo","Chispas / polillas","Distorsión térmica","Obstáculo para sombras","Luz en el suelo","Suelo mojado","Solo luz","Mostrar todo","Arrastrar","Objeto","Obstáculo","Altura del suelo","Alcance","Viento","Balanceo","Modo","Color de la luz","Texto de neón","Desplazamiento luz X","Desplazamiento luz Y","Profundidad luz","Tamaño de llama","Escenario original","Ladrillo","Mazmorra","Piedra","Madera","Hormigón","Cueva","Noche","Bosque","Transparente","Animación del texto","Color de neón"],
ru:["Огонь и свет HD","Предмет","Пламя / источник","Свет","Свечение","Дым","Искры / мотыльки","Марево","Препятствие для тени","Свет на полу","Мокрый пол","Только свет","Показать всё","Перетаскивание","Объект","Препятствие","Высота пола","Дальность света","Ветер","Качание","Режим","Цвет света","Текст неона","Смещение света X","Смещение света Y","Глубина света","Размер пламени","Исходный фон","Кирпич","Подземелье","Камень","Дерево","Бетон","Пещера","Ночь","Лес","Прозрачный","Анимация текста","Цвет неона"],
zh:["高清火焰和灯光","道具","火焰 / 光源","灯光","发光","烟雾","火花 / 飞蛾","热浪","阴影障碍物","地面光","潮湿地面","仅灯光","显示全部","拖拽","物体","障碍物","地面高度","灯光范围","风","摇摆","模式","灯光颜色","霓虹文字","灯光 X 偏移","灯光 Y 偏移","灯光深度","火焰大小","原始场景","砖墙","地牢","石墙","木材","混凝土","洞穴","夜晚","森林","透明","文字动画","霓虹颜色"],
ja:["炎と光 HD","小物","炎 / 光源","光","光のにじみ","煙","火花 / 蛾","陽炎","影を落とす障害物","床の光","濡れた床","光のみ","すべて表示","ドラッグ","オブジェクト","障害物","床の高さ","光の範囲","風","揺れ","モード","光の色","ネオン文字","光の X オフセット","光の Y オフセット","光の奥行き","炎の大きさ","元の背景","レンガ","地下牢","石","木","コンクリート","洞窟","夜","森","透明","文字アニメーション","ネオン色"]};
function LpxHDW(i){return (LpxHDUIWords[E2]||LpxHDUIWords.en)[i]}
const LpxHDModes=["normalny","wiatr","buchajacy","dogasa","zgaszony","stala","migocze","zepsuta","iskrzy","umiera","pulsuje","miga","strob","wylaczona"];
const LpxHDModeNames={pl:["Normalny","Wiatr","Buchający","Dogasa","Zgaszony","Stała","Migocze","Zepsuta","Iskrzy","Umiera","Pulsuje","Miga","Stroboskop","Wyłączona"],en:["Normal","Wind","Flare","Dying fire","Extinguished","Steady","Flicker","Broken","Sparking","Fading","Pulse","Blink","Strobe","Off"],de:["Normal","Wind","Auflodern","Erlöschend","Erloschen","Konstant","Flackern","Defekt","Funkensprühen","Verblassen","Pulsieren","Blinken","Stroboskop","Aus"],fr:["Normal","Vent","Flambée","S’éteint","Éteint","Fixe","Vacille","En panne","Étincelles","Faiblit","Pulse","Clignote","Stroboscope","Éteinte"],es:["Normal","Viento","Llamarada","Se apaga","Apagado","Fijo","Parpadea","Averiado","Chispas","Se desvanece","Pulso","Destello","Estrobo","Apagada"],ru:["Обычный","Ветер","Вспышка","Догорает","Потух","Постоянный","Мерцает","Сломан","Искрит","Гаснет","Пульсирует","Мигает","Стробоскоп","Выкл."],zh:["正常","风吹","旺火","熄灭中","已熄灭","恒亮","闪烁","故障","冒火花","渐暗","脉冲","闪亮","频闪","关闭"],ja:["通常","風","炎上","消えかけ","消火","常時点灯","ちらつき","故障","火花","減光","脈動","点滅","ストロボ","消灯"]};
const LpxHDAnimNames={pl:["Stały","Miganie","Pulsowanie","Pisanie","Litera po literze","Awaria","Tęcza","Fala","Przewijanie","Zapalanie i gaśnięcie"],en:["Steady","Blink","Pulse","Typing","Letter by letter","Broken","Rainbow","Wave","Scroll","Warm-up and fade"],de:["Konstant","Blinken","Pulsieren","Schreiben","Buchstabenweise","Defekt","Regenbogen","Welle","Scrollen","An- und Ausblenden"],fr:["Fixe","Clignotement","Pulsation","Écriture","Lettre par lettre","Panne","Arc-en-ciel","Vague","Défilement","Allumage et extinction"],es:["Fijo","Parpadeo","Pulso","Escritura","Letra a letra","Avería","Arcoíris","Onda","Desplazamiento","Encendido y apagado"],ru:["Постоянно","Мигание","Пульсация","Печать","По буквам","Поломка","Радуга","Волна","Прокрутка","Включение и затухание"],zh:["常亮","闪烁","脉冲","打字","逐字","故障","彩虹","波浪","滚动","亮起和淡出"],ja:["常時点灯","点滅","脈動","入力","一文字ずつ","故障","虹色","波","スクロール","点灯と消灯"]};
const LpxHDColors={pl:["Różowy","Czerwony","Pomarańczowy","Żółty","Zielony","Miętowy","Turkusowy","Niebieski","Fioletowy","Biały","Ciepły","Tęcza"],en:["Pink","Red","Orange","Yellow","Green","Mint","Cyan","Blue","Purple","White","Warm","Rainbow"],de:["Rosa","Rot","Orange","Gelb","Grün","Minze","Türkis","Blau","Violett","Weiß","Warm","Regenbogen"],fr:["Rose","Rouge","Orange","Jaune","Vert","Menthe","Cyan","Bleu","Violet","Blanc","Chaud","Arc-en-ciel"],es:["Rosa","Rojo","Naranja","Amarillo","Verde","Menta","Cian","Azul","Morado","Blanco","Cálido","Arcoíris"],ru:["Розовый","Красный","Оранжевый","Жёлтый","Зелёный","Мятный","Бирюзовый","Синий","Фиолетовый","Белый","Тёплый","Радуга"],zh:["粉色","红色","橙色","黄色","绿色","薄荷绿","青色","蓝色","紫色","白色","暖色","彩虹"],ja:["ピンク","赤","オレンジ","黄","緑","ミント","シアン","青","紫","白","暖色","虹色"]};
const LpxHDCategory=Object.fromEntries(LpxHDKeys.map((x,i)=>[x,LpxHDIds[i]]));
const LpxHDFx=LpxHDCore.EFFECTS.map(fx=>({kind:"fx",id:"fire-hd/"+fx.id,get name(){return E2==="pl"?fx.name:(LpxHDNames[E2]?.[fx.id]||LpxHDNames.en?.[fx.id]||fx.name)},cat:LpxHDCategory[fx.cat],hdFx:fx,mod:{},author:"Leira Studio",license:"© 2026 Leira Studio",meta:{
get desc(){return E2==="pl"?fx.desc:"Leira Studio · "+LpxHDW(0)},
size:[fx.W*2,fx.H*2],origin:[fx.W,fx.H],bg:"hd:original",loop:true,duration:LpxHDCore.D,fps:LpxHDCore.FPS,options:{palette:(LpxHDCore.FIRE[fx.pal]||LpxHDCore.FIRE.ogien).slice(),seed:3},tags:[fx.cat,"HD","light","światło"]}}));
const LpxHDCats=LpxHDIds.map((id,i)=>({id:"leira-"+id,get name(){return (LpxHDFolders[E2]||LpxHDFolders.en)[i]+" · HD"},get blurb(){return LpxHDW(0)}}));
function LpxHDBgList(){
return [["hd:original",LpxHDW(27)],...["cegla","lochy","kamien","drewno","beton","jaskinia","noc","las"].map((k,i)=>["hd:"+k,LpxHDW(28+i)]),["checker",LpxHDW(36)],...Wit.filter(([k])=>k!=="checker")];
}
function LpxHDPaintState(fx,opts,bg,preview){
  const d=LpxHDCore.defaultState(fx),v=opts.hd||{};
  const s={...d,...v,show:{...d.show,...v.show},obst:{...d.obst,...v.obst},vx:0,vy:0,preview};
  s.angle=opts.angle===undefined?d.angle:opts.angle*180/Math.PI;
  s.seed=opts.seed??d.seed;s.bright=(opts.light??1)*(v.bright??1);
  s.bg=bg==="hd:original"?d.bg:bg.startsWith("hd:")?bg.slice(3):"przezroczyste";
  s.customPalette=opts.palette;
  s.lightOverride=v.lightColor;
  const recolor=LzRcOf(opts.palette&&(fx.kind==="elec"||!fx.fires)?{...opts,rcPalC:opts.palette}:opts);
  if(recolor){
   const rgb=new Map;
   s.effectColor=(c)=>{
    const ch=v=>Math.round(Math.max(0,Math.min(1,v))**(1/2.2)*255); const x=(255<<24)|(ch(c[2])<<16)|(ch(c[1])<<8)|ch(c[0]);
    if(rgb.has(x))return rgb.get(x);
    const y=recolor(x>>>0),a=[(y&255)/255,((y>>>8)&255)/255,((y>>>16)&255)/255].map(v=>v**2.2);rgb.set(x,a);return a;
   };
  }
  return s;
}
class LpxHDPlayer {
 constructor(canvas,src,aspect,pad,params){
  this.canvas=canvas;this.fx=src;this.raw=src.hdFx;
  this.opts=JSON.parse(JSON.stringify(params?.opts||{}));this.flip=!!params?.flip;
  this.speed=1;this.playing=true;this.t=0;this.bg="hd:original";this.thumb=!!params?.hdThumb;this.err=null;
  const sc=this.thumb?1:2,w=this.raw.W*sc,h=this.raw.H*sc;
  this.renderer=new LpxHDCore.Renderer(w,h,sc);this.scratch=At("canvas",{width:w,height:h});
  this.scratchCtx=this.scratch.getContext("2d");this.img=this.scratchCtx.createImageData(w,h);
  this.ctx=canvas.getContext("2d");this.dirty=true;this.last=-1;this.layout(aspect,pad);
 }
 layout(aspect,pad){
  this.aspect=aspect;this.pad=pad;const W=this.scratch.width,H=this.scratch.height;
  this.canvas.width=Math.ceil(Math.max(W,H*aspect));this.canvas.height=Math.ceil(this.canvas.width/aspect);
  const factor=this.thumb?1:Math.min(3,Math.max(.35,BK[2]/pad));
  this.box={w:W*factor,h:H*factor,x:(this.canvas.width-W*factor)/2,y:(this.canvas.height-H*factor)/2};
  this.dirty=true;
 }
 setBg(bg){this.bg=bg;this.dirty=true;this.render()}
 restart(){this.t=0;this.dirty=true;this.err=null}
 seek(t){this.t=t;this.dirty=true;this.render()}
 tick(dt){if(this.playing)this.t=(this.t+dt*this.speed)%LpxHDCore.D;const f=Math.floor(this.t*LpxHDCore.FPS);if(this.dirty||f!==this.last){this.last=f;this.render()}}
 render(){
  try{
   const s=LpxHDPaintState(this.raw,this.opts,this.bg,true);
   const transportBG=this.bg==="ground"?"#292631":this.bg==="sky"?"#637092":this.bg==="dark"?"#17151e":this.bg==="light"?"#d1cadb":this.bg==="black"?"#000000":this.bg.startsWith("#")?this.bg:null;
   LpxHDCore.render(this.renderer,this.raw,s,this.t);
   this.img.data.set(this.renderer.out);this.scratchCtx.putImageData(this.img,0,0);
   const c=this.ctx,b=this.box;
   c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,this.canvas.width,this.canvas.height);
   if(transportBG){c.fillStyle=transportBG;c.fillRect(0,0,this.canvas.width,this.canvas.height)}
   c.imageSmoothingEnabled=false;c.save();
   if(this.flip){c.translate(this.canvas.width,0);c.scale(-1,1)}
   c.drawImage(this.scratch,b.x,b.y,b.w,b.h);c.restore();
   this.dirty=false;
  }catch(e){this.err=e;this.dirty=false}
 }
}
let LpxHDThumbCursor=0;
function LpxHDTickTiles(tiles,time){
 const visible=tiles.filter(x=>x.visible&&x.player?.thumb&&x.it.hdFx);
 if(!visible.length)return;
 const start=performance.now();
 for(let count=0;count<Math.min(visible.length,3);count++){
  const p=visible[(LpxHDThumbCursor++%visible.length)].player;
  const t=(time/1000)%LpxHDCore.D,frame=Math.floor(t*12);
  if(p.dirty||p.last!==frame){p.last=frame;p.t=t;p.render()}
  if(performance.now()-start>9)break;
 }
}
function LpxHDExport(player,t){
 const fx=t.hdFx,core=LpxHDCore,w=fx.W*2,h=fx.H*2,r=new core.Renderer(w,h,2);
 const state=LpxHDPaintState(fx,player.opts,"checker",false),frames=[];
 for(let i=0;i<Math.round(core.D*core.FPS);i++){
  core.render(r,fx,state,i/core.FPS);
  const c=At("canvas",{width:w,height:h}),ctx=c.getContext("2d");
  if(player.flip){const d=ctx.createImageData(w,h);for(let y=0;y<h;y++)for(let x=0;x<w;x++){let q=(y*w+x)*4,k=(y*w+w-1-x)*4;d.data[q]=r.out[k];d.data[q+1]=r.out[k+1];d.data[q+2]=r.out[k+2];d.data[q+3]=r.out[k+3];}ctx.putImageData(d,0,0);}
  else ctx.putImageData(new ImageData(r.out,w,h),0,0);
  frames.push(c);
 }
 const px=player.flip?w-state.x*2:state.x*2,py=fx.ground?((state.floorH??fx.floor??92)+state.z*core.K)*2:state.y*2;
 const settings={...state};delete settings.effectColor;
 return {frames,fps:core.FPS,loop:true,pivot:[px,py],extra:{hdSettings:settings,hdFlip:player.flip}};
}
function LpxHDExtra(p,canvas,item){
 const raw=item.hdFx, d=LpxHDCore.defaultState(raw), defaults=()=>p.opts.hd||={}, dirty=()=>{p.dirty=true}, opt=(k,v)=>{defaults()[k]=v;dirty()}, val=(k)=>p.opts.hd?.[k]??d[k];
 const sec=At("details",{className:"sec hd-controls"},At("summary",{textContent:LpxHDW(0)}));
 const setCheck=(k,j)=>{const a=At("input",{type:"checkbox",checked:p.opts.hd?.show?.[k]??d.show[k]});a.dataset.hdLayer=k;a.onchange=()=>{(defaults().show||={})[k]=a.checked;dirty()};return Se(LpxHDW(j),a)};
 const layers=[...Object.entries({prop:1,fire:2,light:3,glow:4,smoke:5,sparks:6,haze:7,obstacle:8,floorLight:9,wet:10}).map(([k,j])=>setCheck(k,j))];
 function preset(only){defaults().show=only?{...d.show,prop:false,fire:false,light:true,glow:true,smoke:false,sparks:false,haze:false,obstacle:false}:{...d.show};sec.querySelectorAll("input[data-hd-layer]").forEach(n=>n.checked=!!defaults().show[n.dataset.hdLayer]);dirty();}
 const buttons=At("div",{className:"inline"},[At("button",{className:"btn",type:"button",textContent:LpxHDW(11)}),At("button",{className:"btn",type:"button",textContent:LpxHDW(12)})]);buttons.children[0].onclick=()=>preset(true);buttons.children[1].onclick=()=>preset(false);
 const sub=At("details",{className:"sec"},[At("summary",{textContent:rt("ustawienia")}),...layers]);
 function select(opts,value,change){const a=At("select",{className:"btn"},opts.map(([k,label])=>At("option",{value:k,textContent:label,selected:k===value})));a.onchange=()=>change(a.value);return a;}
 const dragMode=select([["obj",LpxHDW(14)],["hd-light",LpxHDW(3)],["obstacle",LpxHDW(15)]],"obj",v=>{if(v==="obstacle"){(defaults().show||={}).obstacle=true;sec.querySelector("[data-hd-layer=obstacle]").checked=true;dirty()}});
 const lightColor=At("input",{type:"color",className:"sw",value:val("lightColor")||"#ffc47a"});lightColor.oninput=()=>opt("lightColor",lightColor.value);
 const resetColor=At("button",{className:"btn",type:"button",textContent:"↺",title:rt("oryginalne kolory")});resetColor.onclick=()=>{delete defaults().lightColor;lightColor.value="#ffc47a";dirty()};
 const modeLabels=LpxHDModeNames[E2]||LpxHDModeNames.en, modes=LpxHDModes.map((k,i)=>[k,modeLabels[i]]).slice(raw.kind==="elec"?5:0,raw.kind==="elec"?14:5);
 const xy={};
 const slider=(k,j,lo,hi,step,fallback)=>{const inputs=fc(val(k)??fallback,lo,hi,step,v=>opt(k,v));xy[k]=inputs;return Se(LpxHDW(j),...inputs)};
 const tint=At("input",{type:"color",className:"sw",value:p.opts.rcTint||"#3aa0ff"});let amt=fc(p.opts.rcTintK??0,0,100,1,v=>{p.opts.rcTint=tint.value;p.opts.rcTintK=v;dirty()});tint.oninput=()=>{p.opts.rcTint=tint.value;p.opts.rcTintK=+amt[0].value||100;amt.forEach(x=>x.value=p.opts.rcTintK);dirty()};
 sec.append(buttons,sub,Se(LpxHDW(13),dragMode),Se(LpxHDW(20),select(modes,val("mode"),v=>opt("mode",v))),Se(LpxHDW(21),lightColor,resetColor),Se(rt("przebarwienie"),tint,...amt),slider("floorH",16,30,119,1,raw.floor??92),slider("range",17,.3,2.5,.05,1));
 const fine=At("details",{className:"sec"},[At("summary",{textContent:LpxHDW(23)+" / Y"}),slider("lx",23,-160,160,1,0),slider("ly",24,-120,120,1,0),slider("lz",25,-6,30,1,0),slider("wind",18,-1.5,1.5,.05,0),slider("swing",19,0,35,1,raw.swing||0),slider("size",26,.3,2.2,.05,1)]);
 sec.append(fine);
 if(raw.textFx){
  const input=At("input",{type:"text",className:"txt",maxLength:24,value:val("text")??raw.textDef??""});input.oninput=()=>opt("text",input.value);sec.append(Se(LpxHDW(22),input));
  const anim=LpxHDAnimNames[E2]||LpxHDAnimNames.en,col=LpxHDColors[E2]||LpxHDColors.en;
  sec.append(Se(LpxHDW(37),select(LpxHDCore.TEXT_ANIMS.map((k,i)=>[k,anim[i]||k]),val("anim")??raw.animDef,v=>opt("anim",v))));
  sec.append(Se(LpxHDW(38),select(Object.keys(LpxHDCore.NEON_COL).map((k,i)=>[k,i===7?({pl:"Bursztynowy",en:"Amber",de:"Bernstein",fr:"Ambre",es:"Ámbar",ru:"Янтарный",zh:"琥珀色",ja:"琥珀色"}[E2]||"Amber"):col[[0,1,7,6,4,3,2,5,8,9,10,11][i]]||k]),val("ncol")??raw.ncolDef,v=>opt("ncol",v))));
 }
 canvas.style.touchAction="none";canvas.style.cursor="grab";
 let drag=null;
 function point(e){
  const a=canvas.getBoundingClientRect(),W=canvas.width,H=canvas.height,scale=Math.min(a.width/W,a.height/H);
  let x=(e.clientX-a.left-(a.width-W*scale)/2)/scale;
  const y=(e.clientY-a.top-(a.height-H*scale)/2)/scale;
  if(p.flip)x=W-x;
  return [(x-p.box.x)*raw.W/p.box.w,(y-p.box.y)*raw.H/p.box.h];
 }
 canvas.addEventListener("pointerdown",e=>{if(e.button!==0||e.ctrlKey||e.metaKey)return;const pos=point(e);if(pos[0]<0||pos[0]>raw.W||pos[1]<0||pos[1]>raw.H)return;drag={pos,id:e.pointerId};canvas.setPointerCapture(e.pointerId);canvas.style.cursor="grabbing"});
 canvas.addEventListener("pointermove",e=>{
  if(!drag||drag.id!==e.pointerId)return;const a=point(e),dx=a[0]-drag.pos[0],dy=a[1]-drag.pos[1],cl=LpxHDCore.clamp;drag.pos=a;
  if(dragMode.value==="hd-light"){opt("lx",cl((val("lx")||0)+dx,-160,160));opt("ly",cl((val("ly")||0)+dy,-120,120));for(const key of ["lx","ly"])xy[key].forEach(i=>i.value=Math.round(val(key)))}
  else if(dragMode.value==="obstacle"){const o={...d.obst,...p.opts.hd?.obst};o.x=cl(o.x+dx,0,raw.W);o.z=cl(o.z+dy/LpxHDCore.K,4,56);opt("obst",o)}
  else{opt("x",cl(val("x")+dx,0,raw.W));raw.ground?opt("z",cl(val("z")+dy/LpxHDCore.K,0,(raw.H-(val("floorH")??raw.floor??92))/LpxHDCore.K)):opt("y",cl(val("y")+dy,0,raw.H))}
 });
 ["pointerup","pointercancel","lostpointercapture"].forEach(k=>canvas.addEventListener(k,e=>{if(drag?.id===e.pointerId){drag=null;canvas.style.cursor="grab"}}));
 return sec;
}
function LpxHDEncode(c){
 const uri=c.toDataURL("image/png");
 if(!uri.startsWith("data:image/png;base64,"))throw Error("PNG canvas exceeds browser limits");
 const b=atob(uri.slice(uri.indexOf(",")+1)),out=new Uint8Array(b.length);
 for(let i=0;i<b.length;i++)out[i]=b.charCodeAt(i);
 return out;
}
