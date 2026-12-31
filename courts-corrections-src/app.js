var PAL={
 satellite:{g:{prop:["#8e7c9c","#a292b0","#b6a8c3"],work:["#4f8f6e","#74ab90"],fisc:["#3d7f8c","#5796a2","#71acb7","#8bc2cc"],rule:["#7f8f4a","#97a663","#afbd7d"]},
   ramp:["#1d3322","#2f5636","#4d7a4e","#7ba272","#b3d39a"],
   ui:["#4f7a52","#b3d39a","#0a120c"],card:"rgba(10,18,12,.94)",edge:"#2a3d2c",halo:"#000000",ring:"#cfe3bd",stroke:"rgba(255,255,255,.80)",nod:"rgba(150,165,150,.14)"},
 atlas:{g:{prop:["#958fb6","#a7a2c4","#bab6d2"],work:["#6aa595","#86b8a9"],fisc:["#6b94ae","#84a7be","#9dbacd","#b6cddc"],rule:["#9ca97f","#aeb995","#c0c9ab"]},
   ramp:["#1c3532","#2f5650","#4f7a6e","#7fa395","#b8cfc0"],
   ui:["#3d6e66","#a8cbc1","#081211"],card:"rgba(9,19,19,.94)",edge:"#233a38",halo:"#000000",ring:"#c6dcd4",stroke:"rgba(255,255,255,.82)",nod:"rgba(150,172,166,.13)"},
 night:{g:{prop:["#8f86c0","#a59ecd","#bbb5da"],work:["#5fa893","#7cbda9"],fisc:["#4f82b4","#6a98c4","#85aed4","#a0c4e2"],rule:["#9aa7bc","#afbacc","#c4ccdb"]},
   ramp:["#22384f","#3d5f80","#6b8caa","#9fb8cf","#cfdce8"],
   ui:["#326c9f","#95c6e4","#06101c"],card:"rgba(8,16,26,.94)",edge:"#1d3147",halo:"#000000",ring:"#a9bdd0",stroke:"rgba(255,255,255,.82)",nod:"rgba(140,160,180,.12)"},
 hell:{g:{prop:["#b06a72","#c4848a","#d79ea3"],work:["#8e4a42","#a9655b"],fisc:["#7a3237","#95484c","#af5f62","#c87a7c"],rule:["#b58a80","#c7a097","#d9b6ae"]},
   ramp:["#4a1f24","#7a3237","#a85a54","#d09289","#efd0c8"],
   ui:["#8e3a3e","#e8aaa4","#14080a"],card:"rgba(22,9,11,.94)",edge:"#4a2226",halo:"#000000",ring:"#f2dcd6",stroke:"rgba(255,255,255,.80)",nod:"rgba(180,140,135,.12)"},
 outlines:{g:{prop:["#8d7fa8","#a194b8","#b5a9c7"],work:["#4f9b94","#6fb0aa"],fisc:["#5a7596","#738ba8","#8da2b9","#a6b8cb"],rule:["#8d8370","#a29887","#b7ae9f"]},
   ramp:["#2f3843","#4d5a69","#74808f","#a0aab5","#d3d9de"],
   ui:["#4f6f8f","#a9c4dc","#0c1012"],card:"rgba(14,18,20,.94)",edge:"#2c3640",halo:"#000000",ring:"#e2e5e8",stroke:"rgba(255,255,255,.82)",nod:"rgba(150,160,170,.12)"}
};
PAL.satellite.cul={party:"#d39aa6",assoc:"#8fb8cf",corp:"#b49bd0",gov:"#e6e2d8",net:"#c9b8a6",intl:"#8fc0b5"};
PAL.atlas.cul={party:"#cf9aa6",assoc:"#93bccf",corp:"#b8a2d2",gov:"#e3ddcf",net:"#c9b8a2",intl:"#93c4b8"};
PAL.night.cul={party:"#d7a1ad",assoc:"#9fd0c4",corp:"#c2b2e3",gov:"#eef1f4",net:"#d2c2ae",intl:"#a9c0e0"};
PAL.hell.cul={party:"#f2e3dd",assoc:"#a7bfcc",corp:"#c7b6d9",gov:"#8fb39a",net:"#b9a58f",intl:"#9fc9c2"};
PAL.outlines.cul={party:"#c98f9c",assoc:"#8fb2c9",corp:"#ae9ccf",gov:"#dfe3e6",net:"#c9b8a6",intl:"#8fc0b5"};
PAL.satellite.cul.prof="#a7a9b4";PAL.atlas.cul.prof="#aaaeba";PAL.night.cul.prof="#b9bcc8";PAL.hell.cul.prof="#b8b0b4";PAL.outlines.cul.prof="#a9adb6";
PAL.satellite.fo={F:"#ece6da",I:"#c9b49c",S:"#9fb6c4",R:"#d4b0ae",U:"#a8a8a8"};
PAL.atlas.fo={F:"#e8e0cf",I:"#c8b49e",S:"#9fbccb",R:"#d2aeab",U:"#a9aba8"};
PAL.night.fo={F:"#ece9e2",I:"#cdb9a2",S:"#a9c0d4",R:"#d9b6b8",U:"#9aa3ad"};
PAL.hell.fo={F:"#f5ece6",I:"#d2bba3",S:"#adc2cf",R:"#e3c2bd",U:"#b0a5a3"};
PAL.outlines.fo={F:"#e9e5dd",I:"#c7b39c",S:"#a3b8ca",R:"#d0aeae",U:"#a3a7ab"};
/* Built to Convict: application. Layout and behaviour follow inequality.html. */
var curBase="satellite",P=PAL.satellite;
var GOF={};GROUPS.forEach(function(g){g[2].forEach(function(f,i){GOF[f]=[g[0],i,g[2].length]})});
var CKIND={gov:"Prison administration",corp:"Company paid to run prisons"};
var CORDER=["gov","corp"];
var CROLE={benefits:["Is paid for it","Earns its income from contracts to hold people in prison or detention."],
  enables:["Runs it","The public body that holds the prisoners and answers for how they are held."]};
var RKIND={X:["Executions carried out, 2025","Executions Amnesty International recorded in the country in 2025"],
  S:["Death sentences passed, 2025","Death sentences Amnesty International recorded in the country in 2025"]};
var RORDER=["X","S"];
var DPLAB={A:"Abolished for all crimes",O:"Abolished except for exceptional crimes",P:"In law, no execution for ten years or more",R:"In use"};
var CU={};CULP.forEach(function(c){CU[c.id]=c});
var RG={};RINGS.forEach(function(r){RG[r.id]=r});
var MC={};MECHS.forEach(function(m){MC[m.id]=m});
var FAM={};FAMS.forEach(function(f){FAM[f[0]]={k:f[0],n:f[1],d:f[2]}});

