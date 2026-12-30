import sim,json,pickle,sys
from multiprocessing import Pool
sc=json.load(open('ep02.json')); sim.setup(sc); R=pickle.load(open('ep02.pkl','rb')); st=R[5]['end']
base=sim.room
B=lambda x,y,r:dict(t='bumper',x=x,y=y,r=r)
sp=dict(t='spin',x=540,y=220,L=170,n=2,w=2.6,p=0)
V={'a':[sp,B(245,480,54),B(835,480,54),B(395,745,52),B(685,745,52)],
 'b':[sp,B(245,480,54),B(835,480,54),B(540,600,60),B(380,770,48),B(700,770,48)],
 'c':[sp,B(245,520,54),B(835,520,54),B(540,780,56)],
 'd':[sp,B(330,470,54),B(750,470,54),B(540,650,64),B(215,700,50),B(865,700,50)]}
def f(a):
    v,s=a; sim.room=lambda i:(V[v],540,None) if i==6 else base(i)
    r=sim.run((6,st,s,False,0,'blaze')); return v,s,r
if __name__=='__main__':
    res=Pool(4).map(f,[(v,s) for v in V for s in range(500)],20)
    for v in V:
        q=[r for u,s,r in res if u==v and r]; bl=[r for r in q if r['last']=='blaze']; rb=[r for r in bl if r['rob']>-430]; bump=[r['rob'] for r in bl if r['rob']>-999]
        print(len(bump),sorted(round(x) for x in bump)[-5:],sorted(round(r['dur'],1) for r in bl)[::60],end=' | ');print(v,len(q),len(bl),'rob',len(rb),sorted(round(r['dur'],1) for r in rb)[-12:], 'max h',sorted(round(r['h']) for r in rb)[:8])
