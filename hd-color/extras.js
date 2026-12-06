const LpxHDMoreWords={
pl:["Rozdzielczość","Klasyczna","Styl","Pikselowy","Retro","Gładki","Odbicia powierzchni","Bez rekwizytu","Bez światła","Wyzeruj przesunięcie światła","Otoczenie (ambient)","Siła poświaty","Ekspozycja","Ilość dymu","Ilość iskier","Ilość ciem","Czarna scena","Mapa światła","Bieżąca klatka PNG","Ustawienia JSON","Klatki PNG (ZIP)","Domyślny","Paleta światła","Własny kolor"],
en:["Resolution","Classic","Style","Pixel","Retro","Smooth","Surface reflections","No prop","No light","Reset light offset","Ambient light","Bloom strength","Exposure","Smoke amount","Spark count","Moth count","Black scene","Light map","Current PNG frame","Settings JSON","PNG frames (ZIP)","Default","Light palette","Custom color"],
de:["Auflösung","Klassisch","Stil","Pixel","Retro","Glatt","Oberflächenreflexe","Ohne Objekt","Ohne Licht","Lichtversatz zurücksetzen","Umgebungslicht","Leuchtstärke","Belichtung","Rauchmenge","Funkenanzahl","Mottenanzahl","Schwarze Szene","Lichtkarte","Aktueller PNG-Frame","Einstellungen als JSON","PNG-Frames (ZIP)","Standard","Lichtpalette","Eigene Farbe"],
fr:["Résolution","Classique","Style","Pixel","Rétro","Lisse","Reflets de surface","Sans accessoire","Sans lumière","Réinitialiser le décalage","Lumière ambiante","Intensité du halo","Exposition","Quantité de fumée","Nombre d’étincelles","Nombre de papillons","Scène noire","Carte de lumière","Image actuelle en PNG","Paramètres JSON","Images PNG (ZIP)","Par défaut","Palette lumineuse","Couleur personnalisée"],
es:["Resolución","Clásica","Estilo","Píxel","Retro","Suave","Reflejos de superficie","Sin objeto","Sin luz","Restablecer posición de la luz","Luz ambiental","Intensidad del halo","Exposición","Cantidad de humo","Cantidad de chispas","Cantidad de polillas","Escena negra","Mapa de luz","Fotograma PNG actual","Ajustes JSON","Fotogramas PNG (ZIP)","Predeterminado","Paleta de luz","Color personalizado"],
ru:["Разрешение","Классическое","Стиль","Пиксельный","Ретро","Гладкий","Отражения поверхности","Без предмета","Без света","Сбросить смещение света","Окружающий свет","Сила свечения","Экспозиция","Количество дыма","Количество искр","Количество мотыльков","Чёрная сцена","Карта освещения","Текущий кадр PNG","Настройки JSON","Кадры PNG (ZIP)","По умолчанию","Палитра освещения","Свой цвет"],
zh:["分辨率","经典","样式","像素","复古","平滑","表面反射","无道具","无灯光","重置灯光偏移","环境光","辉光强度","曝光","烟雾量","火花数量","飞蛾数量","黑色场景","光照贴图","当前帧 PNG","设置 JSON","PNG 帧（ZIP）","默认","灯光色板","自定义颜色"],
ja:["解像度","クラシック","スタイル","ピクセル","レトロ","滑らか","表面の反射","小物なし","光なし","光のオフセットをリセット","環境光","光のにじみの強さ","露出","煙の量","火花の数","蛾の数","黒い背景","ライトマップ","現在のフレーム PNG","設定 JSON","PNG フレーム（ZIP）","既定","光のパレット","カスタム色"]};
function LpxHDM(i){return (LpxHDMoreWords[E2]||LpxHDMoreWords.en)[i]}
const LpxHDFireLabels={
pl:["Ogień","Świeca","Niebieski","Zielony","Fioletowy","Dusza","Demoniczny","Złoty","Różowy","Biały","Chemiczny","Czerwony"],
en:["Fire","Candle","Blue","Green","Purple","Soul","Demonic","Gold","Pink","White","Chemical","Red"],
de:["Feuer","Kerze","Blau","Grün","Violett","Seele","Dämonisch","Gold","Rosa","Weiß","Chemisch","Rot"],
fr:["Feu","Bougie","Bleu","Vert","Violet","Âme","Démoniaque","Or","Rose","Blanc","Chimique","Rouge"],
es:["Fuego","Vela","Azul","Verde","Morado","Alma","Demoníaco","Dorado","Rosa","Blanco","Químico","Rojo"],
ru:["Огонь","Свеча","Синий","Зелёный","Фиолетовый","Душа","Демонический","Золотой","Розовый","Белый","Химический","Красный"],
zh:["火焰","烛光","蓝色","绿色","紫色","灵魂","恶魔","金色","粉色","白色","化学火焰","红色"],
ja:["炎","ろうそく","青","緑","紫","魂","悪魔","金","ピンク","白","化学炎","赤"]};
const LpxHDLightLabels={
pl:["Ciepły","Żarówka","Sodowy","Neutralny","Zimny","LED","Zielony","Czerwony","Niebieski","Fioletowy","UV","Różowy","Żółty","Turkus"],
en:["Warm","Incandescent","Sodium","Neutral","Cool","LED","Green","Red","Blue","Purple","UV","Pink","Yellow","Turquoise"],
de:["Warm","Glühlampe","Natrium","Neutral","Kalt","LED","Grün","Rot","Blau","Violett","UV","Rosa","Gelb","Türkis"],
fr:["Chaud","Incandescent","Sodium","Neutre","Froid","LED","Vert","Rouge","Bleu","Violet","UV","Rose","Jaune","Turquoise"],
es:["Cálido","Incandescente","Sodio","Neutro","Frío","LED","Verde","Rojo","Azul","Morado","UV","Rosa","Amarillo","Turquesa"],
ru:["Тёплый","Лампа накаливания","Натриевый","Нейтральный","Холодный","Светодиод","Зелёный","Красный","Синий","Фиолетовый","УФ","Розовый","Жёлтый","Бирюзовый"],
zh:["暖光","白炽灯","钠灯","中性","冷光","LED","绿色","红色","蓝色","紫色","紫外光","粉色","黄色","青绿色"],
ja:["暖色","白熱灯","ナトリウム灯","中間色","寒色","LED","緑","赤","青","紫","紫外線","ピンク","黄","ターコイズ"]};
function LpxHDPaletteValue(id){return id.startsWith("hdflame:")?LpxHDCore.FIRE[id.slice(8)]:kit[id]}
function LpxHDPaletteOptions(t){
 const base=Object.keys(kit).map(A=>At("option",{value:A,textContent:A}));
 if(t.hdFx&&t.hdFx.kind!=="elec"){const labels=LpxHDFireLabels[E2]||LpxHDFireLabels.en; base.push(...Object.keys(LpxHDCore.FIRE).map((id,i)=>At("option",{value:"hdflame:"+id,textContent:LpxHDW(0)+" · "+labels[i]})))}
 return base;
}
function LpxHDDim(player){const sc=player.opts.hd?.res===1?1:2;return [player.raw.W*sc,player.raw.H*sc,sc]}
function LpxHDFrame(player,renderer,state,t){
 const w=renderer.W,h=renderer.H;
 LpxHDCore.render(renderer,player.raw,state,t);
 const c=At("canvas",{width:w,height:h}),ctx=c.getContext("2d");
 if(player.flip){
  const d=ctx.createImageData(w,h);
  for(let y=0;y<h;y++)for(let x=0;x<w;x++){let q=(y*w+x)*4,k=(y*w+w-1-x)*4;d.data[q]=renderer.out[k];d.data[q+1]=renderer.out[k+1];d.data[q+2]=renderer.out[k+2];d.data[q+3]=renderer.out[k+3];}
  ctx.putImageData(d,0,0);
 }else ctx.putImageData(new ImageData(renderer.out,w,h),0,0);
 return c;
}
function LpxHDExportState(player){return LpxHDPaintState(player.raw,player.opts,player.bg==="hd:mapa-swiatla"?player.bg:"checker",false)}
function LpxHDExport(player,t){
 const fx=t.hdFx,core=LpxHDCore,[w,h,sc]=LpxHDDim(player),r=new core.Renderer(w,h,sc);
 const state=LpxHDExportState(player),frames=[];
 for(let i=0;i<Math.round(core.D*core.FPS);i++)frames.push(LpxHDFrame(player,r,state,i/core.FPS));
 const px=player.flip?w-state.x*sc:state.x*sc,py=fx.ground?((state.floorH??fx.floor??92)+state.z*core.K)*sc:state.y*sc;
 const settings={...state};delete settings.effectColor;
 return {frames,fps:core.FPS,loop:true,pivot:[px,py],extra:{hdSettings:settings,hdFlip:player.flip}};
}
function LpxHDExportTools(f,t,box){
 const base=t.hdFx.id;
 const make=(key,action)=>{const a=At("button",{className:"btn",type:"button",textContent:LpxHDM(key)});a.onclick=async()=>{a.disabled=true;try{await action()}catch(e){S0(e.message||String(e),true)}finally{a.disabled=false}};return a};
 const frame=make(18,()=>{const [w,h,sc]=LpxHDDim(f),r=new LpxHDCore.Renderer(w,h,sc);const c=LpxHDFrame(f,r,LpxHDExportState(f),f.t);qk(new Blob([LpxHDEncode(c)],{type:"image/png"}),base+"-frame.png")});
 const settings=()=>{const [w,h]=LpxHDDim(f);const state=LpxHDExportState(f);delete state.effectColor;return {effect:t.id,width:w,height:h,fps:LpxHDCore.FPS,flip:f.flip,previewBg:f.bg,params:f.opts,state}};
 const js=make(19,()=>qk(new Blob([JSON.stringify(settings(),null,2)],{type:"application/json"}),base+"-settings.json"));
 const zip=make(20,()=>{const x=LpxHDExport(f,t),files=x.frames.map((c,i)=>({name:base+"/frames/"+String(i).padStart(3,"0")+".png",data:LpxHDEncode(c)}));files.push({name:base+"/settings.json",data:new TextEncoder().encode(JSON.stringify(settings(),null,2))});qk(EDt(files),base+"-frames.zip")});
 box.append(At("div",{className:"inline hd-export-aux"},[frame,js,zip]));
}
