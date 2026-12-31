import sys, json, pickle, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
sys.argv=[sys.argv[0]]+sys.argv[1:4]
import render as R
SR=48000; N=int(R.NF/60*SR)+SR; mix=np.zeros((N,2)); mus=np.zeros((N,2)); rs=np.random.RandomState(1)
def ms(*xs):
    o=np.zeros(max(map(len,xs)))
    for x in xs: o[:len(x)]+=x
    return o
def T(d): return np.arange(int(d*SR))/SR
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],'bandpass',fs=SR,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,fs=SR,output='sos'),x)
def add(buf,t,x,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=N: return
    x=x[:N-i]; buf[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.41; buf[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.41
def mar(f,d=.35): t=T(d); return (np.sin(2*np.pi*f*t)*np.exp(-t*11)+.35*np.sin(2*np.pi*3.93*f*t)*np.exp(-t*34)+.12*np.sin(2*np.pi*9.2*f*t)*np.exp(-t*60))
def sweep(f0,f1,d,dec=6,curve=1): t=T(d); f=f0+(f1-f0)*(t/d)**curve; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*dec)
def noise(d,lo,hi,dec): t=T(d); return bp(rs.randn(len(t)),lo,hi)*np.exp(-t*dec)
def thud(p=1): return ms(sweep(170*p,60*p,.16,20),.25*noise(.05,300,1800,70))
def boing(p=1): t=T(.35); f=(260+240*np.exp(-t*7))*p*(1+.10*np.sin(2*np.pi*23*t)*np.exp(-t*4)); s=np.sin(2*np.pi*np.cumsum(f)/SR); return (s+.3*np.sin(6*np.pi*np.cumsum(f)/SR))*np.exp(-t*10)*.6
def bonk(): t=T(.45); return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,a,d in((312,1,9),(517,.6,13),(843,.4,18),(1290,.25,26)))
def crunch(g=1):
    x=np.zeros(int(.3*SR))
    for k in range(9): i=int(rs.uniform(0,.16)*SR); n=noise(.05,500+rs.rand()*1500,5200,75); x[i:i+len(n)]+=n*rs.uniform(.5,1.3)
    y=sweep(150,48,.3,13); x[:len(y)]+=1.1*y; return x*g
def whoosh(d,up=True): t=T(d); n=rs.randn(len(t)); e=np.sin(np.pi*t/d)**2; k=t/d if up else 1-t/d; return (bp(n,300,1200)*(1-k)+bp(n,1200,5000)*k)*e
def burp(): 
    t=T(1.0); f=78+22*np.sin(2*np.pi*3.1*t)-26*t; ph=np.cumsum(f)/SR; s=2*(ph%1)-1; am=.55+.45*np.sign(np.sin(2*np.pi*27*t+3*np.sin(9*t)))
    return (bp(s*lp(am,180),180,900)*2.4+bp(s,60,240))*np.minimum(1,t*30)*np.minimum(1,(1.0-t)*7)
def blip(f): t=T(.075); s=np.sin(2*np.pi*f*t+1.5*np.sin(2*np.pi*f*2*t)); return s*np.sin(np.pi*t/.075)
NOTE={'blaze':392,'splash':523,'boulder':196,'zip':784,'duchess':659,'sprout':880,'boo':587,'patch':294}
last={}
for i,r in enumerate(R.rooms):
    t0=R.starts[i]/60; op=t0+r['open']/60; tl=t0+r['lastf']/60
    add(mix,op,ms(sweep(420,130,.18,14),.5*noise(.12,400,3000,28)),.5)
    for f,kind,n,o,j,x,y in r['hits']:
        t=t0+f/60; key=(n,kind)
        if t-last.get(key,-9)<.075: continue
        last[key]=t; v=min(1,max(0,j-100)/900)**.7; p=max(-.6,min(.6,(x-540)/700))
        if t<op and v<.4: v*=.4
        if kind==6: add(mix,t,thud(1.8),.2,p)
        elif kind==1: add(mix,t,mar(NOTE[n]*1.5,.18),.10+.22*v,p)
        elif kind==2: add(mix,t,thud(1.5 if n in('zip','sprout') else .8 if n=='boulder' else 1.1),.12+.4*v,p)
        elif kind==3: add(mix,t,mar(NOTE[n]),.13+.33*v,p)
        elif kind==4: add(mix,t,bonk() if any(o['t']=='hammer' for o in R.room(i)[0]) else ms(mar(NOTE[n]*.75),.6*thud(1.3)),.16+.38*v,p)
        elif kind==5: add(mix,t,boing(1.25 if n in('zip','sprout') else .7 if n=='boulder' else 1),.2+.25*v,p)
    for k,(f,n) in enumerate(r['exits']): 
        fq=880*2**([0,2,4,5,7,9,11][k]/12); add(mix,t0+f/60,mar(fq,.3)+.5*mar(fq*1.5,.3),.2)
    # the catch: gasp, dive, chomp exactly when the mouth shuts, chew, gulp, slide down
    add(mix,tl,sweep(300,1150,.28,3)*.6,.3); t=T(.75); add(mix,tl+.02,(np.sin(2*np.pi*np.cumsum(90+60*t)/SR)*(.5+.5*np.sin(2*np.pi*14*t)))*np.minimum(1,t*4),.3)
    sv=r.get('saved'); h_=R.HOLD[i]
    if R.VO:   # needle ticks slow down with the needle, then the verdict
        import votefx as V
        px=None
        for q in range(4,18+h_):
            p_=V.needle(q,h_,R.ep['stop'][i]); z_=int(p_*12)
            if px is not None and z_!=px: add(mix,tl+q/60,mar(1500+500*p_,.06),.20)
            px=z_
        add(mix,tl+(18+h_)/60,ms(mar(784,.4),np.pad(mar(1175,.5),(int(.08*SR),0))) if sv else ms(sweep(300,180,.22,8),np.pad(sweep(220,120,.3,7),(int(.12*SR),0))),.5)
    tl+=h_/60
    if sv:
        t=T(1.3); cl=sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,a,d in((523,1,4),(1187,.8,5),(1903,.6,7),(2741,.4,9),(4110,.25,14))); add(mix,tl+20/60,whoosh(.42),.5); add(mix,tl+46/60,ms(cl,noise(.06,1500,8000,50)*1.5,thud(.8)),.62); add(mix,tl+53/60,crunch(.5),.4)
        add(mix,tl+58/60,sum(np.pad(mar(f,.4),(int(k*.1*SR),int((4-k)*.1*SR))) for k,f in enumerate((523,659,784,1047,1319))),.28); add(mix,tl+91/60,whoosh(.55,False),.28); add(mix,tl+62/60,boing(.6),.3); continue
    add(mix,tl+20/60,whoosh(.42),.5); add(mix,tl+46/60,crunch(),.95); 
    add(mix,tl+59/60,crunch(.5),.6); add(mix,tl+70/60,crunch(.4),.5)
    add(mix,tl+82/60,sweep(240,95,.16,9)+.0,.5); add(mix,tl+91/60,whoosh(.55,False),.28)
    add(mix,tl+53/60,sum(np.pad(mar(f,.4),(int(k*.13*SR),int((3-k)*.13*SR))) for k,f in enumerate((392,370,349,311))),.22)
