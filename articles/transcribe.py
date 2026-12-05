#!/usr/bin/env python3
import sys, time, json, subprocess
from pathlib import Path
import numpy as np
from faster_whisper import WhisperModel

audio = sys.argv[1]
out = Path(sys.argv[2])
lang = sys.argv[3] if len(sys.argv)>3 else "zh"
prompt = "以下是龚小夏主持的普通话时事节目《每日读报》。她朗读并评述英文新闻，会提到报纸和杂志名称、文章标题、作者和日期。"

print("decoding audio with ffmpeg...", flush=True)
t0=time.time()
raw=subprocess.run(
    ["ffmpeg","-v","error","-i",audio,"-f","s16le","-ac","1","-ar","16000","-"],
    capture_output=True, check=True,
).stdout
if raw==b"":
    raise SystemExit(f"ffmpeg produced no audio; stderr={subprocess.run(['ffmpeg','-i',audio],capture_output=True).stderr}")
a=np.frombuffer(raw, np.int16).astype(np.float32)/32768.0
dur=len(a)/16000
print(f"decoded {dur:.1f}s in {time.time()-t0:.0f}s, samples={len(a)}", flush=True)
del raw

print("loading large-v3-turbo...", flush=True)
t0=time.time()
model=WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=8)
print(f"model loaded in {time.time()-t0:.0f}s", flush=True)

t1=time.time()
segs, info = model.transcribe(
    a,
    language=lang,
    vad_filter=True,
    condition_on_previous_text=False,
    beam_size=5,
    initial_prompt=prompt,
)
print("detected language", getattr(info,"language",None), "duration", getattr(info,"duration",None), flush=True)
segments=[]
for x in segs:
    text=(x.text or "").strip()
    if not text:
        continue
    rec={"start":round(x.start,2),"end":round(x.end,2),"text":text}
    segments.append(rec)
    print(f"[{rec['start']:8.1f}] {text}", flush=True)

payload={"source":"faster-whisper large-v3-turbo (zh, full, ffmpeg pcm)","audio":audio,"language":getattr(info,"language",lang),"duration":dur,"elapsed_sec":round(time.time()-t1,1),"segments":segments}
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(payload,ensure_ascii=False,indent=2),encoding="utf-8")
lines=[]
cur=None
buf=[]
for s in segments:
    b=int(s["start"]//60)
    if b!=cur:
        if buf:
            lines.append(f"[{cur:02d}:00] "+" ".join(buf))
        cur=b; buf=[]
    buf.append(s["text"])
if buf:
    lines.append(f"[{cur:02d}:00] "+" ".join(buf))
Path(str(out).replace(".json",".txt")).write_text("\n".join(lines)+"\n",encoding="utf-8")
print("WROTE", out, "segs", len(segments), "elapsed", round(time.time()-t1,1), flush=True)
