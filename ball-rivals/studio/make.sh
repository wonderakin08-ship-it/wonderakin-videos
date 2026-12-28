set -e; cd ~/br; E=$1
python3 sim.py $E.json $E.pkl; (python3 audio.py $E.json $E.pkl $E.wav & python3 render.py $E.json $E.pkl $E.v.mp4 & wait) 2>&1 | grep -vi fontc
ffmpeg -y -loglevel error -i $E.v.mp4 -i $E.wav -c:v copy -af loudnorm=I=-14:TP=-1.2:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart $E.mp4; ffprobe -v error -show_entries format=duration,size -of csv $E.mp4