for s in R.ep['say']:
    t0=(R.starts[s['room']] if s['room']<R.NR else R.FIN)/60+s['t']; b=NOTE[s['who']]*.62
    for k,ch in enumerate(s['text'][:11]):
        if ch.isalpha(): add(mix,t0+k*.07,blip(b*(1+.22*((ord(ch)*7)%5-2)/2)),.17)
F=R.FIN/60; B=F+R.BURP/60
if R.FX:   # sounds of the moving exit, the dark room and the fireworks
    slam=ms(bonk()*.8,sweep(120,50,.25,14),noise(.09,1500,7000,45)*.6)
    squeak=lambda: ms(sweep(700,1250,.09,6),np.pad(sweep(900,1500,.09,6),(int(.1*SR),0)))*.5
    for i,r in enumerate(R.rooms):
        t0=R.starts[i]/60; prev=0; E=R.EXIT[i]
        for f,fr in enumerate(r['frames'][:r['lastf']]):
            if E and E['m']!='sine' and fr['hole'][2] and not prev and f>r['open']: p=(fr['hole'][0]-540)/700; add(mix,t0+f/60,squeak(),.3,p); add(mix,t0+f/60,whoosh(.35),.22,p)
            prev=fr['hole'][2] if E else 0
        if E: add(mix,t0+r['lastf']/60+.03,slam,.5)
        if len(r['exits'])>1:   # heartbeat while two are left
            a=r['exits'][-2][0]+t0*0; t=a/60+.1
            while t<r['lastf']/60-.15: add(mix,t0+t,sweep(75,45,.13,16),.55); add(mix,t0+t+.17,sweep(68,42,.12,18),.4); t+=.62
        if R.ep['fx'].get('dark')==i: add(mix,t0+(r['open']+24)/60,sweep(700,60,.8,3),.35); add(mix,t0+(r['lastf']+6)/60,sweep(200,900,.18,8),.25)
    tw=R.starts[-2]/60+R.rooms[-1]['lastf']/60; t=T(.5); add(mix,tw,bp(rs.randn(len(t)),1500,9000)*np.exp(-t*9)*(.4+.6*(rs.rand(len(t))>.5)),.35)
    for d in() if R.NY else (4,24,52,250,275,310,335):
        t=F+d/60
        if t+.4<R.NF/60: add(mix,t,sweep(900,2400,.34,2)*.5,.1); add(mix,t+22/60,ms(sweep(130,45,.3,10),noise(.5,1200,8000,9)*.6),.3)
