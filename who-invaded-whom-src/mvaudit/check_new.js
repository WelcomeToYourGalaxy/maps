// Round one hundred and eight: checks the ties of new accounts. Run from who-invaded-whom-src:
//   node mvaudit/check_new.js . id1 id2 ...
// For each id: every place exists, track years do not run backwards, every link points to an account, exactly one kind, an EFIG figure
// that exists, every scene mark sits on a stop that has a note, every evmv key is a change in borders.json (key year from index 8 where
// present), every fall names a state of the border data with a record within five years. Also reports place keys defined twice.
const fs=require('fs'),vm=require('vm');const [src,...ids]=process.argv.slice(2);
const ctx={WI:{P:{},events:[]},window:{}};ctx.window.WI=ctx.WI;vm.createContext(ctx);
const dup=[];const seen={};
const evf=fs.readdirSync(src+'/data').filter(f=>/^events\d+\.js$/.test(f)).sort((a,b)=>parseInt(a.slice(6))-parseInt(b.slice(6)));
for(const f of evf){const t=fs.readFileSync(src+'/data/'+f,'utf8');const m=t.match(/Object\.assign\(WI\.P, \{([\s\S]*?)\n\}\);/);
 if(m)for(const k of m[1].matchAll(/(?:^|[\s,])([a-z0-9_]+): \[/g)){if(seen[k[1]])dup.push(k[1]+' ('+seen[k[1]]+', '+f+')');seen[k[1]]=f;}
 vm.runInContext(t,ctx);}
for(const f of ['kinds','scenes','evmv','evfall','figures'])vm.runInContext(fs.readFileSync(src+'/data/'+f+'.js','utf8'),ctx);
const W=ctx.WI;const B=JSON.parse(fs.readFileSync(src+'/borders.json'));
const keys=new Set(B.moves.map(m=>(m.length>8&&m[8]!=null?m[8]:m[0])+'|'+B.names[m[1]]+'|'+B.names[m[2]]));
const app=fs.readFileSync(src+'/app.js','utf8');const efig={};app.match(/const EFIG = \{([^}]*)\}/)[1].replace(/([a-z0-9_]+): "([^"]+)"/g,(x,a,b)=>{efig[a]=b;});
const FIG=W.FIG||{};const N={};for(const e of W.events)N[e.id]=e;let bad=0;const say=(...a)=>{bad++;console.log('  PROBLEM',...a);};
if(dup.filter(d=>!/^peshawar /.test(d)).length)say('place keys defined twice:',dup.join('; '));
for(const id of ids){const e=N[id];console.log(id);if(!e){say('no such account');continue;}
 const tr=['r','r2','r3','r4','r5','r6'].filter(k=>e[k]);
 tr.forEach(k=>e[k].forEach((s,i)=>{if(!W.P[s[0]])say('place',s[0]);if(i&&s[1]<e[k][i-1][1])say('year runs back',k,i);if(!s[2])say('no note',k,i);}));
 for(const k of ['from','to'])for(const l of e[k]||[])if(!N[l[0]])say(k,l[0]);
 for(const k of ['t','a','d','why','b','x','n','now','w'])if(!e[k])say('missing',k);
 const kinds=Object.keys(W.kindOf).filter(k=>W.kindOf[k].split(' ').includes(id));if(kinds.length!=1)say('kinds',kinds.join(','));
 if(!efig[id])say('no EFIG');else if(!FIG[efig[id]]&&!app.includes('FIG.'+efig[id]+' = '))say('EFIG figure missing',efig[id]);
 const sc=W.sc[id];if(!sc)say('no scenes line');else for(const m of sc[0].split(' ')){const q=m.match(/^(\d+)\.(\d+):([a-z])!?$/);if(!q){say('mark',m);continue;}const t=e[tr[+q[1]]];if(!t||!t[+q[2]])say('mark on no stop',m);}
 if(!(id in W.evmv))say('no evmv entry');else for(const k of W.evmv[id])if(!keys.has(k))say('evmv key',k);
 for(const f of ((W.evfall[id]||{}).falls||[])){const i=B.names.indexOf(f.s);if(i<0){say('fall name',f.s);continue;}if(!B.recs.some(r=>r[0]==i&&f.y>=r[1]-5&&f.y<=r[2]+5))say('fall year',f.s,f.y);}
 console.log('  tracks '+tr.length+', stops '+tr.reduce((a,k)=>a+e[k].length,0)+', ties '+(W.evmv[id]||[]).length+', falls '+(((W.evfall[id]||{}).falls||[]).length)+', kind '+kinds.join(',')+', figure '+efig[id]+', chars '+['why','b','x','n','now'].map(k=>(e[k]||'').length).join('/'));}
console.log(bad?bad+' problems':'all clear');
