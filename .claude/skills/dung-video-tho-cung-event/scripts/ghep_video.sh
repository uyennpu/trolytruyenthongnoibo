#!/bin/bash
# Dùng: ghep_video.sh <thư_mục_làm_việc> <giong.wav> <độ_dài_giọng_giây> <ra.mp4>
# Ghép ảnh (list.txt) + giọng. Giữ nguyên giọng, chỉ cân âm lượng -16 LUFS, đệm 1,4 giây cho thẻ logo cuối.
set -e; cd "$1"
ffmpeg -v error -y -f concat -safe 0 -i list.txt -i "$2" \
 -af "highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11,apad=pad_dur=1.4" \
 -vf "fps=30,format=yuv420p" -c:v libx264 -crf 19 -preset medium -c:a aac -b:a 192k \
 -t "$(python3 -c "print($3+1.3)")" -movflags +faststart "$4"
ffprobe -v error -show_entries format=duration,size -of default=nw=1 "$4"