def blast(p=1): return ms(sweep(130*p,32,.7,6),noise(.55,60,900,7)*1.5,noise(.16,900,7000,26)*.8)
fire=lambda d:(lambda n:bp(n,250,1800)*np.repeat(.5+rs.rand(len(n)//900+1),900)[:len(n)])(rs.randn(int(d*SR)))
for g,x,y,rr,kd,vic,i in R.BOOM:
    p=max(-.6,min(.6,(x-540)/700))
    if kd=='belly': add(mix,g/60,lp(blast(.8),1400)*1.3,.95); add(mix,g/60+.35,burp()*.5,.35)
    elif kd=='bomb': add(mix,g/60,blast(),.85,p)
    elif R.NY and kd in('fire','puff'): add(mix,g/60,noise(.22,300,2600,20),.45,p)
    elif kd=='fire': add(mix,g/60,ms(blast(1.7)[:int(.35*SR)]*np.linspace(1,0,int(.35*SR)),noise(.2,2000,8000,18)*.4),.42,p)
    elif kd=='touch': t=T(.35); add(mix,g/60,fire(.35)*np.exp(-t*9),.3,p)
    else: add(mix,g/60,noise(.2,800,3000,16),.15,p)
for g,vx,vy in R.SPITS: t=T(.45); add(mix,g/60-.03,whoosh(.3)+0,.5) if R.NY else add(mix,g/60-.03,fire(.45)*np.exp(-t*6)*np.minimum(1,t*60)+sweep(260,90,.45,9)*.7,.5,max(-.5,min(.5,vx/1500)))
for i,r in enumerate(R.rooms):   # fuse hiss while a bomb is lit
    pr=[0]*9
    for f,fr in enumerate(r['frames'][:r['lastf']]):
        for q,(x,y,s_,tl) in enumerate(fr.get('bomb',[])):
            if s_==1 and pr[q]==0: d=max(.08,tl); t=T(d); add(mix,(R.starts[i]+f)/60,bp(rs.randn(len(t)),3500,11000)*np.minimum(1,t*50),.16,(x-540)/900); add(mix,(R.starts[i]+f)/60,sweep(900,1900,d,1)*.4,.2,(x-540)/900)
            pr[q]=s_
for i,r in enumerate(R.rooms):   # inhale, snap, gulp
    pr=0
    for f,fr in enumerate(r['frames'][:r['lastf']]):
        s=fr['mu'][1]
        if s>0 and pr==0:
            L=next((q for q in range(f,r['lastf']) if r['frames'][q]['mu'][1]<=0),r['lastf'])-f; d=max(.15,L/60); t=T(d); n=rs.randn(len(t)); k=np.minimum(1,t/d*1.3); e=np.minimum(1,t*7)*np.minimum(1,(d-t)*9)
            add(mix,(R.starts[i]+f)/60,(bp(n,250,900)*(1-k)+bp(n,900,4200)*k)*e+.10*np.sin(2*np.pi*np.cumsum(140+260*k)/SR)*e,.62)
        pr=s
    for f in r.get('gulps',[]): add(mix,(R.starts[i]+f)/60,sweep(420,110,.2,9),.7); add(mix,(R.starts[i]+f)/60+.12,np.concatenate([sweep(90+20*q,70+20*q,.09,6) for q in range(6)]),.5)
for g,x,y,n in R.SNAPS: add(mix,g/60,ms(noise(.05,1200,6500,70),sweep(210,70,.12,22)),.75 if n else .4)
for g,n,i in R.PUNCH: p=(R.TWO[i]['fake']-540)/700; add(mix,g/60-.06,sweep(180,700,.08,3),.35,p); add(mix,g/60,ms(blast(1.8)[:int(.2*SR)]*np.linspace(1,0,int(.2*SR)),bonk()*.6),.75,p); add(mix,g/60+.02,boing(.8),.5,p)
for j in range(R.NR):
    if R.TWO[j]: add(mix,R.shown(j)/60,ms(mar(523,.3),np.pad(mar(392,.4),(int(.09*SR),0))),.25)
if (R.ep.get('hungry') or [None])[0]: add(mix,66/60,whoosh(.42),.7); add(mix,91/60,crunch(),.7)
if R.ep.get('last'):
    for k,ch in enumerate(R.ep['last'][1][:11]):
        if ch.isalpha(): add(mix,B+118/60+k*.07,blip(NOTE[R.ep['last'][0]]*.62*(1+.22*((ord(ch)*7)%5-2)/2)),.17)
for k,f in enumerate((523,659,784,1047)): add(mix,F+.05+k*.11,mar(f,.8)+.4*mar(f*2,.8),.34)
for f in(523,659,784,1047): add(mix,F+.55,mar(f,1.2),.22)
add(mix,F+70/60,whoosh(.6,False),.35); add(mix,B-.62,np.concatenate([sweep(80,60,.14,6)]*4),.5); add(mix,B-.03,burp(),.62)
for f,n in R.POPS: add(mix,F+f/60,sweep(300,900,.09,8),.3)
pv={}
for f in range(1,R.NF-R.FIN):   # landings in the finale
    a,b=R.FINB[f-1],R.FINB[f]
    for n in b:
        if n in a and b[n][4]-a[n][4]<-220 and f-pv.get(n,-99)>8: pv[n]=f; add(mix,F+f/60,ms(mar(NOTE[n]),thud()),.2)
add(mix,B+72/60,sweep(500,1000,.12,8),.25)
# music: original bouncy loop; stops dead on every catch, one semitone higher per room
if R.VO:
    for q in range(3): add(mix,(72+24*q)/60,mar((523,523,784)[q],.3),.5)
BPM=138; bt=60/BPM; 
kick=sweep(140,45,.2,14); hat=noise(.04,6000,14000,90); sn=ms(noise(.13,900,6000,28),.4*sweep(220,150,.1,25))
bell=sum(np.sin(2*np.pi*f*T(.16))*np.exp(-T(.16)*34) for f in(5210,6340,7480,8820))*.35+noise(.16,5000,12000,40)*.5
if R.NY:
    for q in range(3): add(mix,F+(6+34*q)/60,mar(880,.4)+.5*mar(440,.4),.5)
    for q in range(16):
        t_=F+(86+q*21)/60
        if t_+.5<R.NF/60: add(mix,t_,sweep(900,2400,.34,2)*.5,.07); add(mix,t_+22/60,ms(sweep(130,45,.3,10),noise(.5,1200,8000,9)*.6),.24)
def pizz(f,d=.22): t=T(d); return sum(np.sin(2*np.pi*f*h*t)*np.exp(-t*(12+5*h))/h for h in(1,2,3,4))
roots=[0,0,5,5,3,3,7,7]; mel=[[0,None,7,None,12,10,7,None],[None,3,None,7,10,None,7,3],[5,None,12,None,17,15,12,None],[None,8,None,12,15,None,12,8],[3,None,10,None,15,14,10,None],[None,7,None,10,14,None,10,7],[7,None,14,None,19,17,14,11],[7,11,14,17,19,None,None,None]]
def loop(t0,t1,key,full=True):
    k=0
    while t0+k*bt/2<t1:
        t=t0+k*bt/2; bar=(k//8)%8; st=k%8; rf=110*2**((key+roots[bar])/12)
        if st in(0,3,4,6): add(mus,t,pizz(rf*(2 if st==3 else 1),.3),.30)
        if st%2: add(mus,t,pizz(rf*4,.09)+pizz(rf*4*2**(3/12 if bar not in(6,7) else 4/12),.09),.07,.2)
        if st in(0,4): add(mus,t,kick,.42)
        if st in(2,6): add(mus,t,sn,.13)
        add(mus,t,hat,.05,-.2)
        if R.NY and st%2==0: add(mus,t,bell,.10 if st%4 else .16,.25)
        m=mel[bar][st]
        if full and m is not None: add(mus,t,mar(220*2**((key+m)/12),.25),.15,.15)
        k+=1
for i,r in enumerate(R.rooms):
    a=R.starts[i]/60-(0 if i==0 else .1); b=(R.starts[i]+r['lastf'])/60
    loop(a,b-.02,i,i>0 or True)
    i1=int(b*SR); mus[i1:i1+int(.02*SR)]*=np.linspace(1,0,int(.02*SR))[:,None]; mus[i1+int(.02*SR):]=0
loop(F+1.1,B-.7,3); j=int((B-.68)*SR); mus[j:]=0
loop(B+1.05,R.NF/60-.3,3)
L=int(R.NF/60*SR); x=mix*.9+mus*.62; d=int(.09*SR); x[d:]+=.10*x[:-d]; x=x[:L]; x=np.tanh(x*1.25); x*=.92/np.abs(x).max(); x[-2400:]*=np.linspace(1,0,2400)[:,None]
wavfile.write(sys.argv[3],SR,(x*32767).astype(np.int16))
print('peak ok',L/SR,'rms',20*np.log10(np.sqrt((x**2).mean())))
