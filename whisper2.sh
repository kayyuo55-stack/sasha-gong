#!/bin/bash
cd /workspace/projects/sasha-gong
while pgrep -f "whisper_run.py YullX3r9tXk" >/dev/null; do sleep 20; done
sed -i "s/'DLDONE' in/'DLDONE2' in/" whisper_run.py
/workspace/video-magazine/.venv/bin/python whisper_run.py 4LKeobfCLX4 6tA7sF0TUj8 NelUV-pmMus NC5-FQCsuBU 4jjLK78ZANM >> whisper.out 2>&1
