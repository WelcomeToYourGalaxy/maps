import urllib.request,os,time
H=os.path.dirname(os.path.abspath(__file__)); os.makedirs(H+'/web4',exist_ok=True)
for k,u in (('NGS','https://nass.gov.ng/documents/download/11082'),('NGH','https://nass.gov.ng/documents/download/11073')):
    try: b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'legislature-list-reader/1.0'}),timeout=60).read(); open(H+'/web4/'+k,'wb').write(b); print(k,len(b),b[:8])
    except Exception as e: print(k,e)
