// Round one hundred and nine: checks the Progressions and discoveries. Run from who-invaded-whom-src: node mvaudit/check_pg.js .
// Every entry has its fields, a unique id, a place, a year, links that point to an account or another entry with a direction of
// "in" or "out", and no alias already used by another entry. Prints the text lengths of the newest file.
const fs=require('fs'),vm=require('vm');const src=process.argv[2]||'.';
const ctx={WI:{P:{},events:[],ents:[]},window:{}};ctx.window.WI=ctx.WI;vm.createContext(ctx);
const ev=fs.readdirSync(src+'/data').filter(f=>/^events\d+\.js$/.test(f)).sort((a,b)=>parseInt(a.slice(6))-parseInt(b.slice(6)));
const pg=fs.readdirSync(src+'/data').filter(f=>/^progress\d*\.js$/.test(f)).sort((a,b)=>(parseInt(a.slice(8))||1)-(parseInt(b.slice(8))||1));
for(const f of [...ev,'entities.js','people.js','extra_ents.js',...pg,'now4.js'])vm.runInContext(fs.readFileSync(src+'/data/'+f,'utf8'),ctx);
const W=ctx.WI;const ids={};let bad=0;const say=(...a)=>{bad++;console.log('PROBLEM',...a);};
for(const e of W.events)ids[e.id]='account';
for(const e of W.ents){if(ids[e.id])say('id used twice',e.id);ids[e.id]=e.k;}
const P=W.ents.filter(e=>e.k=='progress'||e.k=='science');const al={};
for(const p of P){const now=p.now||(W.now4&&W.now4[p.id]);
 for(const k of ['n','at','y','w','al','s','ln'])if(p[k]==null)say(p.id,'missing',k);
 if(!now)say(p.id,'no Around You Today');
 if(p.k=='progress'&&p.y2==null)say(p.id,'progress without y2');
 if(Array.isArray(p.at)&&(Math.abs(p.at[0])>180||Math.abs(p.at[1])>90))say(p.id,'place');
 for(const l of p.ln||[]){if(!ids[l[0]])say(p.id,'link to',l[0]);if(l[2]!='in'&&l[2]!='out')say(p.id,'direction',l[2]);if(l[0]==p.id)say(p.id,'links to itself');}
 for(const a of p.al||[]){const k=a.toLowerCase();if(al[k]&&al[k]!=p.id)say('alias',a,'in',al[k],'and',p.id);al[k]=p.id;}}
console.log(P.length+' entries');
const last=W['progress'+(pg.length>1?pg.length:'')]||[];
console.log(last.map(p=>p.id+' '+p.s.length+'/'+p.now.length+' links '+p.ln.length).join('\n'));
console.log(bad?bad+' problems':'all clear');