/* ---------- measures for the shading ---------- */
function W(i){return (IND[i]||{}).wpb||{}}
function wv(i,k){var x=W(i)[k];return x?x.v:null}
function tv(iso,key){var y=S.yr||"now";if(y==="now")return wv(iso,key==="tot"?"total":key);var t=TREND[iso];if(!t||!t[key])return null;var v=t[key][y];return v==null?null:v}
function tchg(iso){var t=TREND[iso];if(!t||!t.rate||!t.rate.y00||t.rate.now==null)return null;return +(100*(t.rate.now-t.rate.y00)/t.rate.y00).toFixed(1)}
function wj(i,k){var x=(IND[i]||{}).wjp;return x&&x[k]!=null?x[k]:null}
var SHADE=[
 {k:"none",n:"No shading",def:"Countries are left unshaded. Click any of them to read what is recorded there.",get:function(){return null}},
 {k:"rate",n:"People in prison per 100,000 residents",unit:"",dp:0,yrs:true,get:function(d,i){return tv(i,"rate")},
  def:"What it is: the number of people in prison for every 100,000 people living in the country. It lets a small country be compared with a large one.",
  note:"World Prison Brief, latest figure for each country; 2000 and 2010 from the Brief's trend tables. Counting rules differ: some countries leave out police cells or pre-trial facilities run by another ministry."},
 {k:"drate",n:"Change in the prison rate since 2000",unit:"%",dp:0,get:function(d,i){return tchg(i)},
  def:"What it is: how much the number of prisoners per 100,000 residents has risen (or fallen, if negative) between 2000 and the latest figure, in per cent.",
  note:"World Prison Brief trend tables. Darker means the rate rose more."},
 {k:"pre",n:"Prisoners not yet tried or sentenced",unit:"%",dp:1,yrs:true,get:function(d,i){return tv(i,"pre")},
  def:"What it is: out of everyone in prison, the percentage who are waiting for a trial or a final sentence. No court has finished deciding their case.",
  note:"World Prison Brief. 2000 and 2010 from its pre-trial trend tables, where it publishes them."},
 {k:"occ",n:"How full the prisons are",unit:"%",dp:0,get:function(d,i){return wv(i,"occ")},
  def:"What it is: the prison population as a percentage of the number of places the government says the prisons have. Over 100 means more prisoners than places.",
  note:"World Prison Brief occupancy level, based on each country's official capacity. Capacity is defined by the country itself, so a system can look less crowded simply by allowing less space per person."},
 {k:"dp",n:"Death penalty",cat:{A:0,O:1,P:2,R:4},get:function(d){return d.dp||null},
  def:"What it is: whether the state may execute people. Amnesty International's four groups, as of 31 December 2025.",
  note:"Amnesty International, Death Sentences and Executions 2025, Annex II."},
 {k:"w8",n:"Criminal justice score",unit:"",dp:2,rev:true,get:function(d,i){return wj(i,"8")},
  def:"What it is: a score from 0 to 1 for how well the criminal justice system works and how fairly, built from surveys of households and legal experts. Higher is better.",
  note:"World Justice Project Rule of Law Index 2025, factor 8. This scale runs the other way: darker is a lower score."},
 {k:"w85",n:"Criminal courts free of corruption",unit:"",dp:2,rev:true,get:function(d,i){return wj(i,"8.5")},
  def:"What it is: a score from 0 to 1 for whether police, prosecutors and judges in criminal cases are free of bribery and improper influence. 1 is clean.",
  note:"World Justice Project 2025, sub-factor 8.5. Darker is a lower score, meaning more reported corruption."},
 {k:"w86",n:"Criminal courts free of government pressure",unit:"",dp:2,rev:true,get:function(d,i){return wj(i,"8.6")},
  def:"What it is: a score from 0 to 1 for whether the criminal courts decide cases without improper influence from the government. 1 is free.",
  note:"World Justice Project 2025, sub-factor 8.6. Darker is a lower score."},
 {k:"w87",n:"Due process and rights of the accused",unit:"",dp:2,rev:true,get:function(d,i){return wj(i,"8.7")},
  def:"What it is: a score from 0 to 1 for whether suspects are presumed innocent, can see a lawyer, are not held or abused unlawfully, and get a fair hearing.",
  note:"World Justice Project 2025, sub-factor 8.7. Darker is a lower score."},
 {k:"w83",n:"Prisons that reduce reoffending",unit:"",dp:2,rev:true,get:function(d,i){return wj(i,"8.3")},
  def:"What it is: a score from 0 to 1 for whether the correctional system is effective in reducing criminal behaviour, in the World Justice Project's wording.",
  note:"World Justice Project 2025, sub-factor 8.3. Darker is a lower score."},
 {k:"count",n:"Number of rules recorded here",unit:"",dp:0,get:function(d,i){return MCOUNT[i]||null},
  def:"What it is: a count of how many separate rules and practices this map records for each country. It measures how much has been written up, not how unjust the country is.",
  note:"Highest where the most research has been done so far."}
];
var SH={};SHADE.forEach(function(s){SH[s.k]=s});

