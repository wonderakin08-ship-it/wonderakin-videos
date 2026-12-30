# sheet.sh file start dur fps out
ffmpeg -y -loglevel error -ss $2 -i $1 -t $3 -vf "fps=$4,scale=225:-1,tile=8x4" -frames:v 1 -update 1 $5
