def controls(s,rep):
 from pathlib import Path
 s=rep(s,'s.lightOverride=v.lightColor;', 's.lightOverride=v.lightColor||LpxHDCore.LIGHT_COL[v.lcol];')
 s=rep(s,'function LpxHDW(i){',Path('extras.js').read_text()+'\nfunction LpxHDW(i){')
 s=rep(s,',["checker",LpxHDW(36)],...Wit',',["hd:czarne",LpxHDM(16)],["hd:mapa-swiatla",LpxHDM(17)],["checker",LpxHDW(36)],...Wit')
 s=rep(s,'this.bg="hd:original";this.thumb=!!params?.hdThumb;this.err=null;','this.bg=this.opts.hd?.bgChoice||"hd:original";this.thumb=!!params?.hdThumb;this.err=null;this.vx=0;this.vy=0;')
 s=rep(s,'const sc=this.thumb?1:2,w=this.raw.W*sc,h=this.raw.H*sc;','const sc=this.thumb?1:(this.opts.hd?.res===1?1:2),w=this.raw.W*sc,h=this.raw.H*sc;\n  this.fx={...src,meta:{...src.meta,size:[w,h]}};')
 s=rep(s,' setBg(bg){this.bg=bg;this.dirty=true;this.render()}',''' setBg(bg){this.bg=bg;if(!this.thumb)(this.opts.hd||={}).bgChoice=bg;this.dirty=true;this.render()}
 resizeResolution(sc){
  sc=sc===1?1:2;if(this.renderer.sc===sc)return;
  (this.opts.hd||={}).res=sc;
  const w=this.raw.W*sc,h=this.raw.H*sc;
  this.renderer=new LpxHDCore.Renderer(w,h,sc);this.scratch.width=w;this.scratch.height=h;
  this.img=this.scratchCtx.createImageData(w,h);this.fx.meta={...this.fx.meta,size:[w,h]};
  this.layout(this.aspect,this.pad);this.render();
 }''')
 s=rep(s,'const s=LpxHDPaintState(this.raw,this.opts,this.bg,true);','const s=LpxHDPaintState(this.raw,this.opts,this.bg,true);s.vx=this.vx;s.vy=this.vy;this.vx*=.82;this.vy*=.82;')
 a=s.index('function LpxHDExport(player,t){',s.index('let LpxHDThumbCursor'))
 b=s.index('function LpxHDExtra(',a)
 s=s[:a]+s[b:]
 s=rep(s,'const a=At("input",{type:"checkbox",checked:p.opts.hd?.show?.[k]??d.show[k]});a.dataset.hdLayer=k;a.onchange=()=>{(defaults().show||={})[k]=a.checked;dirty()};return Se(LpxHDW(j),a)','const a=At("input",{type:"checkbox",checked:p.opts.hd?.show?.[k]??d.show[k]});a.dataset.hdLayer=k;a.onchange=()=>{(defaults().show||={})[k]=a.checked;dirty()};return Se(j<0?LpxHDM(-j):LpxHDW(j),a)')
 s=rep(s,'haze:7,obstacle:8,floorLight:9,wet:10','haze:7,obstacle:8,wet:10,refl:-6')
 a=s.index(' function preset(only){');b=s.index(' const sub=At(',a)
 s=s[:a]+''' function preset(which){
  defaults().show=which==="only"?{...d.show,prop:false,fire:false,light:true,glow:true,smoke:false,sparks:false,haze:false,obstacle:false}:which==="noprop"?{...d.show,prop:false}:which==="nolight"?{...d.show,light:false}:{...d.show};
  sec.querySelectorAll("input[data-hd-layer]").forEach(n=>n.checked=!!defaults().show[n.dataset.hdLayer]);dirty();
 }
 const buttons=At("div",{className:"inline"},[["only",LpxHDW(11)],["all",LpxHDW(12)],["noprop",LpxHDM(7)],["nolight",LpxHDM(8)]].map(([key,textContent])=>{const b=At("button",{className:"btn",type:"button",textContent});b.onclick=()=>preset(key);return b;}));
'''+s[b:]
 a=s.index(' const lightColor=At(');b=s.index(' const modeLabels=',a)
 s=s[:a]+''' const lightKey=()=>val("lcol")||raw.lcolDef||"";
 const lightColor=At("input",{type:"color",className:"sw",value:val("lightColor")||LpxHDCore.LIGHT_COL[lightKey()]||"#ffc47a"});
 const lightLabels=LpxHDLightLabels[E2]||LpxHDLightLabels.en;
 const lightPreset=select([["",LpxHDM(21)],...Object.keys(LpxHDCore.LIGHT_COL).map((k,i)=>[k,lightLabels[i]]),["custom",LpxHDM(23)]],val("lightColor")?"custom":lightKey(),v=>{
  if(v==="custom"){opt("lightColor",lightColor.value);return}
  delete defaults().lightColor;opt("lcol",v||null);lightColor.value=LpxHDCore.LIGHT_COL[v||raw.lcolDef]||"#ffc47a";
 });
 lightColor.oninput=()=>{opt("lightColor",lightColor.value);lightPreset.value="custom"};
 const resetColor=At("button",{className:"btn",type:"button",textContent:"↺",title:rt("oryginalne kolory")});resetColor.onclick=()=>{delete defaults().lightColor;delete defaults().lcol;lightPreset.value=lightKey();lightColor.value=LpxHDCore.LIGHT_COL[lightKey()]||"#ffc47a";dirty()};
'''+s[b:]
 # Style, resolution, numeric ranges and named palettes are additive but share the existing state.
 s=rep(s,'return Se(LpxHDW(j),...inputs)','return Se(j<0?LpxHDM(-j):LpxHDW(j),...inputs)')
 s=rep(s,'sec.append(buttons,sub,Se(LpxHDW(13),dragMode),','''const resolution=select([["2","HD 320×240"],["1",LpxHDM(1)+" 160×120"]],String(p.opts.hd?.res===1?1:2),v=>{p.resizeResolution(+v);p.onHDResolution?.()});
 const style=select([["pixel",LpxHDM(3)],["retro",LpxHDM(4)],["gladki",LpxHDM(5)]],val("style"),v=>opt("style",v));
 sec.append(buttons,setCheck("floorLight",9),sub,Se(LpxHDM(0),resolution),Se(LpxHDM(2),style),Se(LpxHDW(13),dragMode),''')
 s=rep(s,'Se(LpxHDW(21),lightColor,resetColor)','Se(LpxHDW(21),lightPreset,lightColor,resetColor)')
 s=rep(s,' sec.append(fine);',''' const resetLight=At("button",{type:"button",className:"btn",textContent:LpxHDM(9)});
 resetLight.onclick=()=>{for(const k of ["lx","ly","lz"]){opt(k,0);xy[k].forEach(i=>i.value=0)}};
 fine.append(resetLight,slider("ambient",-10,0,.8,.01,.12),slider("glow",-11,0,2.5,.05,1),slider("exposure",-12,.4,3,.05,1.5));
 if(raw.kind==="elec")fine.append(slider("bugs",-15,0,30,1,0));
 else fine.append(slider("smoke",-13,0,100,1,0),slider("sparks",-14,0,90,1,0));
 sec.append(fine);''')
 s=rep(s,' canvas.style.touchAction="none";canvas.style.cursor="grab";',''' canvas.style.touchAction="none";canvas.style.cursor="grab";canvas.tabIndex=0;
 function spin(deg){
  const before=p.opts.angle===undefined?(raw.angle||0):p.opts.angle*180/Math.PI;
  const value=(((before+deg+180)%360+360)%360)-180;
  p.opts.angle=value*Math.PI/180;
  p.vx+=Math.cos(p.opts.angle)*deg*10;
  const row=Array.from(canvas.closest(".page")?.querySelectorAll(".panel .prow")||[]).find(x=>x.querySelector("label")?.textContent===rt("obrót (°)"));
  row?.querySelectorAll("input").forEach(i=>i.value=Math.round(value));dirty();
 }
 canvas.addEventListener("wheel",e=>{if(!raw.rot||e.ctrlKey||e.metaKey||!e.deltaY)return;e.preventDefault();spin((e.deltaY>0?1:-1)*(e.shiftKey?2:8));},{passive:false});
 canvas.addEventListener("keydown",e=>{
  if(e.ctrlKey||e.metaKey||e.altKey)return;const k=e.key.toLowerCase();
  if(raw.rot&&(k==="q"||k==="e")){e.preventDefault();spin(k==="q"?-10:10);}
  else if(k==="arrowleft"||k==="arrowright"){e.preventDefault();const list=LpxHDFx.filter(fOt),i=list.findIndex(x=>x.id===item.id),n=list.length;if(i>=0&&n){I2(list[(i+n+(k==="arrowleft"?-1:1))%n]);}}
  else if(k==="escape"){e.preventDefault();const active=Bn.find(x=>x.player===p);if(active)Bd(active.key);}
 });''')
 s=rep(s,'drag={pos,id:e.pointerId};canvas.setPointerCapture','canvas.focus({preventScroll:true});drag={pos,id:e.pointerId,at:performance.now()};canvas.setPointerCapture')
 s=rep(s,'cl=LpxHDCore.clamp;drag.pos=a;','cl=LpxHDCore.clamp,now=performance.now(),dt=Math.max(8,now-drag.at)/1000;drag.pos=a;drag.at=now;')
 s=rep(s,'else{opt("x",cl(val("x")+dx,0,raw.W));','else{p.vx=LpxHDCore.lerp(p.vx,cl(dx/dt,-1000,1000),.5);p.vy=LpxHDCore.lerp(p.vy,cl(dy/dt,-1000,1000),.5);opt("x",cl(val("x")+dx,0,raw.W));')
 # Change existing palette and rotation controls, not add competing controls.
 s=rep(s,'...Object.keys(kit).map(p=>At("option",{value:p,textContent:p}))]);u.onchange=()=>{u.value&&(n.opts.palette=kit[u.value].slice(),l.set(n.opts.palette),a())};','...LpxHDPaletteOptions(t)]);u.onchange=()=>{u.value&&(n.opts.palette=LpxHDPaletteValue(u.value).slice(),l.set(n.opts.palette),a())};')
 s=rep(s,'fc(Math.round((n.opts.angle||0)*180/Math.PI),-180,180,1,','fc(Math.round((n.opts.angle??((t.hdFx?.angle||0)*Math.PI/180))*180/Math.PI),-180,180,1,')
 s=rep(s,'b.append(...E,P,...D,...(t.hdFx?[LpxHDExtra(f,s,t)]:[]),O,j);','if(t.hdFx){f.onHDResolution=I;LpxHDExportTools(f,t,O)}b.append(...E,P,...D,...(t.hdFx?[LpxHDExtra(f,s,t)]:[]),O,j);')
 return s