/* ---------- glossary ---------- */
var GLRX=null;
function buildGl(){var terms=GLAUTO.slice().sort(function(a,b){return b.length-a.length});
  GLRX=new RegExp("\\b("+terms.map(function(t){return t.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")}).join("|")+")\\b","i")}
function gl(html){
  if(!GLRX)buildGl();
  var out="",rest=html,used={},guard=0;
  while(guard++<40){
    var m=GLRX.exec(rest);if(!m)break;
    var raw=m[1],key=(GLALIAS[raw.toLowerCase()]||raw.toLowerCase()),def=GLKEY[key];
    if(!def||used[key]){out+=rest.slice(0,m.index+raw.length);rest=rest.slice(m.index+raw.length);continue}
    used[key]=1;
    out+=rest.slice(0,m.index)+"<span class='gt' data-g=\""+key.replace(/"/g,"")+"\">"+raw+"</span>";
    rest=rest.slice(m.index+raw.length);
  }
  return out+rest;
}
function glLabel(label,key){return GLKEY[key]?"<span class='gt' data-g=\""+key+"\">"+label+"</span>":label}
var GLKEY={};Object.keys(GLOSS).forEach(function(k){GLKEY[k.toLowerCase()]=GLOSS[k]});
var GLALIAS={};Object.keys(GLALIASRAW).forEach(function(k){GLALIAS[k.toLowerCase()]=GLALIASRAW[k].toLowerCase()});
var GLAUTO=GLAUTORAW.slice();

/* ---------- state ---------- */
var S={yr:"now",shade:"rate",q:"",sel:null,light:false,ck:{gov:true,corp:true},rk:{X:true,S:true}};
function esc(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function fcol(k){var g=GOF[k];if(!g||!P.g||!P.g[g[0]])return "#9aa3ad";var a=P.g[g[0]];return a[Math.min(g[1],a.length-1)]}
function cname(i){return CNAME[i]||i}
function nf(v,dp){if(v==null)return "";return Number(v).toLocaleString("en-GB",{minimumFractionDigits:dp||0,maximumFractionDigits:dp||0})}
function dim(on){var d=document.getElementById("det");if(d)d.classList.toggle("dim",!!on)}
function placeCard(el,evt){
  var w=330,h=Math.min(el.offsetHeight||300,innerHeight-40);
  var x=evt?evt.clientX+16:innerWidth-w-16,y=evt?evt.clientY+10:80;
  el.style.left=Math.max(10,Math.min(x,innerWidth-w-10))+"px";
  el.style.top=Math.max(10,Math.min(y,innerHeight-h-10))+"px";
}

/* ---------- shading ---------- */
var BREAKS=null;
function computeBreaks(){
  var s=SH[S.shade];
  if(!s||s.k==="none"||s.cat){BREAKS=null;return}
  var vals=[],keep=S.yr,yrs=s.yrs?["y00","y10","now"]:[S.yr];
  yrs.forEach(function(y){S.yr=y;Object.keys(IND).forEach(function(i){var v=s.get(IND[i]||{},i);if(v!=null&&isFinite(v))vals.push(v)})});
  S.yr=keep;
  if(!vals.length){BREAKS=null;return}
  vals.sort(function(a,b){return a-b});
  function q(p){var x=(vals.length-1)*p,lo=Math.floor(x),hi=Math.ceil(x);return vals[lo]+(vals[hi]-vals[lo])*(x-lo)}
  BREAKS=[q(.2),q(.4),q(.6),q(.8)];
}
function shadeOf(iso){
  var s=SH[S.shade];
  if(!s||s.k==="none")return null;
  var v=s.get(IND[iso]||{},iso);
  if(s.cat){if(v==null||s.cat[v]==null)return null;return {v:v,b:s.cat[v],c:P.ramp[s.cat[v]]}}
  if(!BREAKS||v==null||!isFinite(v))return null;
  var b=0;for(var k=0;k<BREAKS.length;k++)if(v>BREAKS[k])b=k+1;
  if(s.rev)b=4-b;
  return {v:v,b:b,c:P.ramp[b]};
}
function shadeText(s,sh){return s.cat?DPLAB[sh.v]:nf(sh.v,s.dp)+(s.unit||"")}

/* ---------- map ---------- */
var ready=false,map=null,hoverIso=null;
var BM=CulpritsBasemaps.create("map",{initial:"satellite",projection:"globe",plate:window.PLATE_IMG,
  center:[8,22],zoom:1.7,
  onApply:function(k){
    P=PAL[k]||PAL.satellite;curBase=k;S.light=!!P.light;
    var rs=document.documentElement.style;
    rs.setProperty("--accent",P.ui[0]);rs.setProperty("--accent-hi",P.ui[1]);
    rs.setProperty("--bg",P.ui[2]);rs.setProperty("--card",P.card);rs.setProperty("--line",P.edge);
    document.body.classList.toggle("lightbase",S.light);
    if(ready){paintCountries();drawKey();drawLeg();drawBase();if(S.sel)openCountry(S.sel,true)}
  },
  onReady:function(){init()}});
map=window.btcMap=BM.maplibre;
map.addControl(new maplibregl.NavigationControl({showCompass:false}),"top-right");
var CSRC="https://welcometoyourgalaxy.github.io/culprits/data/boundaries.geojson";

function colorExpr(){
  var stops=["match",["get","iso3"]],any=false;
  Object.keys(IND).forEach(function(i){var sh=shadeOf(i);if(sh){stops.push(i,sh.c);any=true}});
  stops.push(P.nod);
  return any?stops:P.nod;
}
function paintCountries(){
  if(!map.getLayer("c-fill"))return;
  paintCulprits();
  computeBreaks();
  map.setPaintProperty("c-fill","fill-color",colorExpr());
  map.setPaintProperty("c-fill","fill-opacity",fillOp(FADEK));
  map.setPaintProperty("c-line","line-color",P.stroke);
  map.setPaintProperty("c-line","line-opacity",.3);
  map.setPaintProperty("c-sel","line-color",P.ring);
  map.setPaintProperty("c-sel","line-opacity",.95*FADEK);
}
var FADEK=1,FADEON=false,FADERAF=0;
function fillOp(k){return ["*",k,["case",["boolean",["feature-state","hover"],false],.82,["boolean",["feature-state","sel"],false],.9,.56]]}
function fadeCountries(on){
  if(FADEON===on)return;FADEON=on;
  if(!map||!map.getLayer("c-fill")){FADEK=on?0:1;return}
  cancelAnimationFrame(FADERAF);
  var from=FADEK,to=on?0:1,t0=performance.now(),dur=650;
  (function step(now){
    var u=Math.min(1,(now-t0)/dur),e=u<.5?2*u*u:1-Math.pow(-2*u+2,2)/2;
    FADEK=from+(to-from)*e;
    try{map.setPaintProperty("c-fill","fill-opacity",fillOp(FADEK));map.setPaintProperty("c-sel","line-opacity",.95*FADEK)}catch(err){}
    if(u<1)FADERAF=requestAnimationFrame(step);
  })(t0);
}
function tipAt(html,ev){var tt=document.getElementById("ttip");tt.innerHTML=html;tt.style.display="block";
  tt.style.left=Math.min(ev.originalEvent.clientX+13,innerWidth-262)+"px";tt.style.top=(ev.originalEvent.clientY+13)+"px"}

function init(){
  if(ready)return;
  map.addSource("countries",{type:"geojson",data:CSRC,promoteId:"iso3"});
  map.addLayer({id:"c-fill",type:"fill",source:"countries",paint:{"fill-color":P.nod,"fill-opacity":.56}});
  map.addLayer({id:"c-line",type:"line",source:"countries",paint:{"line-color":P.stroke,"line-width":.6,"line-opacity":.3}});
  map.addLayer({id:"c-sel",type:"line",source:"countries",filter:["==",["get","iso3"],"__none__"],
    paint:{"line-color":P.ring,"line-width":1.9,"line-opacity":.95}});

  map.addSource("rings",{type:"geojson",data:ringGeo()});
  map.addLayer({id:"ring-ln",type:"circle",source:"rings",
    paint:{"circle-radius":ringRadExpr(),"circle-color":"rgba(0,0,0,0)","circle-stroke-color":ringColorExpr(),"circle-stroke-width":1.4,"circle-stroke-opacity":.92}});
  map.on("mousemove",function(ev){
    if(map.queryRenderedFeatures(ev.point,{layers:["culp-pt"]}).length)return;
    var ids=ringAt(ev.point);if(!ids.length)return;
    var e=RG[ids[0]];
    map.getCanvas().style.cursor="pointer";
    tipAt(ids.length>1?"<b>"+esc(cname(e.iso))+"</b><span class='tm'>"+ids.map(function(id){return esc(RG[id].lab)}).join(" &middot; ")+" in 2025</span>":
      "<b>"+esc(cname(e.iso))+"</b><span class='tm'>"+esc(e.lab)+" in 2025</span>",ev);
  });
  map.on("click",function(ev){
    if(map.queryRenderedFeatures(ev.point,{layers:["culp-pt"]}).length)return;
    var ids=ringAt(ev.point);if(!ids.length)return;
    if(ev.originalEvent)ev.originalEvent.__ring=true;
    if(ids.length>1)showRingList(ids,ev.originalEvent);else showRing(ids[0],ev.originalEvent);
  });
  map.addSource("culp",{type:"geojson",data:culpGeo()});
  map.addLayer({id:"culp-halo",type:"circle",source:"culp",
    paint:{"circle-radius":["interpolate",["linear"],["zoom"],1,5,6,9],"circle-color":P.halo,"circle-opacity":.28,"circle-blur":.6}});
  map.addLayer({id:"culp-pt",type:"circle",source:"culp",
    paint:{"circle-radius":["interpolate",["linear"],["zoom"],1,2.9,6,5.6],"circle-color":culpColorExpr(),
      "circle-stroke-color":P.stroke,"circle-stroke-width":1,"circle-opacity":.96}});
  var NOSEL=["==",["get","id"],"__none__"];
  map.addLayer({id:"culp-sel-pulse",type:"circle",source:"culp",filter:NOSEL,
    paint:{"circle-radius":10,"circle-color":"rgba(0,0,0,0)","circle-stroke-color":P.ring,"circle-stroke-width":1.6,"circle-stroke-opacity":0}});
  map.addLayer({id:"culp-sel-ring",type:"circle",source:"culp",filter:NOSEL,
    paint:{"circle-radius":["interpolate",["linear"],["zoom"],1,9,6,12.5,12,14],"circle-color":"rgba(0,0,0,0)","circle-stroke-color":P.ring,"circle-stroke-width":2.2,"circle-stroke-opacity":.95}});
  map.addLayer({id:"culp-sel-pt",type:"circle",source:"culp",filter:NOSEL,
    paint:{"circle-radius":["interpolate",["linear"],["zoom"],1,5,6,7.6,12,8.4],"circle-color":culpColorExpr(),
      "circle-stroke-color":P.stroke,"circle-stroke-width":1.5,"circle-opacity":1}});
  if(SELC)selCulp(SELC,true);
  map.on("mousemove","culp-pt",function(ev){
    var ids=culpAt(ev.point);if(!ids.length)return;var c=CU[ids[0]];
    map.getCanvas().style.cursor="pointer";
    tipAt(ids.length>1?"<b>"+ids.length+" bodies at this spot</b><span class='tm'>Click to list them, or zoom in to separate them</span>":
      "<b>"+esc(c.n)+"</b><span class='tm'>"+esc(CKIND[c.k])+" &middot; "+esc(cname(c.iso))+"</span>",ev);
  });
  map.on("mouseleave","culp-pt",function(){map.getCanvas().style.cursor="";document.getElementById("ttip").style.display="none"});
  map.on("click","culp-pt",function(ev){
    if(ev.originalEvent)ev.originalEvent.__culp=true;
    var ids=culpAt(ev.point);
    if(ids.length>1)showCulpList(ids,ev.originalEvent);else if(ids.length)showCulprit(ids[0],ev.originalEvent);
  });

  var tt=document.getElementById("ttip");
  map.on("mousemove","c-fill",function(ev){
    var f=ev.features[0];if(!f)return;
    var iso=f.properties.iso3;
    if(hoverIso!==iso){
      if(hoverIso)map.setFeatureState({source:"countries",id:hoverIso},{hover:false});
      hoverIso=iso;map.setFeatureState({source:"countries",id:iso},{hover:true});
    }
    if(map.getLayer("culp-pt")&&map.queryRenderedFeatures(ev.point,{layers:["culp-pt"]}).length)return;
    if(ringAt(ev.point).length)return;
    map.getCanvas().style.cursor="pointer";
    var n=MCOUNT[iso]||0,sh=shadeOf(iso),s=SH[S.shade];
    var sub=WRITE[iso]?(n?n+" rule"+(n===1?"":"s")+" recorded":"figures only"):"nothing published";
    if(sh&&s.k!=="count")sub+=" &middot; "+esc(s.n)+": "+esc(shadeText(s,sh));
    tipAt("<b>"+esc(cname(iso))+"</b><span class='tm'>"+sub+"</span>",ev);
  });
  map.on("mouseleave","c-fill",function(){
    if(hoverIso)map.setFeatureState({source:"countries",id:hoverIso},{hover:false});
    hoverIso=null;map.getCanvas().style.cursor="";tt.style.display="none";
  });
  map.on("click","c-fill",function(ev){
    var f=ev.features[0];if(!f)return;
    if(ev.originalEvent&&(ev.originalEvent.__culp||ev.originalEvent.__ring))return;
    if(map.queryRenderedFeatures(ev.point,{layers:["culp-pt"]}).length)return;
    if(ringAt(ev.point).length)return;
    closeEcard();
    openCountry(f.properties.iso3);
  });

  ready=true;
  try{map.setMinZoom(0.25)}catch(e){}
  try{var _nv=document.querySelector(".maplibregl-ctrl-top-right .maplibregl-ctrl-group"),_br=document.querySelector("#rcol .btnrow");
    if(_nv&&_br)_br.insertBefore(_nv,_br.firstChild)}catch(e){}
  try{map.setRenderWorldCopies(false);
    map.setTransformConstrain(function(ll,z){return {center:new maplibregl.LngLat(
      Math.max(-180,Math.min(180,ll.lng)),Math.max(-85,Math.min(85,ll.lat))),zoom:z}})}catch(e){}
  paintCountries();drawKey();drawLeg();drawBase();sizeBoxes();
  document.getElementById("lede2").innerHTML=MECHS.length+" rules and practices in "+FAMS.length+" families &middot; "+
    Object.keys(WRITE).length+" countries and territories &middot; "+STATS.nhand+" researched entries &middot; "+STATS.ngen+" from data &middot; "+
    CULP.length+" mapped bodies &middot; <span class='cmpl' id='cmplBtn' role='button' tabindex='0' title='What this map covers, and what it leaves out'>how complete</span>";
}

/* ---------- country panel ---------- */
function fg(x,dp,unit){if(!x)return null;return (x.c?"about ":"")+nf(x.v,dp)+(unit||"")}
function indTable(iso){
  var d=IND[iso]||{},w=d.wpb||{},x=d.wjp,rows=[];
  function add(label,key,val,yr){
    rows.push("<tr><th>"+(key?glLabel(label,key):label)+"</th><td>"+(val==null?"<span class='nodata'>not published</span>":val)+(yr?" <span class='yr'>"+esc(yr)+"</span>":"")+"</td></tr>");
  }
  add("People in prison",null,fg(w.total,0),w.total&&w.total.y);
  add("Per 100,000 residents","prison population rate",fg(w.rate,0),w.rate&&w.rate.y);
  add("Not yet tried or sentenced","pre-trial detention",w.pre?fg(w.pre,1,"%")+" of prisoners":null,w.pre&&w.pre.y);
  add("How full the prisons are","occupancy level",w.occ?fg(w.occ,1,"%")+" of capacity":null,w.occ&&w.occ.y);
  if(w.cap)add("Places the prisons were built for","official capacity",fg(w.cap,0),w.cap.y);
  if(w.est)add("Prisons and jails",null,fg(w.est,0),w.est.y);
  if(w.fem)add("Women",null,fg(w.fem,1,"%")+" of prisoners",w.fem.y);
  if(w.juv)add("Children and young people",null,fg(w.juv,1,"%")+" of prisoners",w.juv.y);
  if(w["for"])add("Foreign nationals",null,fg(w["for"],1,"%")+" of prisoners",w["for"].y);
  if(d.dp)add("Death penalty",d.dp==="R"?"retentionist":(d.dp==="P"?"abolitionist in practice":null),DPLAB[d.dp],"end of 2025");
  if(d.ex)add("Executions recorded",null,d.ex.n==null?(d.ex.t?"thousands; the figure is a state secret":"some; no reliable figure"):(d.ex.p?"at least ":"")+nf(d.ex.n,0),"2025");
  if(d.ds)add("Death sentences recorded",null,d.ds.n==null?(d.ds.t?"thousands; the figure is a state secret":"some; no reliable figure"):(d.ds.p?"at least ":"")+nf(d.ds.n,0),"2025");
  if(x){
    function sc(k,rk){return x[k]==null?null:x[k].toFixed(2)+" out of 1"+(rk?", "+ord(x[rk])+" of "+STATS.NWJP:"")}
    add("Criminal justice score",null,sc("8","r8"),"2025");
    add("Free of corruption",null,sc("8.5","r85"),"2025");
    add("Free of government pressure",null,sc("8.6","r86"),"2025");
    add("Due process for the accused",null,sc("8.7","r87"),"2025");
  }
  var h="<table class='kv'>"+rows.join("")+"</table>";
  if(d.parts){
    h+="<p class='caveat'>The World Prison Brief lists these separately; the figures above add them together."+d.parts.map(function(p){
      return "<br><b>"+esc(p.name)+"</b>: "+(p.total?fg(p.total,0)+" people":"")+(p.rate?", "+fg(p.rate,0)+" per 100,000":"")+(p.pre?", "+fg(p.pre,1,"%")+" not yet tried":"")+(p.occ?", "+fg(p.occ,1,"%")+" of capacity":"")+
        " (<a href='"+esc(p.url)+"' target='_blank' rel='noopener' style='color:inherit'>Brief</a>)"}).join("")+"</p>";
  }
  h+="<p class='caveat'>Underlined terms have a plain-language definition: hover or tap. Prison figures: World Prison Brief"+(w.url?" (<a href='"+esc(w.url)+"' target='_blank' rel='noopener' style='color:inherit'>this country's page</a>)":"")+
    ", with the date it gives for each. Death penalty: Amnesty International, Death Sentences and Executions 2025. Scores: World Justice Project Rule of Law Index 2025, where 1 is best"+(x?"":"; it does not cover this country")+".</p>";
  return h;
}
function ord(n){var s=["th","st","nd","rd"],v=n%100;return n+(s[(v-20)%10]||s[v]||s[0])}

function culpGeo(){
  return {type:"FeatureCollection",features:CULP.filter(function(c){return S.ck[c.k]}).map(function(c){
    return {type:"Feature",properties:{id:c.id,k:c.k},geometry:{type:"Point",coordinates:[c.lon,c.lat]}}})};
}
function culpColorExpr(){var cc=P.cul||PAL.satellite.cul;return ["match",["get","k"],"gov",cc.gov,"corp",cc.corp,"#cccccc"]}
function paintCulprits(){
  if(!map.getLayer("culp-pt"))return;
  map.setPaintProperty("culp-pt","circle-color",culpColorExpr());
  map.setPaintProperty("culp-pt","circle-stroke-color",P.stroke);
  map.setPaintProperty("culp-halo","circle-color",P.halo);
  if(map.getLayer("culp-sel-ring")){map.setPaintProperty("culp-sel-ring","circle-stroke-color",P.ring);map.setPaintProperty("culp-sel-pulse","circle-stroke-color",P.ring);
    map.setPaintProperty("culp-sel-pt","circle-color",culpColorExpr());map.setPaintProperty("culp-sel-pt","circle-stroke-color",P.stroke)}
  if(map.getLayer("ring-ln"))map.setPaintProperty("ring-ln","circle-stroke-color",ringColorExpr());
}
function culpRad(){var z=Math.max(1,Math.min(6,map.getZoom()));return 2.9+(z-1)*0.54}
function culpAt(pt){
  var r=culpRad(),hit=map.queryRenderedFeatures([[pt.x-r-2,pt.y-r-2],[pt.x+r+2,pt.y+r+2]],{layers:["culp-pt"]});
  if(!hit.length)return [];
  var c0=CU[hit[0].properties.id],p0=map.project([c0.lon,c0.lat]),out=[];
  CULP.forEach(function(c){
    if(!S.ck[c.k])return;
    var p=map.project([c.lon,c.lat]);
    if(Math.abs(p.x-p0.x)<=2*r+1&&Math.abs(p.y-p0.y)<=2*r+1&&Math.hypot(p.x-p0.x,p.y-p0.y)<=2*r+1)out.push(c.id);
  });
  if(out.indexOf(c0.id)<0)out.unshift(c0.id);
  return out;
}
function showCulpList(ids,evt){
  var card=document.getElementById("ecard"),c0=CU[ids[0]];
  var h="<p class='ek'>"+ids.length+" bodies at this location</p><p class='er'>Their markers overlap at this zoom. Choose one, or zoom in to separate them.</p><div class='culist'>";
  CORDER.forEach(function(k){ids.forEach(function(id){var c=CU[id];if(c.k!==k)return;
    h+="<div class='cuitem' data-c='"+c.id+"'>"+culpDot(c)+"<span class='cun'>"+esc(c.n)+"</span><span class='cuk'>"+esc(CKIND[c.k])+" &middot; "+esc(c.pl)+"</span></div>"})});
  h+="</div><div class='ea'><span class='cfly' data-zoomin='"+c0.lon+","+c0.lat+"'>Zoom in here</span></div>";
  document.getElementById("ecardBody").innerHTML=h;
  card.classList.add("open");placeCard(card,evt);dim(true);
}
function refreshCulpSource(){var src=map.getSource("culp");if(src)src.setData(culpGeo())}
function culpByCountry(iso){return CULP.filter(function(c){return c.iso===iso})}
function culpDot(c){return "<span class='cdot' style='background:"+((P.cul||PAL.satellite.cul)[c.k])+"'></span>"}
function linkCulprits(html,list,used){
  list.forEach(function(c){
    if(used[c.id]||c.k==="gov")return;
    (c.m||[]).some(function(name){
      var pat=new RegExp("(^|[\\s(,;])("+name.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")+")(?=[\\s.,;:)'])");
      if(pat.test(html)){html=html.replace(pat,"$1<span class='ent' data-c='"+c.id+"'>$2</span>");used[c.id]=1;return true}
      return false;
    });
  });
  return html;
}
function writeupHTML(w,clist,opt){
  clist=clist||[];opt=opt||{};var used={};
  function P_(t){return gl(linkCulprits(esc(t),clist,used))}
  var h="<div class='ess wu'>";
  h+="<h2 class='wut'>"+esc(w.t)+"</h2>";
  h+="<div class='wulab'>"+(opt.ilab||"Overview")+"</div>";
  w.i.forEach(function(p,i){h+="<p class='"+(i===0?"essp esso0":"essp")+"'>"+P_(p)+"</p>"});
  if(w.s.length){
    h+="<div class='wulab wulab-m'>"+(opt.slab||"The rules and practices recorded here")+"<span class='wuhint'>open a section for the record"+(opt.nocul?"":", what it means for a person, and the sources")+"</span></div>";
    if(opt.note)h+="<p class='hint wumorenote'>"+opt.note+"</p>";
  }else if(opt.empty){h+="<div class='wulab wulab-m'>The rules and practices recorded here</div><p class='hint wumorenote'>"+opt.empty+"</p>"}
  w.s.forEach(function(sec,i){
    var n=(sec.cul||[]).filter(function(x){return CU[x[0]]}).length;
    var col=sec.f?fcol(sec.f):null;
    h+="<details class='wsec'><summary><span class='essn'"+(col?" style='border-color:"+col+";color:"+col+"'":"")+">"+(i+1)+"</span><span class='wst'>"+esc(sec.h)+
      (sec.g?" <span class='gen' title='Written from a published figure for this country rather than researched by hand'>from data</span>":"")+"</span>"+
      (n?"<span class='wsc'>"+n+" named</span>":"")+"</summary><div class='wsb'>";
    if(sec.f&&FAM[sec.f])h+="<p class='mdef'><span class='sw' style='background:"+col+";margin-right:6px;vertical-align:-1px'></span>"+esc(FAM[sec.f].n)+"</p>";
    if(sec.d)h+="<p class='mdef'>"+gl(esc(sec.d))+"</p>";
    sec.p.forEach(function(p){h+="<p class='essp'>"+P_(p)+"</p>"});
    if(sec.how)h+="<div class='essw'><span class='esswh'>What this means for a person</span><p>"+P_(sec.how)+"</p></div>";
    if(n){
      h+="<div class='secul'><span class='esswh'>Who is paid for it</span><div class='culist'>";
      sec.cul.forEach(function(x){var c=CU[x[0]];if(!c)return;var r=CROLE[c.role]||[""];
        h+="<div class='cuitem' data-c='"+c.id+"'>"+culpDot(c)+"<span class='cun'>"+esc(c.n)+"</span><span class='cuk'>"+esc(CKIND[c.k])+" &middot; "+esc(c.pl)+" &middot; <i>"+esc(r[0].toLowerCase())+"</i></span><span class='cur'>"+x[1].map(esc).join(" &middot; ")+"</span></div>"});
      h+="</div></div>";
    }
    if(sec.src&&sec.src.length)h+="<details class='wusrc'><summary>Sources ("+sec.src.length+")</summary><ol>"+sec.src.map(function(x){return "<li><a href='"+esc(x[1])+"' target='_blank' rel='noopener'>"+esc(x[0])+"</a></li>"}).join("")+"</ol></details>";
    h+="</div></details>";
  });
  if(w.c&&w.c.length){
    h+="<h4 class='essh essh-c'>"+(opt.clab||"How it fits together")+"</h4>";
    w.c.forEach(function(p){h+="<p class='essp'>"+P_(p)+"</p>"});
  }
  return h+"</div>";
}
function sourcesHTML(w){
  if(!w.src||!w.src.length)return "";
  return "<details class='wusrc'><summary>Sources for the figures ("+w.src.length+")</summary><ol>"+w.src.map(function(x){
    return "<li><a href='"+esc(x[1])+"' target='_blank' rel='noopener'>"+esc(x[0])+"</a></li>"}).join("")+"</ol></details>";
}
function culpListHTML(iso){
  var list=culpByCountry(iso);
  if(!list.length)return "";
  var h="<div class='hp-h'>Who runs it</div><p class='refnote'>The body that runs this country's prisons, with the head of administration and address the World Prison Brief lists, and any company named above. Each is pinned on the map; click a name for the record.</p><div class='culist'>";
  CORDER.forEach(function(k){
    list.filter(function(c){return c.k===k}).forEach(function(c){
      h+="<div class='cuitem' data-c='"+c.id+"'>"+culpDot(c)+"<span class='cun'>"+esc(c.n)+"</span><span class='cuk'>"+esc(CKIND[c.k])+" &middot; "+esc(c.pl)+"</span><span class='cur'>"+c.up.map(esc).join(" &middot; ")+"</span></div>";
    });
  });
  return h+"</div>";
}

/* ---------- rings: executions and death sentences recorded in 2025 ---------- */
function rCol(k){var f=P.fo||PAL.satellite.fo;return k==="X"?f.R:f.S}
function rRing(k){return "<span class='fring' style='border-color:"+rCol(k)+"'></span>"}
function rN(e){return e.n!=null?e.n:(e.t?1500:4)}
function ringGeo(){return {type:"FeatureCollection",features:RINGS.filter(function(e){return S.rk[e.k]}).map(function(e){
  return {type:"Feature",properties:{id:e.id,k:e.k,nw:rN(e)},geometry:{type:"Point",coordinates:[e.lon,e.lat]}}})}}
function ringColorExpr(){return ["match",["get","k"],"X",rCol("X"),rCol("S")]}
function ringRadExpr(){return ["interpolate",["linear"],["zoom"],1,["+",2.5,["*",0.42,["sqrt",["get","nw"]]]],6,["+",5,["*",0.8,["sqrt",["get","nw"]]]]]}
function ringRad(nw){var z=Math.max(1,Math.min(6,map.getZoom())),u=(z-1)/5;return (2.5+2.5*u)+(0.42+0.38*u)*Math.sqrt(nw||0)}
function refreshRingSource(){var src=map.getSource("rings");if(src)src.setData(ringGeo())}
function ringAt(pt){
  if(!map.getLayer("ring-ln"))return [];
  var out=[];
  RINGS.forEach(function(e){
    if(!S.rk[e.k])return;
    var p=map.project([e.lon,e.lat]),dx=p.x-pt.x,dy=p.y-pt.y;
    if(Math.abs(dx)>70||Math.abs(dy)>70)return;
    var d=Math.sqrt(dx*dx+dy*dy),r=ringRad(rN(e));
    if(Math.abs(d-r)<=3.5||d<=Math.min(4,r))out.push(e.id);
  });
  return out.sort(function(a,b){return rN(RG[b])-rN(RG[a])});
}
function ringItem(e){return "<div class='cuitem' data-rg='"+e.id+"'>"+rRing(e.k)+"<span class='cun'>"+esc(cname(e.iso))+"</span><span class='cuk'>"+esc(e.lab)+" &middot; <i>2025</i></span></div>"}
function showRingList(ids,evt){
  var card=document.getElementById("ecard");
  document.getElementById("ecardBody").innerHTML="<p class='ek'>"+ids.length+" rings at this location</p><p class='er'>They overlap at this zoom. Choose one.</p><div class='culist'>"+ids.map(function(id){return ringItem(RG[id])}).join("")+"</div>";
  card.classList.add("open");placeCard(card,evt);dim(true);
}
function showRing(id,evt){
  var e=RG[id];if(!e)return;
  var card=document.getElementById("ecard"),d=IND[e.iso]||{};
  document.getElementById("ecardBody").innerHTML=
    "<p class='ek'>"+rRing(e.k)+esc(RKIND[e.k][0])+"</p><p class='en'>"+esc(cname(e.iso))+"</p>"+
    "<p class='ewh'>Recorded by Amnesty International</p><p class='er'><b>"+esc(e.lab)+"</b></p>"+
    (e.p&&e.n!=null?"<p class='er'>Amnesty confirmed this number and believes the true figure is higher.</p>":"")+
    (e.n==null?"<p class='er'>"+(e.t?"The state classifies the number as a secret. Amnesty believes it runs into the thousands and publishes no figure; the ring is drawn at a nominal size.":"Amnesty confirmed that there were some but could not establish a minimum figure; the ring is drawn at a nominal size.")+"</p>":"")+
    (d.dp?"<p class='ewh'>Status of the death penalty</p><p class='er'>"+esc(DPLAB[d.dp])+"</p>":"")+
    "<p class='ewh'>Source</p><ul class='csrc'><li><a href='https://www.amnesty.org/en/wp-content/uploads/2026/05/ACT5007782026ENGLISH.pdf' target='_blank' rel='noopener'>Amnesty International, Death Sentences and Executions 2025, Annex I</a></li></ul>"+
    "<div class='ea'>The ring sits inside the country; it does not mark a place of execution.<br><span class='cfly' data-open='"+e.iso+"'>Open "+esc(cname(e.iso))+"</span></div>";
  card.classList.add("open");placeCard(card,evt);dim(true);
}

/* the body whose card is open: drawn on top, ringed, and pulsed once it is in view */
var SELC=null,PULSE=null;
function selCulp(id,quiet){
  SELC=id||null;
  if(!map.getLayer("culp-sel-ring"))return;
  var flt=["==",["get","id"],SELC||"__none__"];
  ["culp-sel-pulse","culp-sel-ring","culp-sel-pt"].forEach(function(l){map.setFilter(l,flt)});
  if(PULSE){cancelAnimationFrame(PULSE);PULSE=null}
  map.setPaintProperty("culp-sel-pulse","circle-stroke-opacity",0);
  if(!SELC||quiet)return;
  var t0=null,dur=1500,reps=3;
  function step(t){
    if(t0===null)t0=t;
    var e=(t-t0)/dur;
    if(e>=reps||SELC!==id){map.setPaintProperty("culp-sel-pulse","circle-stroke-opacity",0);PULSE=null;return}
    var k=e%1;
    map.setPaintProperty("culp-sel-pulse","circle-radius",11+k*22);
    map.setPaintProperty("culp-sel-pulse","circle-stroke-opacity",.85*(1-k));
    PULSE=requestAnimationFrame(step);
  }
  PULSE=requestAnimationFrame(step);
}
function showCulprit(id,evt,fly){
  var c=CU[id];if(!c)return;
  var card=document.getElementById("ecard"),r=CROLE[c.role]||["",""],city=/^city-level/.test(c.ad);
  document.getElementById("ecardBody").innerHTML=
    "<p class='ek'>"+culpDot(c)+esc(CKIND[c.k])+" &middot; "+esc(cname(c.iso))+"</p><p class='en'>"+esc(c.n)+"</p>"+
    "<p class='ewh'>What it does</p><div class='refrow'>"+c.up.map(function(x){return "<span class='refchip'>"+esc(x)+"</span>"}).join("")+"</div>"+
    "<p class='ewh'>Role</p><p class='er'><b class='crole'>"+esc(r[0])+".</b> "+esc(r[1])+"</p>"+
    "<p class='ewh'>Record</p><p class='er'>"+gl(esc(c.txt)).replace(/(https?:\/\/[^\s<]+)/g,"<a href='$1' target='_blank' rel='noopener' style='color:inherit'>$1</a>")+"</p>"+
    "<p class='ewh'>Sources</p><ul class='csrc'>"+c.src.map(function(x){return "<li><a href='"+esc(x[1])+"' target='_blank' rel='noopener'>"+esc(x[0])+"</a></li>"}).join("")+"</ul>"+
    "<div class='ea'>"+(city?esc(c.ad.replace(/^city-level:\s*/,"").replace(/^./,function(m){return m.toUpperCase()}))+"<br>The marker is placed in the city, not at a street address.":esc(c.ad))+"<br>"+esc(c.pl)+"<br><span class='cfly' data-fly='"+c.id+"'>Show on map</span></div>";
  card.classList.add("open");placeCard(card,evt);dim(true);
  if(fly){if(!CPREV)CPREV={center:map.getCenter(),zoom:map.getZoom()};
    document.getElementById("det").classList.add("peek");flyCulprit(id)}
  else selCulp(id);
}
function flyCulprit(id){
  var c=CU[id];if(!c)return;
  fadeCountries(true);
  if(!S.ck[c.k]){S.ck[c.k]=true;refreshCulpSource();drawKey()}
  selCulp(id,true);
  try{map.flyTo({center:[c.lon,c.lat],zoom:Math.max(map.getZoom(),/city-level/.test(c.ad)?11:15),speed:1.4});
    map.once("moveend",function(){if(SELC===id)selCulp(id)})}catch(e){selCulp(id)}
}
function openWorld(key){
  var w=GWRITE[key];if(!w)return;
  fadeCountries(false);
  var det=document.getElementById("det"),body=document.getElementById("detBody");
  var h="<div class='hp-k'>"+(key==="world"?"The whole world, in summary":"The international level")+"</div>";
  h+="<p class='refnote wunote'>"+(key==="world"
    ?"The patterns that recur across most countries, written for readers new to the subject. Each country's own panel gives its figures and the specific rules recorded there."
    :"What moves between countries: a way of getting convictions without trials, companies that run prisons under contract, and the death penalty for drugs.")+"</p>";
  h+=writeupHTML(w,key==="intl"?CULP.filter(function(c){return c.k==="corp"}):[],key==="world"?{slab:"The patterns",nocul:true}:{slab:"What crosses borders"})+sourcesHTML(w);
  body.innerHTML=h;
  det.classList.add("open");
  if(S.sel){map.setFeatureState({source:"countries",id:S.sel},{sel:false});map.setFilter("c-sel",["==",["get","iso3"],"__none__"]);S.sel=null;drawKey()}
  det.scrollTop=0;
}
/* then and now: the same measures in 2000, 2010 and the latest year */
function trendHTML(iso){
  var t=TREND[iso];if(!t)return "";
  function row(lab,key,dp,pct){var e=t[key];if(!e)return "";
    function f(v){return v==null?"<span class='nodata'>&ndash;</span>":nf(v,dp)}
    var a=e.y00,c=e.now,d=(a!=null&&c!=null&&a!==0)?(pct?100*(c-a)/a:(c-a)):null;
    var ds=d==null?"":"<span class='tch "+(d>0.05?"up":d<-0.05?"dn":"")+"'>"+(d>0?"+":"")+nf(d,pct?0:1)+(pct?"%":" pts")+"</span>";
    return "<tr><th>"+lab+"</th><td>"+f(e.y00)+"</td><td>"+f(e.y10)+"</td><td>"+f(c)+" <span class='yr'>"+esc(e.ny||"")+"</span></td><td>"+ds+"</td></tr>"}
  var body=row("People in prison","tot",0,true)+row("Per 100,000 residents","rate",0,true)+row("Not yet tried or sentenced (%)","pre",1,false);
  if(!body)return "";
  return "<div class='hp-h'>Then and now</div><table class='kv tr'><tr><th></th><td>2000</td><td>2010</td><td>Latest</td><td>Change</td></tr>"+body+"</table>"+
    "<p class='caveat'>World Prison Brief trend tables. Change is the latest figure against 2000: in per cent for the numbers, in percentage points for the share not yet tried.</p>";
}
function openCountry(iso,keep){
  fadeCountries(false);
  var det=document.getElementById("det"),body=document.getElementById("detBody");
  var h="<div class='hp-k'>Country</div><h3>"+esc(cname(iso))+"</h3>";
  if(WRITE[iso]){
    h+="<div class='hp-h'>Measured outcomes</div>"+indTable(iso)+trendHTML(iso)+
      writeupHTML(WRITE[iso],culpByCountry(iso),{empty:"Nothing has been written up for this country yet beyond the figures. That means the research has not been done, not that nothing operates here."})+
      culpListHTML(iso)+sourcesHTML(WRITE[iso]);
  }else{
    h+="<p class='mctry'>The World Prison Brief, Amnesty International and the World Justice Project publish nothing for this territory, and nothing has been written up for it yet.</p>";
  }
  body.innerHTML=h;det.classList.add("open");
  if(S.sel&&S.sel!==iso)map.setFeatureState({source:"countries",id:S.sel},{sel:false});
  S.sel=iso;map.setFeatureState({source:"countries",id:iso},{sel:true});
  map.setFilter("c-sel",["==",["get","iso3"],iso]);drawKey();
  if(!keep)det.scrollTop=0;
}

/* ---------- left panel ---------- */
function drawKey(){
  var k=document.getElementById("keyBody"),h="";
  h+="<div class='psec'>Who runs it</div>";
  CORDER.forEach(function(kk){
    var n=CULP.filter(function(c){return c.k===kk}).length;if(!n)return;
    h+="<div class='row"+(S.ck[kk]?"":" off")+"' data-ck='"+kk+"'><span class='cdot' style='background:"+((P.cul||PAL.satellite.cul)[kk])+"'></span>"+esc(CKIND[kk])+"<span class='n'>"+n+"</span></div>";
  });
  h+="<p class='cunote'>Points: the body that runs each country's prisons, at the address the World Prison Brief publishes for it, and the companies paid to run prisons that the write-ups name. Click one for its record.</p>";
  h+="<div class='psec'>Killed by court order</div>";
  RORDER.forEach(function(kk){
    var n=RINGS.filter(function(e){return e.k===kk}).length;if(!n)return;
    h+="<div class='row"+(S.rk[kk]?"":" off")+"' data-rk='"+kk+"' title='"+esc(RKIND[kk][1])+"'>"+rRing(kk)+esc(RKIND[kk][0])+"<span class='n'>"+n+"</span></div>";
  });
  h+="<p class='cunote'>Rings, sized by the number: every country where Amnesty International recorded an execution or a death sentence in 2025.</p>";
  h+="<div class='psec'>Shading</div><select id='shadeSel' class='inp'>"+
     SHADE.map(function(s){return "<option value='"+s.k+"'"+(s.k===S.shade?" selected":"")+">"+esc(s.n)+"</option>"}).join("")+"</select>";
  var sy=SH[S.shade];
  h+="<div class='yrrow"+(sy&&sy.yrs?"":" off")+"' title='"+(sy&&sy.yrs?"Show this measure as it was in 2000, 2010 or the latest year":"This measure has no 2000 and 2010 values")+"'>"+[["y00","2000"],["y10","2010"],["now","Latest"]].map(function(y){return "<button type='button' data-yr='"+y[0]+"'"+(S.yr===y[0]?" class='on'":"")+">"+y[1]+"</button>"}).join("")+"</div>";
  h+="<div class='psec'>Find a country</div><input id='q' class='inp' placeholder='Type a country name' value='"+esc(S.q)+"'>";
  h+="<div id='flist'></div>";
  k.innerHTML=h;
  document.getElementById("shadeSel").onchange=function(){S.shade=this.value;if(!SH[S.shade].yrs)S.yr="now";paintCountries();drawLeg();drawKey()};
  Array.prototype.forEach.call(k.querySelectorAll(".yrrow button"),function(b){b.onclick=function(){if(!SH[S.shade].yrs)return;S.yr=b.getAttribute("data-yr");paintCountries();drawLeg();drawKey()}});
  var q=document.getElementById("q");
  q.oninput=function(){S.q=q.value;drawList()};
  drawList();
}
function drawList(){
  var el=document.getElementById("flist");if(!el)return;
  var ql=S.q.trim().toLowerCase();
  var list=Object.keys(WRITE).filter(function(i){return !ql||cname(i).toLowerCase().indexOf(ql)>=0})
    .sort(function(a,b){var d=(MCOUNT[b]||0)-(MCOUNT[a]||0);return d||cname(a).localeCompare(cname(b))});
  el.innerHTML=list.slice(0,260).map(function(i){
    var n=MCOUNT[i]||0;
    return "<div class='fi' data-i='"+i+"'><span class='sw' style='background:"+((shadeOf(i)||{}).c||P.nod)+"'></span><span>"+
      esc(cname(i))+"<span class='fm'>"+(n?n+" rule"+(n===1?"":"s")+" recorded":"figures only")+"</span></span></div>";
  }).join("")||"<p class='hint'>No country of that name.</p>";
  Array.prototype.forEach.call(el.querySelectorAll(".fi"),function(r){
    r.onclick=function(){var i=r.getAttribute("data-i");openCountry(i);zoomTo(i)};
  });
}
function zoomTo(iso){
  var f=(window.__CB||[]).filter(function(x){return x.properties.iso3===iso})[0];
  if(!f){var c=culpByCountry(iso)[0];if(c)try{map.flyTo({center:[c.lon,c.lat],zoom:5,duration:1200})}catch(e){}return}
  var b=[180,90,-180,-90];
  (function walk(c){if(typeof c[0]==="number"){b[0]=Math.min(b[0],c[0]);b[1]=Math.min(b[1],c[1]);b[2]=Math.max(b[2],c[0]);b[3]=Math.max(b[3],c[1])}else c.forEach(walk)})(f.geometry.coordinates);
  if(b[0]<b[2])map.fitBounds([[b[0],b[1]],[b[2],b[3]]],{padding:90,duration:1200,maxZoom:5});
}
fetch(CSRC).then(function(r){return r.json()}).then(function(j){window.__CB=j.features}).catch(function(){});

/* ---------- legend ---------- */
function drawLeg(){
  var el=document.getElementById("legBody");if(!el)return;
  var s=SH[S.shade];
  if(!s||s.k==="none"){el.innerHTML="<p class='shdef'>"+esc(s.def)+"</p>";sizeBoxes();return}
  var h="<div style='font-size:12px;color:var(--head);margin:0 0 4px'>"+esc(s.n)+(s.yrs?" &middot; "+({y00:"2000",y10:"2010",now:"latest year"})[S.yr]:"")+"</div>";
  if(s.def)h+="<p class='shdef'>"+gl(esc(s.def))+"</p>";
  if(s.cat){
    ["A","O","P","R"].forEach(function(c){h+="<div class='lgrow'><span class='lgsw' style='background:"+P.ramp[s.cat[c]]+"'></span><span class='lgv'>"+esc(DPLAB[c])+"</span></div>"});
    h+="<div class='lgrow'><span class='lgsw' style='background:"+P.nod+"'></span><span class='lgv'>not classified</span></div>";
    h+="<p class='hint'>"+esc(s.note||"")+"</p>";el.innerHTML=h;sizeBoxes();return;
  }
  computeBreaks();
  if(!BREAKS){el.innerHTML="<p class='hint'>No data for this measure.</p>";sizeBoxes();return}
  var labs=[],b=BREAKS.map(function(v){return nf(v,s.dp)});
  labs.push("under "+b[0]);
  for(var i=0;i<3;i++)labs.push(b[i]+" to "+b[i+1]);
  labs.push("over "+b[3]);
  var order=s.rev?[4,3,2,1,0]:[0,1,2,3,4];
  order.forEach(function(idx){
    var lab=s.rev?labs[4-idx]:labs[idx];
    h+="<div class='lgrow'><span class='lgsw' style='background:"+P.ramp[idx]+"'></span><span class='lgv'>"+lab+(s.unit||"")+"</span></div>";
  });
  h+="<div class='lgrow'><span class='lgsw' style='background:"+P.nod+"'></span><span class='lgv'>not published</span></div>";
  h+="<p class='hint'>"+esc(s.note||"")+(s.yrs?" Breaks are the same for 2000, 2010 and the latest year, so colours can be compared across years.":" Breaks are fifths of the countries with data.")+"</p>";
  el.innerHTML=h;sizeBoxes();
}
function sizeBoxes(){
  var lb=document.getElementById("legBox");if(!lb)return;
  document.documentElement.style.setProperty("--legH",Math.round(Math.min(innerHeight*0.42,290))+"px");
}
function drawBase(){
  var el=document.getElementById("baseList");if(!el)return;
  el.innerHTML=CulpritsBasemaps.list.map(function(b){
    return "<label><input type='radio' name='bm' value='"+b[0]+"'"+(BM.current()===b[0]?" checked":"")+"> "+esc(b[1])+"</label>";
  }).join("");
  Array.prototype.forEach.call(el.querySelectorAll("input"),function(r){r.onchange=function(){BM.set(r.value)}});
}

/* ---------- panels, toggles, events ---------- */
document.addEventListener("click",function(ev){
  var t=ev.target;
  var g=t.closest&&t.closest(".gt");
  if(g){glPinned=true;showGloss(g,ev);return}
  var zi=t.closest&&t.closest("[data-zoomin]");
  if(zi){var ll=zi.getAttribute("data-zoomin").split(",").map(Number);CPREV=null;closeEcard();document.getElementById("det").classList.remove("open");
    try{map.flyTo({center:ll,zoom:Math.min(Math.max(map.getZoom()+4,11.5),13),speed:1.4})}catch(e){}return}
  if(t.closest&&t.closest("#cmplBtn")){openInfo(COMPLETE.h);return}
  var op=t.closest&&t.closest("[data-open]");
  if(op){var oi=op.getAttribute("data-open");closeEcard();openCountry(oi);zoomTo(oi);return}
  var rg=t.closest&&t.closest("[data-rg]");
  if(rg){showRing(rg.getAttribute("data-rg"),ev);return}
  var rkr=t.closest&&t.closest("[data-rk]");
  if(rkr){var rk=rkr.getAttribute("data-rk");S.rk[rk]=!S.rk[rk];refreshRingSource();drawKey();return}
  var fl=t.closest&&t.closest("[data-fly]");
  if(fl){var fid=fl.getAttribute("data-fly");CPREV=null;closeEcard();document.getElementById("det").classList.remove("open");flyCulprit(fid);return}
  var cu=t.closest&&t.closest("[data-c]");
  if(cu){var inW=!!(cu.closest&&cu.closest("#det"));showCulprit(cu.getAttribute("data-c"),ev,inW);return}
  var wb=t.closest&&t.closest("[data-w]");
  if(wb){openWorld(wb.getAttribute("data-w"));return}
  var ckr=t.closest&&t.closest("[data-ck]");
  if(ckr){var kk=ckr.getAttribute("data-ck");S.ck[kk]=!S.ck[kk];refreshCulpSource();drawKey();return}
});
/* glossary tooltip */
var gtip=null;
function showGloss(el,ev){
  if(!gtip){gtip=document.createElement("div");gtip.id="gtip";gtip.className="card";document.body.appendChild(gtip)}
  var k=el.getAttribute("data-g");
  gtip.innerHTML="<button id='gtipX' type='button' title='Close'>&times;</button><b>"+esc(el.textContent)+"</b><span>"+esc(GLKEY[k]||"")+"</span>";
  gtip.querySelector("#gtipX").onclick=function(e){e.stopPropagation();hideGloss()};
  gtip.style.display="block";
  var r=el.getBoundingClientRect(),w=320;
  gtip.style.left=Math.max(8,Math.min(r.left,innerWidth-w-8))+"px";
  var top=r.bottom+7;
  if(top+gtip.offsetHeight>innerHeight-8)top=Math.max(8,r.top-gtip.offsetHeight-7);
  gtip.style.top=top+"px";
}
function hideGloss(){glPinned=false;if(gtip)gtip.style.display="none"}
var glPinned=false;
document.addEventListener("mouseover",function(ev){if(glPinned)return;var g=ev.target.closest&&ev.target.closest(".gt");if(g)showGloss(g,ev)});
document.addEventListener("mouseout",function(ev){if(glPinned)return;var g=ev.target.closest&&ev.target.closest(".gt");
  if(g&&!(ev.relatedTarget&&gtip&&gtip.contains(ev.relatedTarget)))hideGloss()});
document.addEventListener("scroll",function(){if(!glPinned)hideGloss()},true);
document.addEventListener("pointerdown",function(ev){
  if(!gtip||gtip.style.display!=="block")return;
  if(gtip.contains(ev.target))return;
  if(ev.target.closest&&ev.target.closest(".gt"))return;
  hideGloss();
},true);
document.getElementById("detX").onclick=function(){
  fadeCountries(false);
  document.getElementById("det").classList.remove("open");
  if(S.sel)map.setFeatureState({source:"countries",id:S.sel},{sel:false});
  map.setFilter("c-sel",["==",["get","iso3"],"__none__"]);S.sel=null;
};
var CPREV=null;
function closeEcard(){document.getElementById("ecard").classList.remove("open");dim(false);selCulp(null);
  if(CPREV)fadeCountries(false);
  document.getElementById("det").classList.remove("peek");
  if(CPREV){var v=CPREV;CPREV=null;try{map.flyTo({center:v.center,zoom:v.zoom,speed:1.4,essential:true})}catch(e){}}}
document.getElementById("ecardX").onclick=closeEcard;
document.getElementById("toggleKey").onclick=function(){var k=document.getElementById("key");k.classList.toggle("min");this.innerHTML=k.classList.contains("min")?"+":"&minus;"};
document.getElementById("toggleTr").onclick=function(){var t=document.getElementById("tr");t.classList.toggle("min");this.innerHTML=t.classList.contains("min")?"+":"&minus;"};
document.getElementById("toggleLeg").onclick=function(){var l=document.getElementById("legBox");l.classList.toggle("min");this.innerHTML=l.classList.contains("min")?"+":"&minus;"};
function openInfo(html){
  var i=document.getElementById("info"),c=document.getElementById("infoClose");
  i.innerHTML=html;i.classList.add("open");c.classList.add("open");
  var r=i.getBoundingClientRect();
  c.style.left=(r.right-74)+"px";c.style.top=(r.top-32)+"px";
}
function closeInfo(){document.getElementById("info").classList.remove("open");document.getElementById("infoClose").classList.remove("open")}
document.getElementById("infoClose").onclick=closeInfo;
document.getElementById("infoBtn").onclick=function(){openInfo(METHOD)};
document.getElementById("aboutBtn").onclick=function(){openInfo(ABOUT)};
document.addEventListener("keydown",function(e){
  if(e.key!=="Escape")return;
  if(document.getElementById("ecard").classList.contains("open")){closeEcard();hideGloss();return}
  document.getElementById("det").classList.remove("open");
  hideGloss();closeInfo();
});
addEventListener("resize",sizeBoxes);

/* whole world + flat map */
map.on("zoomend",function(){if(FADEON&&!CPREV&&map.getZoom()<4.5)fadeCountries(false)});
document.getElementById("worldBtn").onclick=function(){fadeCountries(false);map.flyTo({center:[8,22],zoom:proj==="globe"?1.7:1.2,duration:1200,essential:true})};
var proj="globe";
function setProj(p){
  proj=p;
  try{map.setProjection({type:p})}catch(e){}
  try{map.setRenderWorldCopies(false);map.setMaxBounds(null);map.setMinZoom(p==="globe"?0.25:0)}catch(e){}
  var b=document.getElementById("flatBtn");
  b.textContent=(p==="globe")?"Flat map":"Globe";
  b.title=(p==="globe")?"Switch to a flat map":"Switch back to the globe";
  map.flyTo({center:map.getCenter(),zoom:p==="globe"?Math.max(map.getZoom(),1.4):Math.max(map.getZoom(),1.1),duration:700});
}
document.getElementById("flatBtn").onclick=function(){setProj(proj==="globe"?"mercator":"globe")};

/* drag the detail panel by its grip */
(function(){
  var d=document.getElementById("det"),g=document.getElementById("detGrip"),dr=false,ox=0,oy=0,sx=0,sy=0;
  function xy(e){return e.touches?e.touches[0]:e}
  g.addEventListener("mousedown",start);g.addEventListener("touchstart",start,{passive:false});
  function start(e){var p=xy(e),r=d.getBoundingClientRect();dr=true;sx=p.clientX;sy=p.clientY;ox=r.left;oy=r.top;
    d.style.transform="none";d.style.left=ox+"px";d.style.top=oy+"px";d.classList.add("dragging");e.preventDefault()}
  addEventListener("mousemove",move);addEventListener("touchmove",move,{passive:false});
  function move(e){if(!dr)return;var p=xy(e);
    d.style.left=Math.max(4,Math.min(innerWidth-80,ox+p.clientX-sx))+"px";
    d.style.top=Math.max(4,Math.min(innerHeight-60,oy+p.clientY-sy))+"px";e.preventDefault()}
  addEventListener("mouseup",end);addEventListener("touchend",end);
  function end(){dr=false;d.classList.remove("dragging")}
})();
