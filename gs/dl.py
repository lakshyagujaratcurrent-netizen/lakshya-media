# usage: python3 -I dl.py photos.json out_dir   (photos.json = {"key":"Commons_File_Name.jpg",...})
# Wikimedia rate-limits shared IPs: one request at a time, standard 960px thumb, long waits on 429.
import hashlib,urllib.request,urllib.parse,time,sys,os,json
UA={'User-Agent':'GyanSarthiCA/1.0 (https://t.me/gyansarthiofficial)'}
F=json.load(open(sys.argv[1]));out=sys.argv[2];os.makedirs(out,exist_ok=True)
for rnd in range(4):
    left=[k for k in F if not os.path.exists(f'{out}/{k}.jpg')]
    if not left: break
    for k in left:
        n=F[k].replace(' ','_');h=hashlib.md5(n.encode()).hexdigest();q=urllib.parse.quote(n)
        u=f'https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/960px-{q}'
        try:
            d=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read();open(f'{out}/{k}.jpg','wb').write(d);print(k,'ok',flush=True)
        except urllib.error.HTTPError as e:
            print(k,e.code,flush=True)
            if e.code==404: F[k]=None
        time.sleep(100)
    F={k:v for k,v in F.items() if v}
print('missing:',[k for k in F if not os.path.exists(f'{out}/{k}.jpg')])
