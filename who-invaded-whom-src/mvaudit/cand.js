// Round ninety-nine: candidate border changes for a new account. Run from who-invaded-whom-src:
//   node mvaudit/cand.js . "gainer regex" y0 y1 [lon0 lat0 lon1 lat1] [g|l|b]   (g gainer, l loser, b either; default g)
// Prints key | year played | area | point | hand mark | accounts already holding it | first sentence of the note.
const fs=require('fs'),vm=require('vm');const [src,rx,y0,y1,...rest]=process.argv.slice(2);
const ctx={WI:{},window:{}};ctx.window.WI=ctx.WI;vm.createContext(ctx);
for(const f of fs.readdirSync(src+'/data').filter(f=>/^(moves\d+|mvkind|evmv)\.js$/.test(f)))vm.runInContext(fs.readFileSync(src+'/data/'+f,'utf8'),ctx);
const W=ctx.WI;const B=JSON.parse(fs.readFileSync(src+'/borders.json'));const R=new RegExp(rx,'i');
const box=rest.length>=4?rest.slice(0,4).map(Number):null;const side=rest[4]||(rest.length==1?rest[0]:'g');
const held={};for(const [id,ks] of Object.entries(W.evmv||{}))for(const k of ks)(held[k]=held[k]||[]).push(id);
const kind=W.mvkind||{};
for(const m of B.moves){const y=m[0];if(y<+y0||y>+y1)continue;const g=B.names[m[1]],l=B.names[m[2]];
 const hit=side=='g'?R.test(g):side=='l'?R.test(l):(R.test(g)||R.test(l));if(!hit)continue;
 if(box&&(m[3]<box[0]||m[3]>box[2]||m[4]<box[1]||m[4]>box[3]))continue;
 const ky=m.length>8&&m[8]!=null?m[8]:y;const k=ky+'|'+g+'|'+l;const note=(W.mvwhy||{})[k]||'';
 console.log([k,'play'+y,'km2='+m[5],m[3]+','+m[4],'kind='+(kind[k]||m[7]||'-'),'held='+(held[k]||[]).join(','),note.split(/(?<=\.) /)[0].slice(0,200)].join(' | '));}
