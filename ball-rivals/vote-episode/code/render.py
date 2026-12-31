import sys, json, pickle, math, random, subprocess, os
from multiprocessing import Process
import pymunk
from art import *
import fx as FXL, votefx as VFX
from sim import km,HS,HOLD,SAVED,VOTE,TWO,BR,FR,setup,EXIT,room,pose,top,gate_y,floor_y,CH,XL,XR,ANTE,BODY,PITCH,HOLE,TAIL,FPS,ORDER
VW,VH=1080,1920; Z0=.95; OFF=250
BG=[(140,208,238),(164,222,172),(250,200,146),(204,182,242),(250,224,138),(246,166,164),(104,112,182),(255,216,116)]
ep=json.load(open(sys.argv[1])); NY=ep.get('ny'); BG=[BG[k] for k in ep.get('bg',range(8))] if not NY else [(74,124,200),(116,96,184),(60,146,166),(150,96,170),(70,104,186),(176,84,120),(48,58,124),(34,40,96)]; setup(ep); rooms=pickle.load(open(sys.argv[2],'rb')); outp=sys.argv[3]; FX=ep.get('fx'); VO=ep.get('vote'); OFF=350 if VO else 250
NR=len(rooms); order=[r['last'] for r in rooms if not r.get('saved')]; win=[n for n in ORDER if n not in order][0]; starts=[0]
for r in rooms: starts.append(starts[-1]+len(r['frames']))
FIN=starts[-1]; NF=FIN+int(ep.get('fin',7.2)*FPS); FLOOR=gate_y(NR)
ease=lambda x:(lambda u:u*u*(3-2*u))(max(0,min(1,x)))
back=lambda x:1+2.7*(min(1,x)-1)**3+1.7*(min(1,x)-1)**2 if x>0 else 0
def eas(a,b,k):return ease((k-a)/(b-a))
PTS=[10,7,5,4,3,2,1,0]; rank=[win]+order[::-1]
BURP=int(2.6*FPS)
if ep.get('prev'): # season table = points so far + this episode; ties go to whoever placed higher today
    got=dict(zip(rank,PTS)); tot={n:ep['prev'][n]+got[n] for n in rank}
    ep['standings']=[(n,tot[n],got[n]) for n in sorted(rank,key=lambda n:(-tot[n],rank.index(n)))]
