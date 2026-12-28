#!/bin/bash
# make.sh <name> <mood> <work dir> <frames dir> <out.mp4>: sound, encode, mux, loudness check
set -e; D=$(cd "$(dirname "$0")"; pwd); W=$3; F=$4
ffmpeg -nostdin -v error -y -i $W/narration.wav -af "highpass=65,equalizer=f=170:t=q:w=1:g=1.5,equalizer=f=3000:t=q:w=1:g=1.5,acompressor=threshold=0.08:ratio=2:attack=12:release=200" -ar 48000 $W/n48.wav
P=-; [ -f $F/pops.json ] && P=$F/pops.json; ${PY:-python3} $D/sound.py $W/n48.wav $D/$1/timing.js $P $W/mix.wav $2
ffmpeg -nostdin -v error -y -framerate 30 -i $F/%05d.jpg -i $W/mix.wav -vf "scale=1080:1920:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset veryfast -crf 19 -maxrate 9M -bufsize 18M -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -shortest -movflags +faststart $5
echo $1 $(ffmpeg -nostdin -hide_banner -i $5 -af ebur128=peak=true -vn -f null - 2>&1 | grep -E " I:|Peak:" | tail -2) $(ffprobe -v error -select_streams v -show_entries stream=nb_frames:format=duration,size -of csv=p=0 $5)
