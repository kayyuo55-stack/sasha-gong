#!/bin/bash
export PATH=$HOME/.deno/bin:$PATH
YT=/workspace/video-magazine/.venv/bin/yt-dlp
cd /workspace/projects/sasha-gong/audio
for v in NelUV-pmMus NC5-FQCsuBU 4jjLK78ZANM; do
  for attempt in 1 2 3 4 5; do
    [ -f $v.mp4 ] && break
    rm -f $v.*.part $v.part
    $YT -q --no-warnings --extractor-args "youtube:player_client=android" -f "18/140/139" --http-chunk-size 5M -o "$v.mp4" "https://youtu.be/$v" 2>>dl.log
    [ -f $v.mp4 ] && break
    echo "$v attempt $attempt failed $(date)" >> dl.log; sleep 90
  done
  [ -f $v.mp4 ] && echo "$v downloaded $(date)" >> dl.log
  sleep 20
done
echo DLDONE2 >> dl.log
