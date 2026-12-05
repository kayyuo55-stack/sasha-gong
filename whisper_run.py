import os,sys,subprocess,time,json
import numpy as np
from faster_whisper import WhisperModel
ids=sys.argv[1:]
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=8)
for v in ids:
    out=f'sources/{v}.whisper.json'
    if os.path.exists(out): continue
    p=f'audio/{v}.mp4'
    while not os.path.exists(p):
        if 'DLDONE2' in open('audio/dl.log').read() and not os.path.exists(p): break
        time.sleep(30)
    if not os.path.exists(p): print('skip',v,flush=True); continue
    raw=subprocess.run(['ffmpeg','-v','error','-t','2100','-i',p,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout
    a=np.frombuffer(raw,np.int16).astype(np.float32)/32768.0
    t0=time.time()
    segs,info=m.transcribe(a,language='zh',vad_filter=True,condition_on_previous_text=False,beam_size=5,
        initial_prompt='以下是粵語時事評論直播節目，主持人龔小夏和袁弓夷，討論美國政治、中共、香港。')
    s=[{'start':round(x.start,1),'text':x.text.strip()} for x in segs if x.text.strip()]
    json.dump({'source':'faster-whisper medium (zh), first 35 min','segments':s},open(out,'w'),ensure_ascii=False)
    print(v,'done',round(time.time()-t0),flush=True)
