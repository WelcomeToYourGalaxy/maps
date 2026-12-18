import json,glob,os,sys,subprocess
L='/home/user/maps/why-search-src/library/'
ST={"court","regulator","government","study","investigative report","news report","company filing","law firm summary","fact check"}
PREC={"address","city","region","country"}
meta=json.load(open(L+'_meta.json'))
files={d['letter']:d['file'] for d in meta['domains']}
done=[]
for p in sorted(glob.glob('/tmp/work/r3/*.json')):
    d=json.load(open(p)); sid=d['id']
    f=json.load(open(L+files[sid[0]]))
    for i,s in enumerate(f['situations']):
        if s['id']!=sid: continue
        unv=d.pop('_unverified',[])
        meta['unverified']=[u for u in meta['unverified'] if u.get('situation')!=sid]+[{'situation':sid,'round':3,**u} for u in unv]
        for n,r in enumerate(d['reasons'],1):
            r['id']=f'{sid}-r{n}'; r.setdefault('legality_by_country',[])
            for c in r['cases']:
                if c.get('source_type') not in ST: c['source_type']='investigative report' if 'report' in str(c.get('source_type')) else 'news report'
                if c.get('place_precision') not in PREC: c['place_precision']='region'
                c['flows']=[x for x in c.get('flows',[]) if (x['from_lat'],x['from_lon'])!=(x['to_lat'],x['to_lon'])]
        keep={k:s[k] for k in ('id','number','domain','draft_number','merged_from_draft','added_round','title','question') if k in s}
        new={**keep,'status':'built'}
        for k in ('plain_summary','search_phrases','actors','typical_branches','typical_levels','reasons'): new[k]=d[k]
        new['related']=s.get('related',[]) if s.get('status')=='built' else []
        if d.get('effects'): new['effects']=d['effects']
        f['situations'][i]=new; done.append(sid)
    json.dump(f,open(L+files[sid[0]],'w'),indent=2,ensure_ascii=False)
json.dump(meta,open(L+'_meta.json','w'),indent=2,ensure_ascii=False)
print('merged',done)
