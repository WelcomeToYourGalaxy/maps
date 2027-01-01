import csv,io,zipfile,json,sys,re
csv.field_size_limit(10**9)
sys.path.insert(0,'/home/claude/glob')
old=json.load(open('/home/claude/tedcsv/old_rows.json'))
want={(x['pn'],x['WIN_NAME']) for x in old}; print(len(want)); pns={p for p,_ in want}
out={}
for y in range(2016,2023):
    z=zipfile.ZipFile(f'/home/claude/tedcsv/{y}.zip')
    with z.open(z.namelist()[0]) as f:
        for r in csv.DictReader(io.TextIOWrapper(f,encoding='utf-8',errors='ignore')):
            m=re.search(r"NOTICE:(\d+-\d{4})",r.get('TED_NOTICE_URL') or '')
            if m and m.group(1) in pns and r['B_CONTRACTOR_SME']: out.setdefault(r['WIN_NAME'],[]).append([m.group(1),r['B_CONTRACTOR_SME']])
    print(y,len(out),flush=True)
json.dump(out,open('sme_old.json','w'),ensure_ascii=False)
