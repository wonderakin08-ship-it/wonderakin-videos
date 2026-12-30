import sys; sys.argv=['render.py','ep02.json','ep02.pkl','ep02.v.mp4']
import render as R
R.work(R.NF*7//8,R.NF,'/tmp/seg7.mp4')
