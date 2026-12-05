import json,sys,os
# json3 auto captions -> text grouped by ~60s with [mm:ss] stamps
def conv(vid, step=60):
    d=json.load(open(f'sources/{vid}.yue-orig.json3'))
    segs=[]
    for e in d.get('events',[]):
        if 'segs' not in e: continue
        t=e.get('tStartMs',0)/1000
        s=''.join(x.get('utf8','') for x in e['segs']).replace('\n',' ').strip()
        if s: segs.append((t,s))
    out=[];cur=None;buf=[]
    for t,s in segs:
        b=int(t//step)
        if b!=cur:
            if buf: out.append(f"[{cur*step//60:02d}:{cur*step%60:02d}] "+' '.join(buf))
            cur=b;buf=[]
        buf.append(s)
    if buf: out.append(f"[{cur*step//60:02d}:{cur*step%60:02d}] "+' '.join(buf))
    txt='\n'.join(out)
    open(f'sources/{vid}.txt','w').write(txt)
    return len(txt)
for v in sys.argv[1:]: print(v,conv(v))