def finale():
    sp=pymunk.Space(); sp.gravity=(0,1500); sp.iterations=20; S=sp.static_body
    for a,b in(((XL-40,FLOOR-3000),(XL-40,FLOOR+50)),((XR+40,FLOOR-3000),(XR+40,FLOOR+50)),((0,FLOOR+40),(1080,FLOOR+40))):
        s=pymunk.Segment(S,a,b,40); s.elasticity=.55; s.friction=.5; sp.add(s)
    B={}
    def add(n,x,y,vx,vy):
        r,m,h,e=CH[n]; b=pymunk.Body(m,pymunk.moment_for_circle(m,0,r)); b.position=(x,y); b.velocity=(vx,vy); c=pymunk.Circle(b,r); c.elasticity=e*.9; c.friction=.4; sp.add(b,c); B[n]=b
    e=rooms[-1]['end'][win]; add(win,*e[:4]); out=[]; rnd=random.Random(5); pops=[]
    for f in range(NF-FIN):
        w=B[win]
        if f<BURP and f%40==8 : w.velocity=((540-w.position.x)*1.3,-430)
        if f>BURP and rnd.random()<.03 and abs(w.velocity.y)<30: w.velocity=(0,-300)
        if f>=BURP and (f-BURP)%5==0 and (f-BURP)//5<len(order):
            n=order[(f-BURP)//5]; k=(f-BURP)//5; add(n,540+rnd.uniform(-60,60),FLOOR-730,[-520,470,-300,330,-620,610,-120][k],-260); pops.append((f,n))
        for _ in range(4): sp.step(1/240)
        out.append({n:(b.position.x,b.position.y,b.angle,b.velocity.x,b.velocity.y,False) for n,b in B.items()})
    return out,pops
FINB,POPS=finale()
def allb(g):
    if g>=FIN: return FINB[g-FIN]
    i=max(k for k in range(NR) if starts[k]<=g); return rooms[i]['frames'][g-starts[i]]['b']
# per-ball smoothed tilt / squash
TILT=[];st={n:0 for n in ORDER};SQ=[];sq={n:(0,0) for n in ORDER};HURT=[];hu={n:0 for n in ORDER};prev={}
hits={}
for i,r in enumerate(rooms):
    for h in r['hits']: 
        if h[4]>620: hits.setdefault(starts[i]+h[0],[]).append(h[2])
for g in range(NF):
    b=allb(g)
    for n,v in b.items():
        st[n]+=(max(-.45,min(.45,v[3]/1300))-st[n])*.12
        if n in prev and n in b:
            dx,dy=v[3]-prev[n][3],v[4]-prev[n][4]; d=math.hypot(dx,dy)
            if d>260: sq[n]=(min(.3,d/4200),math.atan2(dy,dx))
            else: sq[n]=(sq[n][0]*.8,sq[n][1])
        hu[n]=max(0,hu[n]-1)
    for n in hits.get(g,[]): hu[n]=20
    TILT.append(dict(st));SQ.append(dict(sq));HURT.append(dict(hu));prev=b
# ---------- effects tables
SPARK={}; CRACK=[]
if FX:
    cool={}
    for i,rr in enumerate(rooms):
        for f,kind,n,o,j,x,y in rr['hits']:
            g=starts[i]+f
            if g-cool.get(n,-99)<9: continue
            if j>(560 if kind in(4,5) else 760): cool[n]=g; SPARK.setdefault(g,[]).append((x,y,min(1,(j-500)/900),n))
            if kind==2 and j>520 and top(i)+ANTE+90<y<floor_y(i)-140 and (x<XL+CH[n][0]+5 or x>XR-CH[n][0]-5) and all(abs(y-q[2])>110 or q[1]!=(-1 if x<540 else 1) for q in CRACK): CRACK.append((g,-1 if x<540 else 1,y,min(1,j/1400),i))
RAGE=(FX or {}).get('rage',[0]*9)     # Blaze's fire, room by room (index 7 = finale)
BOOM=[(starts[i]+f,x,y,R_,kd,vic,i) for i,rr in enumerate(rooms) for f,x,y,R_,kd,vic in rr.get('booms',[])]
if RAGE[2]:   # from room 3 on, whatever Blaze hits catches fire for a moment (picture only)
    c0=-99
    for i,rr in enumerate(rooms):
        for f,kind,n,o,j,x,y in rr['hits']:
            if n=='blaze' and i>=2 and j>430 and kind in(2,3,4,5) and starts[i]+f-c0>16 and f<rr['lastf'] and y<floor_y(i)-40: c0=starts[i]+f; BOOM.append((c0,x,y,125,'touch',[],i))
SPITS=[(starts[i]+f,vx,vy) for i,rr in enumerate(rooms) for f,vx,vy in rr.get('spits',[])]
SNAPS=[(starts[i]+f,x,y,n) for i,rr in enumerate(rooms) for f,x,y,n in rr.get('snaps',[])]
BELLY=[q[0] for q in BOOM if q[4]=='belly']
PUNCH=[(starts[i]+f,n,i) for i,rr in enumerate(rooms) for f,n in rr.get('punches',[])]
def shown(j): return min([g for g,n,q in PUNCH if q==j]+[starts[j]+rooms[j]['exits'][0][0]])   # first punch or first escape gives the trick away
SOOT={}
for g_,x_,y_,R_,kd_,vic,i_ in BOOM:
    for n in vic: (NY and kd_!='bomb') or SOOT.setdefault(n,[]).append(g_); [HURT[q].__setitem__(n,max(HURT[q][n],g_+34-q)) for q in range(g_,min(NF,g_+34))]
def track(n,g,m=11):
    p=[]; 
    for q in range(m):
        if g-q<0: break
        b=allb(g-q)
        if n not in b: break
        if p and math.hypot(b[n][0]-p[-1][0],b[n][1]-p[-1][1])>60: break
        p.append(b[n][:2])
    return p
# ---------- static room art
def room_pic(i):
    S=1.25; s=skia.Surface(int(VW*S)+0,int(PITCH*S)+2); c=s.getCanvas(); c.scale(S,S); base=BG[i%8]
    c.drawRect(skia.Rect.MakeWH(VW,PITCH+2),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,PITCH)],[shade(base,1.25),shade(base,.93)])))
    pt=P(shade(base,1.3),a=90)
    if i%4==0:
        for y in range(0,PITCH,150):
            for x in range(0,1200,150): c.drawCircle(x+(75 if (y//150)%2 else 0),y+60,20,pt)
    elif i%4==1:
        for x in range(-1400,1200,150): c.drawPath(path((x,0),(x+60,0),(x+60+700,PITCH),(x+700,PITCH)),pt)
    elif i%4==2:
        for y in range(0,PITCH,110):
            for x in range(-110,1200,220): c.drawRoundRect(skia.Rect.MakeXYWH(x+(110 if (y//110)%2 else 0),y,200,92),12,12,pt)
    else:
        for y in range(40,PITCH,190):
            for x in range(90,1100,190):
                c.save(); c.translate(x+(95 if (y//190)%2 else 0),y); c.rotate(45); c.drawRect(skia.Rect.MakeXYWH(-26,-26,52,52),pt); c.restore()
    if i<NR:
        f=skia.Font(TF,620); num=str(NR-i if NY else i+1); w=f.measureText(num); c.drawString(num,540-w/2,ANTE+BODY*.62,f,P(shade(base,.86),a=110))
    dark=shade(base,.5); 
    if i<NR:
        obs,hole,_=room(i); fy=ANTE+BODY; hl,hr=hole-HOLE/2,hole+HOLE/2
        if TWO[i]:
            a,b_=sorted((TWO[i]['real'],TWO[i]['fake'])); e=HOLE/2; mid=(a+b_)/2
            QS=(path((XL-10,fy-min(130,(a-e-XL)*.5)-12),(a-e-6,fy-8),(a-e,fy+94),(XL-10,fy+94)),path((XR+10,fy-min(130,(XR-b_-e)*.5)-12),(b_+e+6,fy-8),(b_+e,fy+94),(XR+10,fy+94)),path((a+e+6,fy-8),(mid,fy-min(120,(b_-a-2*e)*.4)-14),(b_-e-6,fy-8),(b_-e,fy+94),(a+e,fy+94)))
        for q in() if EXIT[i] else QS if TWO[i] else (path((XL-10,fy-min(150,(hl-XL)*.42)-12),(hl-6,fy-8),(hl,fy+78),(XL-10,fy+78)),path((XR+10,fy-min(150,(XR-hr)*.42)-12),(hr+6,fy-8),(hr,fy+78),(XR+10,fy+78))):
            c.drawPath(q,P(shade(base,.62))); c.save(); c.clipPath(q); 
            for k in range(-2,14): c.drawPath(path((k*110,fy-200),(k*110+30,fy-200),(k*110-70,fy+90),(k*110-100,fy+90)),P(shade(base,.55)))
            c.restore(); c.drawPath(q,P(OUT,7))
        for o in obs:
            y=o.get('y',0)+ANTE
            if o['t']=='peg':
                c.drawCircle(o['x']+5,y+9,o['r'],P(0xff000000,a=40)); c.drawCircle(o['x'],y,o['r'],P(0xffffffff)); c.save(); c.clipPath(skia.Path().addCircle(o['x'],y,o['r']),doAntiAlias=True)
                for k in range(-2,3): c.drawPath(path((o['x']+k*24-20,y-30),(o['x']+k*24-8,y-30),(o['x']+k*24+16,y+30),(o['x']+k*24+4,y+30)),P(C(238,70,90)))
                c.restore(); c.drawCircle(o['x'],y,o['r'],P(OUT,5.5))
            if o['t']=='ramp':
                a,b=o['a'],o['b']; c.drawLine(a[0],a[1]+ANTE+8,b[0],b[1]+ANTE+8,P(0xff000000,30,a=45)); c.drawLine(*[a[0],a[1]+ANTE,b[0],b[1]+ANTE],P(OUT,34)); c.drawLine(a[0],a[1]+ANTE,b[0],b[1]+ANTE,P(C(214,140,74),24)); c.drawLine(a[0],a[1]+ANTE-6,b[0],b[1]+ANTE-6,P(C(240,176,104),6))
    for x0,x1 in((-20,XL),(XR,1100)):
        r=skia.Rect.MakeLTRB(x0,-4,x1,PITCH+4); c.drawRect(r,P(dark)); 
        for y in range(0,PITCH,95): c.drawLine(x0,y+(40 if x0<0 else 0),x1,y+(40 if x0<0 else 0),P(shade(base,.4),5))
        c.drawLine(XL if x0<0 else XR,-4,XL if x0<0 else XR,PITCH+4,P(OUT,8))
    if NY:
        FXL.garland(c,XL,XR,ANTE+44,i)
        if i<NR:
            if not EXIT[i] and not TWO[i]: FXL.snowcap(c,(XL,fy-min(150,(hl-XL)*.42)-12),(hl-6,fy-8),i); FXL.snowcap(c,(hr+6,fy-8),(XR,fy-min(150,(XR-hr)*.42)-12),i+9)
            for o in obs:
                if o['t']=='ramp':
                    a,b=o['a'],o['b']; a,b=(a,b) if a[0]<b[0] else (b,a); FXL.snowcap(c,(a[0]+4,a[1]+ANTE-15),(b[0]-4,b[1]+ANTE-15),int(a[1]),.7)
                if o['t']=='peg': FXL.snowcap(c,(o['x']-17,o['y']+ANTE-19),(o['x']+17,o['y']+ANTE-19),int(o['x']),.55)
        else: FXL.snowcap(c,(XL,PITCH-6),(XR,PITCH-6),3)
    return s.makeImageSnapshot(),S
PIC={}
def dyn(c,i,fr,r,g0):
    obs,_,_=room(i); gy=gate_y(i); t=fr['ck'] if fr else 0
    for o in obs:
        if o['t'] in('peg','ramp'): continue
        x,y,a=pose(o,t) if o['t']!='bumper' else (o['x'],o['y'],0); y+=gy
        if o['t']=='bumper':
            kf=(fr or {}).get('bump',{}).get((o['x'],o['y'])); d=(g0-kf) if kf is not None else 99; rr=o['r']*(1+.22*math.exp(-d/5)*math.cos(d*.7))
            c.drawCircle(x+5,y+10,rr,P(0xff000000,a=40)); c.drawCircle(x,y,rr,P(C(255,96,140) if d>7 else 0xffffffff)); c.drawCircle(x,y,rr*.66,P(C(255,226,110))); c.drawCircle(x,y,rr*.66,P(OUT,4)); c.drawCircle(x,y,rr,P(OUT,6))
            c.save(); c.translate(x,y); st5=[((rr*.4 if k%2==0 else rr*.18)*math.sin(k*math.pi/5),-(rr*.4 if k%2==0 else rr*.18)*math.cos(k*math.pi/5)) for k in range(10)]; c.drawPath(path(*st5),P(C(255,96,140))); c.restore()
            if NY: c.drawRoundRect(skia.Rect.MakeXYWH(x-13,y-rr-15,26,18),5,5,P(C(255,214,90))); c.drawRoundRect(skia.Rect.MakeXYWH(x-13,y-rr-15,26,18),5,5,P(OUT,5)); c.drawCircle(x,y-rr-20,8,P(OUT,5)); c.drawOval(skia.Rect.MakeXYWH(x-rr*.72,y-rr*.8,rr*.5,rr*.3),P(0xffffffff,a=130))
        elif o['t']=='spin':
            c.save(); c.translate(x,y); c.rotate(math.degrees(a))
            for k in range(o['n']):
                c.save(); c.rotate(k*180/o['n']); c.drawLine(-o['L'],0,o['L'],0,P(OUT,40)); c.drawLine(-o['L'],0,o['L'],0,P(C(88,120,240) if k else C(255,120,70),28)); c.drawLine(-o['L']+4,-6,o['L']-4,-6,P(0xffffffff,5,a=110)); c.restore()
            c.drawCircle(0,0,28,P(C(255,226,110))); c.drawCircle(0,0,28,P(OUT,6)); c.drawCircle(0,0,8,P(OUT)); c.restore()
        elif o['t']=='shelf':
            c.drawLine(XL,y,XR,y,P(OUT,6,a=70)); c.drawLine(x-o['L'],y,x+o['L'],y,P(OUT,42)); c.drawLine(x-o['L'],y,x+o['L'],y,P(C(64,190,170),30)); c.drawLine(x-o['L'],y-7,x+o['L'],y-7,P(0xffffffff,5,a=130))
            for q in(-.7,0,.7): c.drawCircle(x+q*o['L'],y+2,6,P(OUT))
        elif o['t']=='hammer':
            px,py=o['x'],o['y']+gy; c.drawLine(px,py,x,y,P(OUT,26)); c.drawLine(px,py,x,y,P(C(214,140,74),15)); c.drawCircle(px,py,18,P(OUT)); 
            c.drawCircle(x,y,o['r'],skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((x-22,y-26),o['r']*1.6,[C(150,156,180),C(64,66,90)]))); c.drawCircle(x,y,o['r'],P(OUT,7)); text(c,'BONK',x,y+13,38)
def gate(c,i,op):
    """floor hatch in two leaves; op 0..1"""
    y=gate_y(i)+12; 
    if op>=1: return
    for sx,x in((1,XL),(-1,XR)):   # leaves slide into the side walls, so they never cross an obstacle
        c.save(); c.clipRect(skia.Rect.MakeLTRB(XL,y-40,XR,y+40)); c.translate(x-sx*480*ease(op),y); 
        q=skia.Rect.MakeLTRB(0,-13,480,13) if sx>0 else skia.Rect.MakeLTRB(-480,-13,0,13)
        c.drawRect(q,P(C(255,214,60))); c.save(); c.clipRect(q)
        for k in range(-7,8): c.drawPath(path((k*70,-14),(k*70+34,-14),(k*70+14,14),(k*70-20,14)),P(OUT))
        c.restore(); c.drawRect(q,P(OUT,5)); c.restore()
def bubble(c,s,x,y,k):
    q=back(k/9); 
    if q<=0: return
    f=skia.Font(TF,46); w=f.measureText(s)+52; x=max(w/2+30,min(1050-w/2,x)); c.save(); c.translate(x,y); c.scale(q,q)
    r=skia.Rect.MakeXYWH(-w/2,-112,w,76); p=skia.Path(); p.addRoundRect(r,30,30); t=path((-16,-42),(18,-42),(0,-8))
    c.drawPath(p,P(OUT,10)); c.drawPath(t,P(OUT,10)); c.drawPath(p,P(0xffffffff)); c.drawPath(t,P(0xffffffff)); text(c,s,0,-58,46,OUT); c.restore()
def hud(c,g,dead):
    r=skia.Rect.MakeXYWH(66,74,948,176 if VO and g<FIN else 108); c.drawRoundRect(r,54,54,P(C(38,26,56),a=215))
    for k,n in enumerate(ORDER):
        x=66+59+k*118.5; de=dead.get(n); p=1
        if de is not None: p=1+.6*max(0,1-(g-de)/14)
        ball(c,n,x,134 if n in('sprout','blaze','duchess') else 128,31*p,0,0,mood='calm',dead=de is not None)
        if de is not None: 
            for a in(-1,1): c.drawLine(x-26*a,104,x+26*a,156,P(OUT,15)); c.drawLine(x-26*a,104,x+26*a,156,P(C(255,70,80),9))
def big(c,s,y,size,k,col=0xffffffff,out=None):
    q=back(k/9)
    if q<=0: return
    if out is not None and k>out: q*=max(0,1-(k-out)/6)
    if q<=0: return
    f=skia.Font(TF,size); w=f.measureText(s); size=min(size,size*980/w); c.save(); c.translate(540,y); c.scale(q,q); text(c,s,0,0,size,col,size*.22); text(c,s,0,0,size,col); c.restore()
def dead_at(g):
    return {r['last']:starts[i]+r['lastf']+48+HOLD[i] for i,r in enumerate(rooms) if not r.get('saved') and g>=starts[i]+r['lastf']+48+HOLD[i]}
def floor(c,j,fr,k,g):
    if j>=NR or not EXIT[j]: return
    F=rooms[j]['frames']; h=(fr or F[0])['hole']; b=(fr or F[0])['b']; m=EXIT[j]['m']; x,v,busy=h; v=v if fr and k<0 else 0
    rem=[q for n,q in b.items() if not q[5]] or [(540,floor_y(j)-900)]; q=min(rem,key=lambda q:math.hypot(q[0]-x,(q[1]-floor_y(j))*.7)); dx,dy=q[0]-x,q[1]-floor_y(j)-40; d=math.hypot(dx,dy)+1
    FXL.hatch(c,x,v,busy,m,floor_y(j),0 if k<0 else min(1,k/5),shade(BG[j%8],.62),XL,XR,HOLE,g/60,(dx/d*.8,dy/d*.8),sign=1 if k<90 else 1-eas(90,108,k) if j==max(q for q in range(NR) if starts[q]<=g) and g<FIN else 0)
def draw(c,g):
    t=g/FPS; fin=g>=FIN
    if fin: i=NR; f=g-FIN; fr=None; k=-1; r=None
    else:
        i=max(k for k in range(NR) if starts[k]<=g); r=rooms[i]; f=g-starts[i]; fr=r['frames'][f]; kr=f-r['lastf']; k=km(kr,HOLD[i]) if kr>=0 else -1
    sv=bool(r and r.get('saved')); GAP[0]=(0,1) if any(q.get('saved') and g>=starts[j]+q['lastf']+HOLD[j]+46 for j,q in enumerate(rooms)) else ()
    b=allb(g); base=lambda j:top(j)-OFF/Z0
    pan=eas(90,126,k); cy=base(i)+pan*PITCH; z=Z0; fx,fyc=540,0; shake=0
    FCY=FLOOR-1420/Z0
    if i==NR-1 and r: cy=base(i)+pan*(FCY-base(i))
    if fin: cy=FCY
    zoom=0
    if k>=0:
        lx,ly=b[r['last']][:2] if k<50 else r['frames'][r['lastf']+49+HOLD[i]]['b'][r['last']][:2]
        zoom=eas(0,16,k)*(1-eas(60,86,k)); z=Z0+zoom*.55
        if 46<=k<66: shake=16*(1-(k-46)/20)
    for q in PUNCH:
        if 0<=g-q[0]<9: shake=max(shake,9*(1-(g-q[0])/9))
    for q in BOOM:
        if 0<=g-q[0]<16 and q[4] in('bomb','fire','belly'): shake=max(shake,(8 if q[4]=='fire' else 20)*(1-(g-q[0])/16))
    if not fin and i==0 and g<24: z=Z0+.12*(1-ease(g/24))
    # screen y of the world origin line keeps focus point fixed, drifting to centre
    c.save(); c.clear(C(*[int(v*.4) for v in BG[i%8]]))
    if shake: c.translate(shake*math.sin(g*2.3),shake*math.cos(g*3.1))
    if zoom>0:
        sx=Z0*lx+(1-Z0)*540; sy=(ly-cy)*Z0; tx=sx+(540-sx)*zoom*.8; ty=sy+(960-sy)*zoom*.8
        c.translate(tx,ty); c.scale(z,z); c.translate(-lx,-ly)
    else: c.translate(540,0); c.scale(z,z); c.translate(-540,-cy)
    vis=range(max(0,i-1),min(NR+1,i+3))
    for j in vis:
        if j not in PIC: PIC[j]=room_pic(j)
        im,S=PIC[j]; c.drawImageRect(im,skia.Rect.MakeXYWH(0,top(j),im.width()/S,im.height()/S),skia.SamplingOptions(skia.FilterMode.kLinear))
    if i==0: c.drawRect(skia.Rect.MakeLTRB(-60,-1200,1140,0),P(shade(BG[0],.5)))
    for g0,side,cy_,p,j in CRACK:
        if g>=g0 and i-1<=j<=i: FXL.crack(c,side,cy_,p,g0,XL,XR)
    for g0,x,y,R_,kd,vic,j in BOOM:
        if g>=g0 and kd not in(('puff','belly','fire') if NY else ('puff','belly')) and i-1<=j<=i: FXL.scorch(c,x,min(y,floor_y(j)-30),R_*.42 if kd=='bomb' else 62 if kd=='fire' else 46,g0)
    if FX and RAGE[i]>0 and not fin: FXL.embers(c,skia.Rect.MakeLTRB(XL,top(i),XR,floor_y(i)),RAGE[i],t)
    for j in range(max(0,i-1),min(NR,i+3)): floor(c,j,fr if j==i else (rooms[j]['frames'][-1] if j<i else None),k if j==i else (99 if j<i else -1),g)
    for j in range(max(0,i-1),min(NR,i+3)):
        if TWO[j]: FXL.signs(c,TWO[j],floor_y(j),g-shown(j),t)
    # Munch
    rest=(540,top(i)+118,.80); m=.08+.05*math.sin(t*5); front=False; chew=0; look=(0,.8); mx,my,ms=rest
    MU=None if fin else fr.get('mu'); cheek=0; sucking=0
    if MU and ep.get('hungry') and ep['hungry'][i]: rest=(540,MU[0] if k<0 else r['frames'][r['lastf']]['mu'][0],.80); mx,my,ms=rest
    if fin:
        a=eas(70,110,f); mx,my,ms=540,FLOOR-1750+a*1000,.95; m=.08
        if f>=BURP-34: m=.1+.15*abs(math.sin(f*.5)); chew=math.sin(f*.8)
        if f>=BURP-3: m=1-.95*eas(BURP+38,BURP+52,f); chew=0
        my+=300*0
    elif k>=0:
        w=[n for n in b if n==r['last']][0] if k<50 else None
        a=eas(20,45,k); mx=540+(lx-540)*a; my=rest[1]+(ly-rest[1])*a; ms=.8-.1*a; front=k>=18
        m=(eas(16,34,k)*.95+.05) if k<45 else (max(.0,1-(k-44)/3) if k<48 else .06)
        if k>=48: chew=math.sin((k-48)*.55)*(1-eas(80,90,k)); m=.05+.12*max(0,chew)
        if sv and k>=46:   # jaws jam on the shield, then he is thrown back, dazed
            m=.42 if k<51 else .16+.10*math.sin(k*.6); chew=0; my-=(300*eas(50,60,k)*(1-eas(84,128,k))); mx+=(9*math.sin(k*2.6) if k<56 else 26*math.sin(k*.22)); look=(.6*math.cos(k*.4),.6*math.sin(k*.4)) if k>52 else look
        if k>=84:
            a2=eas(84,128,k); tgt=(540,top(i+1)+118) if i<NR-1 else (540,FLOOR-1750); mx+=(tgt[0]-mx)*a2; my+=(tgt[1]-my)*a2; ms+=.1*a2
        dx,dy=lx-mx,ly-my; d=math.hypot(dx,dy)+1; look=(dx/d*.8,min(.9,dy/d+.2))
    else:
        rem=[v for n,v in b.items() if not v[5]]
        if rem: v=min(rem,key=lambda v:v[1]); dx,dy=v[0]-mx,v[1]-my; d=math.hypot(dx,dy)+1; look=(dx/d*.8,dy/d*.8)
        if (ep.get('hungry') or [None])[0] and i==0 and g<100: m=.35+.3*math.sin(g*.2)*(g<56)+.6*eas(54,66,g) if g<91 else .04
        elif i==0 and g<80: m=.55+.45*math.sin(g*.23)
        if MU and f>r['open'] and ep.get('hungry') and ep['hungry'][i]:
            sucking=MU[1]; m=max(m,sucking*(.86+.07*math.sin(g*.9))); mx+=5*sucking*math.sin(g*1.7)
            gd=f-MU[3]
            if 0<=gd<42: m=.05+.04*math.sin(g*1.1); cheek=.5+3.2*eas(10,42,gd)+.5*math.sin(g*1.3); chew=.6*math.sin(g*1.5); look=(0,.9*math.sin(g*.5))
            elif 42<=gd<175: m=.9*(1-eas(10,40,gd-42))+.12; look=(.5*math.cos(g*.25),.5*math.sin(g*.25))
            for g0,x,y,n in SNAPS:
                if 0<=g-g0<12: m=.04; my+=16*math.sin((g-g0)/12*math.pi)
        for g0,vx,vy in SPITS:   # opens wide, spits, shuts
            if -14<=g-g0<16: m=max(m,eas(-14,-3,g-g0)*(1-eas(4,16,g-g0))*.95); my-=10*math.sin(max(0,min(1,(g-g0+2)/10))*math.pi)
    def mu():
        munch(c,mx,my,ms,m,look,t,(g%170)<6 and not cheek,chew,1 if (fin and BURP-34<=f<BURP) else cheek)
        if NY: FXL.santa(c,mx,my,ms*(1-chew*.06),m,t)
        for g0 in BELLY:
            if 0<=g-g0<175 and not fin: FXL.sooty(c,mx,my,ms,1-eas(120,175,g-g0),g-g0,m)
    if not front and not fin: mu()
    if sucking>.05: FXL.wind(c,mx,my,sucking,g,XL,XR,floor_y(i))
    if i>0: dyn(c,i-1,dict(rooms[i-1]['frames'][-1],ck=rooms[i-1]['frames'][-1]['ck']+f/60),None,999); gate(c,i-1,1)
    if not fin:
        dyn(c,i,fr,r,f); 
        for j in(i+1,i+2):
            if j<NR: dyn(c,j,None,None,0)
        gate(c,i,(f-r['open'])/12 if f>=r['open'] else 0)
        gate(c,i+1,0)
        if i+2<=NR: gate(c,i+2,0)
    else: mu(); gate(c,NR,0)
    left=[n for n,v in b.items() if not v[5]] if not fin else []
    if not fin:
        for q,(x,y,s_,tl) in enumerate(fr.get('bomb',[])): FXL.bomb(c,x,y,BR,s_ if k<0 else min(s_*2,2) if s_==2 else 0,tl,t,q)
        for j in(i+1,i+2):
            if j<NR:
                for q,(x,y,s_,tl) in enumerate(rooms[j]['frames'][0].get('bomb',[])): FXL.bomb(c,x,y,BR,0,0,t,q)
        for q,x,y,vx,vy in fr.get('fb',[]): (FXL.snowball if NY else FXL.fireball)(c,x,y,FR,vx,vy,t,q)
    if i>0:
        for q,(x,y,s_,tl) in enumerate(rooms[i-1]['frames'][-1].get('bomb',[])): FXL.bomb(c,x,y,BR,2 if s_==2 else 0,0,t,q)
    if FX:
        for n,v in b.items():
            sp=math.hypot(v[3],v[4])
            if sp>(420 if n=='zip' else 620) and not(k>=0 and not fin and n==r['last']) and not(0<=k<50): FXL.trail(c,n,track(n,g,13 if n=='zip' else 10),CH[n][0],g)
    if FX:
        for d in range(13):
            for x,y,p,n in SPARK.get(g-d,[]):
                if not(0<=k<60): FXL.spark(c,x,y,d,p,C(*COL[n]),g-d)
        for g0,x,y,R_,kd,vic,j in BOOM:
            if kd=='touch' and 0<=g-g0<=34 and not(20<=k<60): FXL.boom(c,x,y,R_,kd,g-g0,g0)
        if 'blaze' in b and not(not fin and k>=46 and r['last']=='blaze') and RAGE[i]: v=b['blaze']; FXL.flame(c,v[0],v[1],CH['blaze'][0],v[3],v[4],RAGE[i]*(1+.35*(HURT[g]['blaze']>0)),t)
    for n,v in b.items():
        if not fin and n==r['last'] and k>=46: continue
        safe=v[5]; sp=math.hypot(v[3],v[4]); mood='calm'
        if fin: mood='happy' if n==win else('hurt' if any(p==n and f-pf<45 for pf,p in POPS) else 'calm')
        elif safe: mood='happy' if k<20 or k>60 else 'scared'
        elif f>=r['open'] and len(left)<=2: mood='scared'
        elif f<r['open'] and i==0 and f>40: mood='calm'
        if HURT[g][n] and not(k>=0 and n==r['last']): mood='hurt'
        lk=(max(-.8,min(.8,v[3]/500)),max(-.8,min(.8,v[4]/500))) if sp>90 else (0,-.7 if(not fin and f<r['open']) else .1)
        if fin and n!=win: lk=(0,-.6)
        if mood=='scared': d=math.hypot(mx-v[0],my-v[1])+1; lk=((mx-v[0])/d*.8,(my-v[1])/d*.8)
        if sv and n==r['last']: mood='scared' if k<56 else 'happy'
        if sv and n==r['last'] and k>=20: VFX.shield(c,v[0],v[1],CH[n][0],k,t,back=True)
        s,a=SQ[g][n]; ball(c,n,v[0],v[1],CH[n][0],v[2],TILT[g][n],s if s>.04 else 0,a,mood,lk,t,(g+ORDER.index(n)*37)%190<6)
        if NY and n not in('sprout','blaze','duchess'): FXL.party(c,v[0],v[1],CH[n][0],TILT[g][n],C(*COL[{'splash':'zip','boulder':'patch','zip':'duchess','boo':'blaze','patch':'splash'}[n]]),t+ORDER.index(n))
        for g0 in SOOT.get(n,[]):
            if 0<=g-g0<110: FXL.soot(c,v[0],v[1],CH[n][0],v[2],1-eas(70,110,g-g0),g0)
    if sv and 20<=k<46: v=b[r['last']]; VFX.shield(c,v[0],v[1],CH[r['last']][0],k,t)
    for j in range(max(0,i-1),min(NR,i+3)):
        if TWO[j]:
            pg=[g-q[0] for q in PUNCH if q[2]==j and 0<=g-q[0]<26]; FXL.glove(c,TWO[j]['fake'],floor_y(j),pg[-1] if pg else None)
            for x_ in TWO[j].values(): FXL.curtain(c,x_,floor_y(j),HOLE,shade(BG[j%8],.42),t)
            for d_ in pg:
                if d_<20 and not(0<=k<60): FXL.pow_(c,TWO[j]['fake'],floor_y(j)-150,d_)
    if FX:
        if not fin and ep['fx'].get('dark')==i:
            o=r['open']; a=0 if f<o+24 else (.25 if o+34<=f<o+46 else 1)
            if k>=0: a*=1-eas(4,18,k)
            HL=[(v[0],v[1],190 if not v[5] else 150,1) for v in b.values()]+[(mx-74,my-150,105,.95),(mx+74,my-150,105,.95),*([(fr['hole'][0],floor_y(i)+90,220,1)] if fr['hole'] else [(x_,floor_y(i)-150,150,1) for x_ in (TWO[i] or {}).values()])]+[(o_['x'],o_['y']+gate_y(i),o_['r']*2.1,.75) for o_ in room(i)[0] if o_['t']=='bumper']
            FXL.lights(c,skia.Rect.MakeLTRB(-60,top(i)-400,1140,floor_y(i)+600),HL,a)
        for g0,x,y,R_,kd,vic,j in BOOM:
            if 0<=g-g0<=34 and not(20<=k<60) and kd!='touch':
                if NY and kd in('fire','puff'): FXL.snowpuff(c,x,y,R_,g-g0,g0)
                else: FXL.boom(c,x,y,R_,kd,g-g0,g0)
            if NY and kd=='bomb' and 0<=g-g0<50 and not(20<=k<60):
                for q_ in range(3): FXL.firework(c,x+(0,-190,190)[q_],y-(40,-60,120)[q_],g-g0+20-4*q_,C(*COL[('zip','blaze','splash','sprout','duchess')[(g0+q_)%5]]),g0+q_)
        if not fin and i==NR-1 and 0<=k<16 and win=='zip' and win in b:
            w=b[win]; rg=random.Random(g//2)
            for q in range(5): a=rg.uniform(0,6.28); FXL.bolt(c,w[0]+math.cos(a)*50,w[1]+math.sin(a)*50,w[0]+math.cos(a)*230,w[1]+math.sin(a)*230,rg,7,int(255*(1-k/16)))
        if 46<=k<62: u=(k-46)/16; c.drawCircle(lx,ly,120+620*u,P(0xffffffff,18*(1-u)+2,a=int(170*(1-u)**2)))
    if front: mu()
    if sv and k>=46:
        n=r['last']; v=b[n]; VFX.shield(c,v[0],v[1],CH[n][0],k,t,back=True); ball(c,n,v[0],v[1],CH[n][0],v[2],TILT[g][n],0,0,'scared' if k<56 else 'happy',(0,-.6),t); VFX.shield(c,v[0],v[1],CH[n][0],k,t); VFX.teeth(c,lx,ly,k-46)
        if 52<=k<112: VFX.dizzy(c,mx,my-300*ms,ms,t,min(1,(k-52)/6)*(1-eas(100,112,k)))
    for g0,x,y,n in SNAPS:
        if 0<=g-g0<22 and not(0<=k<60): FXL.snap(c,540,y-40 if n else y+10,g-g0,bool(n))
    if k>=46 and k<100:
        rg=random.Random(i); u=(k-46)/60
        for q in range(18):
            a=rg.uniform(-3.0,-.1); v=rg.uniform(300,900); x=lx+math.cos(a)*v*u; y=ly+math.sin(a)*v*u+1500*u*u; sz=rg.uniform(12,24); c.save(); c.translate(x,y); c.rotate(f*9+q*40); st5=path(*[((sz if h%2==0 else sz*.45)*math.sin(h*math.pi/5),-(sz if h%2==0 else sz*.45)*math.cos(h*math.pi/5)) for h in range(10)]); c.drawPath(st5,P([C(255,226,70),0xffffffff,C(*COL[r['last']]) if r['last']!='blaze' else C(255,160,40)][q%3])); c.drawPath(st5,P(OUT,3.5)); c.restore() 
    # labels
    if not fin and i==0 and f<r['open']+8:
        for n,v in b.items(): text(c,n.upper(),v[0],gate_y(0)+62,25,0xffffffff,8)
    if not fin:
        for ff,n in r['exits']:
            d=f-ff
            if 0<=d<34 and k<14: v=b[n]; text(c,'FIRST!' if n==ep.get('fav') and n==r['exits'][0][1] else 'SAFE!',v[0]+(130 if v[0]<800 else -130),v[1]+14-d*.4,44,C(255,226,70) if n==ep.get('fav') and n==r['exits'][0][1] else C(120,240,120),12,a=int(255*(1-max(0,d-20)/14)))
        if k<0 and f>r['open'] and len(left)==2:
            for n in left: text(c,n.upper()+(f" {VFX.pct(r['odds'],n)}%" if VO and i==NR-1 else ''),b[n][0],b[n][1]-CH[n][0]-(44 if n in('sprout','blaze','duchess') else 18),34,0xffffffff,10)
        for s in ep['say']:
            if s['room']==i and s['t']*60<=f<(s['t']+s['d'])*60 and s['who'] in b and not(k>=40 and s['who']==r['last']): v=b[s['who']]; bubble(c,s['text'],v[0],v[1]-CH[s['who']][0]-(34 if s['who'] in('sprout','blaze','duchess') else 0),f-s['t']*60)
    else:
        for s in ep['say']:
            if s['room']==NR and s['t']*60<=f<(s['t']+s['d'])*60 and s['who'] in b: v=b[s['who']]; bubble(c,s['text'],v[0],v[1]-90,f-s['t']*60)
    c.restore()
    if FX:
        if not fin and len(left)==2 and k<0 and f>r['open']: FXL.vignette(c,.30+.16*math.sin(f*.21)**2)
        if 0<=k<50: FXL.vignette(c,.5*eas(0,10,k)*(1-eas(40,50,k)))
        if 46<=k<51: c.drawRect(skia.Rect.MakeWH(1080,1920),P(0xffffffff,a=int(120*(1-(k-46)/5))))
        if fin and not NY:
            for q,(x,y,d) in enumerate(((250,520,4),(830,430,24),(520,300,52),(260,420,250),(830,380,275),(180,300,310),(880,300,335))): FXL.firework(c,x,y,f-d,C(*COL[('zip','splash','duchess','blaze','sprout','patch','zip')[q]]),q)
    if NY: FXL.snowfall(c,g,.0 if fin else 1)
    hud(c,g,dead_at(g)) if not (fin and f>BURP+70) else None
    if VO:
        if not fin: VFX.risk(c,r['odds'],r['last'],f,k,i,ORDER)
        elif f<=BURP+70: VFX.risk(c,{},None,0,-1,9,ORDER)
    if VO and not fin and k>=0: VFX.roll(c,r['last'],kr,k,HOLD[i],i,sv,ep['share'],ep['stop'][i],ball)
    if not fin:
        if i==0: 
            if (ep.get('hungry') or [None])[0]:   # he inhales the title itself
                e=max(0,min(1,(g-66)/24))**2; my_=(my-cy)*z
                if e<1:
                    for q_,(tx,ty,k_,co) in enumerate(((ep['hook'][0],820,g+9,C(255,226,70)),(ep['hook'][1],950,g-14,0xffffffff))): c.save(); c.translate(540,ty+(my_-ty)*e); c.rotate(e*(35 if q_ else -50)); c.scale(1-.93*e,1-.93*e+.5*e*(1-e)); c.translate(-540,-ty); big(c,tx,ty,120,k_,co); c.restore()
            elif VO:
                big(c,ep['hook'][0],820,120,g+9,C(255,226,70),74); big(c,ep['hook'][1],950,120,g-10,0xffffffff,50)
                big(c,'PICK YOUR BALL',820,116,g-70,C(255,226,70),r['open']-72)
                for q_ in range(3): big(c,str(3-q_),1000,190,g-72-q_*24,(0xffffffff,C(255,226,70),C(255,110,110))[q_],18)
            else: big(c,ep['hook'][0],820,120,g+9,C(255,226,70),84); big(c,ep['hook'][1],950,120,g-14,0xffffffff,84)
        elif f<(58 if FX else 48):
            big(c,f"{len(b)} LEFT" if i<NR-1 else 'FINAL 2',760,130,f+2,C(255,226,70),46 if FX else 36)
            if ep.get('twist') and ep['twist'][i]: big(c,ep['twist'][i],890,92,f-6,0xffffffff,44)
        if 4<=k<44: big(c,r['last'].upper()+'!',560,150,(k if k<HS else HS if kr<HS+HOLD[i] else k)-4,0xffffffff,36)
        if sv and k>=52: big(c,'SHIELD SAVED '+r['last'].upper()+'!',1470,104,k-52,C(130,255,150),64); big(c,ep['savequip'],1565,62,k-60,0xffffffff,57)
        if 52<=k and not sv: big(c,r['last'].upper()+' IS OUT',1470,104,k-52,C(255,110,110),64); big(c,ep['quip'][r['last']],1565,62,k-60,0xffffffff,57)
    else:
        rg=random.Random(3)
        for q in range(90):
            x=rg.uniform(0,1080); v=rg.uniform(340,700); y=-60-rg.uniform(0,900)+v*f/60; c.save(); c.translate(x+30*math.sin(f*.06+q),y); c.rotate(f*rg.uniform(3,9)); c.drawRect(skia.Rect.MakeXYWH(-9,-14,18,28),P(C(*COL[ORDER[q%8]]))); c.restore()
        big(c,win.upper()+' WINS!',1575,128,f-4,C(255,226,70),BURP-30)
        if NY:
            for q in range(3): big(c,str(3-q),780,330,f-6-34*q,(0xffffffff,C(255,226,70),C(255,110,110))[q],24)
            big(c,'HAPPY NEW YEAR!',1700,118,f-BURP+30,C(255,226,70))
            for q in range(16): FXL.firework(c,(200,860,540,320,760,140,940,480)[q%8],(420,300,250,640,560,250,480,380)[q%8],f-86-q*21,C(*COL[('zip','splash','duchess','blaze','sprout','patch')[q%6]]),q+20)

        if f>=BURP: big(c,'BUUURP!',1120,170,f-BURP,C(170,240,120),46)
        q=back((f-BURP-72)/14)
        if VO: q=0; VFX.card(c,back((f-BURP-72)/14),f-BURP-72,ball,t,ep['card'],ORDER)
        if NY: q=0; FXL.nycard(c,back((f-BURP-72)/14),f,win,ball,t,ep['card'])
        if q>0:
            c.save(); c.translate(540,620); c.scale(q,q); R=skia.Rect.MakeXYWH(-430,-500,860,1010); c.drawRoundRect(R,46,46,P(C(48,34,72))); c.drawRoundRect(R,46,46,P(C(255,226,70),9))
            text(c,ep['table'],0,-420,62,C(255,226,70))
            for j,(n,p,g_) in enumerate(ep['standings'] or [(n,PTS[j],PTS[j]) for j,n in enumerate(rank)]):
                y=-335+j*92
                if j%2==0: c.drawRoundRect(skia.Rect.MakeXYWH(-405,y-44,810,88),20,20,P(0xffffffff,a=22))
                text(c,str(j+1),-365,y+18,50,0xffffffff); ball(c,n,-270,y+6,30,mood='happy' if j==0 else 'calm',t=t); text(c,n.upper(),-215,y+18,52,0xffffffff,align=0); text(c,f'+{g_}',210,y+16,40,C(150,240,140)); text(c,str(p),370,y+20,58,C(255,226,70),align=1)
            text(c,ep['cta'],0,455,50,0xffffffff); c.restore()
        if ep.get('last'): big(c,ep['last'][0].upper()+': “'+ep['last'][1]+'”',1540 if NY else 1610,84,f-BURP-118,shade(COL[ep['last'][0]],1.1))
def work(a,b,fn):
    s=skia.Surface(VW,VH); c=s.getCanvas()
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-threads','1',fn],stdin=subprocess.PIPE)
    for g in range(a,b): draw(c,g); p.stdin.write(s.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    print('frames',NF,NF/60)
    if len(sys.argv)>4:
        s=skia.Surface(VW,VH); c=s.getCanvas(); th=[]
        fs=[int(float(x)*60) for x in sys.argv[4].split(',')]; sh=skia.Surface(360*min(6,len(fs)),640*((len(fs)+5)//6)); d=sh.getCanvas()
        for q,g in enumerate(fs): draw(c,g); d.drawImageRect(s.makeImageSnapshot(),skia.Rect.MakeXYWH(q%6*360,q//6*640,360,640),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear))
        sh.makeImageSnapshot().save(outp,skia.kJPEG,88); sys.exit()
    K=[NF*k//8 for k in range(9)]; ps=[]
    for grp in(range(0,4),range(4,8)):
        ps=[Process(target=work,args=(K[k],K[k+1],f'/tmp/seg{k}.mp4')) for k in grp]; [p.start() for p in ps]; [p.join() for p in ps]
    open('/tmp/segs.txt','w').write(''.join(f"file '/tmp/seg{k}.mp4'\n" for k in range(8)))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','/tmp/segs.txt','-c','copy',outp],check=True)
