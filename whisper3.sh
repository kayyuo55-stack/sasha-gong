#!/bin/bash
cd /workspace/projects/sasha-gong
while kill -0 345456 2>/dev/null; do sleep 20; done
/workspace/video-magazine/.venv/bin/python whisper_run.py NelUV-pmMus NC5-FQCsuBU 4jjLK78ZANM >> whisper.out 2>&1
echo W3DONE >> whisper.out
