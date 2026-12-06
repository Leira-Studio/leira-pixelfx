const LpxHDCore=window.PF;
const LpxHDCategory={
"Pochodnie":"hd-torches","Kosze, śmieci i ogniska":"hd-fires","Świece, lampy i palniki":"hd-candles",
"Żarówki i lampy elektryczne":"hd-electric","Magia i efekty specjalne":"hd-magic",
"Iskry, natura i zjawiska":"hd-sparks","Żarówki, neony i LED":"hd-neon",
"Poświaty":"hd-glows","Odblaski i refleksy":"hd-reflections","Latarki":"hd-flashlights"};
const LpxHDFx=LpxHDCore.EFFECTS.map(fx=>({kind:"fx",id:"fire-hd/"+fx.id,name:fx.name,cat:LpxHDCategory[fx.cat],hdFx:fx,meta:{desc:fx.desc,size:[fx.W,fx.H],loop:true,duration:LpxHDCore.D,tags:[fx.cat,"HD","light","światło"]}}));
const LpxHDCats=Object.entries(LpxHDCategory).map(([name,id])=>({id:"leira-"+id,name:name+" · HD",blurb:"Oryginalne efekty Leira HD: podgląd z otoczeniem, niezależne warstwy i eksport bez tła."}));
function LpxHDThumb(tile) {
  const f=tile.it.hdFx;
  tile.player={aspect:Nit(tile),pad:1,layout(a){this.aspect=a},tick(){}};
  requestAnimationFrame(()=>{
    if(!tile.fig.isConnected||!tile.visible){tile.player=null;return;}
    try {
      const r=new LpxHDCore.Renderer(f.W,f.H);
      LpxHDCore.render(r,f,{...LpxHDCore.defaultState(f),preview:true},.94);
      tile.cv.width=f.W;tile.cv.height=f.H;
      tile.cv.getContext("2d").putImageData(new ImageData(r.out,f.W,f.H),0,0);
    } catch(e) {tile.fig.classList.add("broken");tile.fig.title=e.message;}
  });
}
function LpxHDActive(page,active){page.hdFrame?.contentWindow?.postMessage({lpxHdActive:active},"*");}
function LpxHDOpen(item) {
  const key=item.id, frame=document.createElement("iframe");
  frame.setAttribute("sandbox","allow-scripts allow-downloads");
  frame.title=item.name;
  frame.style.cssText="display:block;width:100%;height:100%;min-height:0;border:0;background:#15111d";
  const root=At("div",{className:"page lpx-hd-page"},[frame]);
  root.style.cssText="height:100%;min-height:0;padding:0;overflow:hidden";
  const tab=At("div",{className:"tab",role:"tab"},[At("span",{className:"tdot kod"}),At("span",{className:"tname",textContent:item.name}),At("button",{className:"tx",type:"button",textContent:"×",title:rt("zamknij kartę")})]);
  tab.dataset.key=key;
  tab.onclick=e=>e.target.classList.contains("tx")?Bd(key):lc(key);
  tab.addEventListener("auxclick",e=>e.button===1&&Bd(key));
  const page={sync(){}};
  const record={key,it:item,btn:tab,root,hdFrame:frame,player:{aspect:1,pad:1,tick(){},layout(){}},page};
  nn("#tabs").append(tab);nn("#pages").append(root);Bn.push(record);
  frame.addEventListener("load",()=>LpxHDActive(record,C1===key));
  frame.srcdoc=LpxHDHead+"<script>const LPX_SELECTED="+JSON.stringify(item.hdFx.id)+";"+document.getElementById("lpx-hd-engine").textContent+LpxHDUI+"</scr"+"ipt></body></html>";
  lc(key);
}
