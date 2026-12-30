cd ~/br; E=$1
python3 audio.py $E.json $E.pkl $E.wav 2>&1 | grep -v -i fontc
ffmpeg -y -loglevel error -i $E.v.mp4 -i $E.wav -c:v copy -af loudnorm=I=-14:TP=-1.2:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart $E.mp4; ls -la $E.mp4
ffmpeg -y -loglevel error -i $E.wav -lavfi "showspectrumpic=s=1800x500:legend=0" spec.png &
ffmpeg -y -loglevel error -ss 6.6 -i $E.mp4 -t 3 -vf "fps=8,scale=270:-1,tile=8x3" -frames:v 1 -update 1 c1.jpg &
ffmpeg -y -loglevel error -ss 59 -i $E.mp4 -t 9.5 -vf "fps=2.5,scale=270:-1,tile=8x3" -frames:v 1 -update 1 c2.jpg &
ffmpeg -y -loglevel error -ss 44.5 -i $E.mp4 -t 6 -vf "fps=4,scale=270:-1,tile=8x3" -frames:v 1 -update 1 c3.jpg & wait
