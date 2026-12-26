#!/bin/bash
# Dùng: [NORM=0] ghep_anim.sh <thư_mục_làm_việc> <giong.wav> <độ_dài_giọng_giây> <ra.mp4>
# Ghép chuỗi khung fr/f%04d.jpg (30 fps) + thẻ logo cuối 1,3 giây + giọng. Mặc định cân âm lượng -16 LUFS;
# NORM=0 nếu file giọng đã cân sẵn (ví dụ lấy từ video cũ ~ -17 LUFS) thì giữ nguyên.
set -e; cd "$1"
if [ "${NORM:-1}" = "0" ]; then AF="apad=pad_dur=1.4"; else AF="highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11,apad=pad_dur=1.4"; fi
ffmpeg -v error -y -framerate 30 -i fr/f%04d.jpg -loop 1 -framerate 30 -t 1.3 -i card.png -i "$2" \
 -filter_complex "[0:v][1:v]concat=n=2:v=1:a=0,format=yuv420p[v];[2:a]${AF}[a]" -map "[v]" -map "[a]" \
 -c:v libx264 -crf 19 -preset medium -r 30 -c:a aac -b:a 192k \
 -t "$(python3 -c "print($3+1.3)")" -movflags +faststart "$4"
ffprobe -v error -show_entries format=duration,size -of default=nw=1 "$4"
