#!/bin/bash
id=$1; cd /tmp/reels; mkdir -p $id
for f in /downloads/${id}_b*-m1.wav; do i=$(basename $f | sed -E 's/.*_b([0-9]+)-.*/\1/'); [ -f $id/b$i.wav ] || ffmpeg -y -loglevel error -i $f -af "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05" -ar 24000 -ac 1 -c:a pcm_s16le $id/b$i.wav; done
BUDGET=100 python3 reel_v2.py fast_d33.json $id 2>&1 | tail -1
[ -f $id.mp4 ] && ffmpeg -y -loglevel error -i $id.mp4 -c:v libx264 -preset veryfast -crf 27 -c:a copy -movflags +faststart /downloads/final_${id}.mp4 && ls -la /downloads/final_${id}.mp4
