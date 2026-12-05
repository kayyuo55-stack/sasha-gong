import json,sys
for v in sys.argv[1:]:
    d=json.load(open(f'sources/{v}.whisper.json'))
    out=[];cur=None;buf=[]
    for s in d['segments']:
        b=int(s['start']//60)
        if b!=cur:
            if buf: out.append(f"[{cur:02d}:00] "+' '.join(buf))
            cur=b;buf=[]
        buf.append(s['text'])
    if buf: out.append(f"[{cur:02d}:00] "+' '.join(buf))
    open(f'sources/{v}.txt','w').write('# whisper medium (zh), first 35 min only\n'+'\n'.join(out))
    print(v,sum(len(x) for x in out))
