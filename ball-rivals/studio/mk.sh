cd /root/br; E=$1
(python3 audio.py $E.json $E.pkl $E.wav & python3 render.py $E.json $E.pkl $E.v.mp4 & wait) 2>&1 | grep -vi fontc
ffmpeg -y -loglevel error -i $E.v.mp4 -i $E.wav -c:v copy -af loudnorm=I=-14:TP=-1.2:LRA=11,alimiter=limit=0.62:level=0 -ar 48000 -c:a aac -b:a 192k -movflags +faststart $E.mp4
