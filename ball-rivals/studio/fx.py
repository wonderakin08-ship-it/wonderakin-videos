"""Extra effects, switched on by the script's "fx": trails, sparks, cracks, the walking exit, lights out, fireworks."""
from art import *
import random
GR=C(60,190,96)
def hatch(c,x,v,busy,mode,y,shut,col,XL,XR,HOLE,t,look,z=0,sign=1):
    """sliding floor with a gap at x and the EXIT sign hanging under it"""
    e=HOLE/2
    # sign, behind the falling balls
    sw=math.sin(t*(22 if busy and mode!='sine' else 4))*(5 if busy else 2)-max(-14,min(14,v*.016))
    c.save(); c.translate(x,y+4); c.rotate(sw); c.scale(max(.001,sign),max(.001,sign))
    for q in(-1,1): c.drawLine(q*62,0,q*62,62,P(OUT,9)); c.drawLine(q*62,0,q*62,62,P(C(200,200,214),4))
    b=skia.Rect.MakeXYWH(-104,58,208,86); c.drawRoundRect(b,20,20,P(GR)); c.drawRoundRect(b,20,20,P(OUT,8)); c.drawRoundRect(skia.Rect.MakeXYWH(-94,66,188,10),5,5,P(0xffffffff,a=90)); text(c,'EXIT',0,122,56,0xffffffff,9)
    tired=mode=='dodge' and not busy and not shut
    for q in(-1,1):
        if shut: c.drawPath(path((q*30-15,52),(q*30,34,q*30+15,52),close=False),P(OUT,7))
        else:
            eye(c,q*30,42,23,27 if not tired else 24,look[0],look[1],8 if not busy or mode=='sine' else 6)
            if tired:
                c.save(); c.clipRect(skia.Rect.MakeXYWH(q*30-26,12,52,27)); c.drawOval(skia.Rect.MakeXYWH(q*30-23,18,46,48),P(shade((60,190,96),.8))); c.restore(); c.drawLine(q*30-22,39,q*30+22,39,P(OUT,4))
    if tired:
        for k in range(2): u=(t*1.6+k*.5)%1; c.drawOval(skia.Rect.MakeXYWH(74+u*26,20-20*u+60*u*u,12,17),P(C(140,215,255),a=int(255*(1-u))))
    c.restore()
    c.save(); c.clipRect(skia.Rect.MakeLTRB(XL,y-30,XR,y+90))
    sl=e*(1-shut)
    for q in(-1,1):
        r=skia.Rect.MakeLTRB(XL-1200,y-14,x-sl,y+20) if q<0 else skia.Rect.MakeLTRB(x+sl,y-14,XR+1200,y+20)
        c.drawRect(r,P(col)); c.save(); c.clipRect(r)
        x0=x-sl if q<0 else x+sl
        for k in range(0,16): u=x0+q*(30+k*80); c.drawPath(path((u,y-14),(u+q*26,y+3),(u,y+20),close=False),P(0xffffffff,7,a=70))
        c.restore(); c.drawRect(r,P(OUT,6)); c.drawRoundRect(skia.Rect.MakeXYWH(x0-(16 if q<0 else 0),y-18,16,72 if shut<.5 else 42),6,6,P(C(255,214,60))); c.drawRoundRect(skia.Rect.MakeXYWH(x0-(16 if q<0 else 0),y-18,16,72 if shut<.5 else 42),6,6,P(OUT,4))
    c.restore()
def bolt(c,x0,y0,x1,y1,rg,w=9,a=255,col=None):
    n=7; d=math.hypot(x1-x0,y1-y0); px,py=-(y1-y0)/d,(x1-x0)/d; pts=[(x0,y0)]
    for k in range(1,n): u=k/n; j=rg.uniform(-.09,.09)*d; pts.append((x0+(x1-x0)*u+px*j,y0+(y1-y0)*u+py*j))
    p=path(*pts,(x1,y1),close=False); c.drawPath(p,P(OUT,w+8,a=a)); c.drawPath(p,P(col or C(255,226,70),w,a=a)); c.drawPath(p,P(0xffffffff,w*.4,a=a))
def trail(c,n,pts,r,g):
    """pts newest first"""
    if len(pts)<3: return
    col=C(*COL[n]) if n!='boo' else C(170,200,255); m=len(pts)
    if n=='zip':
        rg=random.Random(g//3); q=[(x+rg.uniform(-16,16)*(k>0),y+rg.uniform(-16,16)*(k>0)) for k,(x,y) in enumerate(pts[::2])]
        p=path(*q,close=False); c.drawPath(p,P(C(255,150,20),20,a=120)); c.drawPath(p,P(C(255,235,90),11)); c.drawPath(p,P(0xffffffff,4)); return
    L=[];R=[]
    for k in range(m):
        a,b=pts[max(0,k-1)],pts[min(m-1,k+1)]; d=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; w=r*.8*(1-k/(m-1)); L.append((pts[k][0]-(b[1]-a[1])/d*w,pts[k][1]+(b[0]-a[0])/d*w)); R.append((pts[k][0]+(b[1]-a[1])/d*w,pts[k][1]-(b[0]-a[0])/d*w))
    c.drawPath(path(*(L+R[::-1])),P(col,a=105)); c.drawPath(path(*[((l[0]+q[0]*.4)/1.4,(l[1]+q[1]*.4)/1.4) for l,q in zip(L,R)],*[((q[0]+l[0]*.4)/1.4,(q[1]+l[1]*.4)/1.4) for l,q in zip(L,R)][::-1]),P(0xffffffff,a=70))
def spark(c,x,y,d,p,col,seed):
    u=d/13; rg=random.Random(seed); s=.75+.4*p
    c.drawCircle(x,y,(26+70*u)*s,P(0xffffffff,8*(1-u)+1,a=int(210*(1-u))))
    for k in range(8):
        a=k*math.pi/4+rg.uniform(-.25,.25); r0=(62+62*u)*s; r1=r0+(34*(1-u)+4)*s; q=(x+math.cos(a)*r0,y+math.sin(a)*r0,x+math.cos(a)*r1,y+math.sin(a)*r1); c.drawLine(*q,P(OUT,13*(1-u)+2)); c.drawLine(*q,P(col if k%2 else 0xffffffff,8*(1-u)+1))
def crack(c,side,y,p,seed,XL,XR):
    rg=random.Random(seed); x=XL if side<0 else XR
    for b in range(4+int(p*3)):
        a=rg.uniform(-1.2,1.2); L=rg.uniform(24,56)*(.7+.6*p); q=[(x,y)]
        for k in range(1,4): q.append((x+side*math.cos(a)*L*k/3+rg.uniform(-5,5),y+math.sin(a)*L*k/3+rg.uniform(-7,7)))
        c.drawPath(path(*q,close=False),P(OUT,5)); 
    c.drawPath(path((x,y-13),(x+side*13,y-3),(x+side*9,y+9),(x,y+14)),P(OUT))
def lights(c,rect,holes,a):
    """darkness with soft holes of light"""
    if a<=0: return
    c.saveLayer(rect,None); c.drawRect(rect,P(C(10,6,30),a=int(238*a)))
    for x,y,r,k in holes:
        c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kDstOut,Shader=skia.GradientShader.MakeRadial((x,y),r,[skia.ColorSetARGB(int(255*k),0,0,0),skia.ColorSetARGB(int(235*k),0,0,0),skia.ColorSetARGB(0,0,0,0)],[0,.5,1])))
    c.restore()
def vignette(c,a,col=(200,10,40)):
    if a<=0: return
    c.drawRect(skia.Rect.MakeWH(1080,1920),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((540,960),1180,[skia.ColorSetARGB(0,*col),skia.ColorSetARGB(0,*col),skia.ColorSetARGB(int(255*a),*col)],[0,.55,1])))
def firework(c,x,y,d,col,seed):
    """rocket for 22 frames, burst for 50"""
    if d<0 or d>72: return
    if d<22: u=d/22; yy=1500+(y-1500)*(1-(1-u)**2); c.drawLine(x,yy,x,yy+70*(1-u)+14,P(C(255,240,190),9)); return
    u=(d-22)/50; rg=random.Random(seed); R=300*(1-(1-u)**3)
    for ring,n in((1,18),(.6,12)):
        for k in range(n):
            a=k*2*math.pi/n+rg.uniform(-.05,.05); px,py=x+math.cos(a)*R*ring,y+math.sin(a)*R*ring+130*u*u; s=(17 if ring==1 else 13)*(1-u)**.7
            c.drawLine(px-math.cos(a)*36*(1-u),py-math.sin(a)*36*(1-u),px,py,P(col,s*.7+.5)); c.drawCircle(px,py,s*.8,P(0xffffffff if k%2 else col))

def flame(c,x,y,r,vx,vy,p,t,seed=0):
    """fire around a ball, streaming against its motion; p 0..1.6 = how angry"""
    if p<=0: return
    sp=math.hypot(vx,vy); u=min(1,sp/900); ax,ay=(-vx/sp*u,-vy/sp*u-(1-u)) if sp>1 else (0,-1); d=math.hypot(ax,ay) or 1; ax/=d; ay/=d; px,py=-ay,ax
    for lay,(col,w,h) in enumerate(((OUT,1.28,1.0),(C(232,60,30),1.2,.95),(C(255,150,30),1.02,.72),(C(255,228,90),.82,.46))):
        L=[]; n=7; H=r*(1.1+1.15*p+.8*u*p)*h
        for k in range(n*2+1):
            a=-1+k/n; tip=k%2; wob=math.sin(t*13+k*2.1+seed)*.16+math.sin(t*21+k*3.7+seed)*.09
            q=(1-abs(a)**1.6)*(1.0 if tip else .52)*(1+wob); L.append((x+px*a*r*w*(1-.25*max(0,q-.6))+ax*(H*q+r*.25),y+py*a*r*w*(1-.25*max(0,q-.6))+ay*(H*q+r*.25)))
        B=[(x-ax*r*w*math.cos(b)+px*r*w*math.sin(b),y-ay*r*w*math.cos(b)+py*r*w*math.sin(b)) for b in(1.3,.7,0,-.7,-1.3)]
        c.drawPath(path(*L,*B),P(col)); 
        if lay==0: c.drawPath(path(*L,*B),P(OUT,7))
def embers(c,rect,p,t,n=26):
    rg=random.Random(4)
    for k in range(int(n*p)):
        v=rg.uniform(90,230); x=rg.uniform(rect.left(),rect.right())+30*math.sin(t*rg.uniform(1,3)+k); H=rect.height(); y=rect.bottom()-(rg.uniform(0,H)+v*t)%H; q=.5+.5*math.sin(t*6+k); c.drawCircle(x,y,rg.uniform(4,9),P(C(255,int(120+100*q),40),a=150))
def bomb(c,x,y,r,s,left,t,seed=0):
    """s 0 waiting, 1 lit"""
    if s==2: return
    c.drawRoundRect(skia.Rect.MakeXYWH(x-r-20,y-13,2*r+40,26),10,10,P(C(150,150,170))); c.drawRoundRect(skia.Rect.MakeXYWH(x-r-20,y-13,2*r+40,26),10,10,P(OUT,5))
    for q in(-1,1): c.drawCircle(x+q*(r+9),y,4,P(OUT))
    k=1+(.16*(1-left/.32)+.05*math.sin(t*60) if s else .02*math.sin(t*5+seed)); c.save(); c.translate(x,y); c.scale(k,k)
    c.drawPath(path((-10,-r+2),(-4,-r-14,10,-r-26,24,-r-22),close=False),P(OUT,13)); c.drawPath(path((-10,-r+2),(-4,-r-14,10,-r-26,24,-r-22),close=False),P(C(222,190,130),6)); c.drawRoundRect(skia.Rect.MakeXYWH(-18,-r-8,24,16),4,4,P(C(90,90,112))); c.drawRoundRect(skia.Rect.MakeXYWH(-18,-r-8,24,16),4,4,P(OUT,5))
    hot=s and int(left*30)%3!=0; c.drawCircle(0,0,r,P(C(238,60,50) if hot else C(58,52,80))); c.drawCircle(0,0,r,P(OUT,7)); c.drawOval(skia.Rect.MakeXYWH(-r*.62,-r*.68,r*.5,r*.34),P(0xffffffff,a=120))
    for q in(-1,1): c.drawCircle(q*14,4,9 if not s else 12,P(0xffffffff)); c.drawCircle(q*14,5,4.5,P(OUT)); c.drawLine(q*26,-13,q*7,-5,P(0xffffffff if not hot else OUT,5))
    c.drawPath(path((-9,24),(0,17,9,24),close=False),P(0xffffffff,4.5))
    z=9+4*math.sin(t*31+seed); z*=1.9 if s else 1
    for a in range(6): b=a*math.pi/3+t*9; c.drawLine(24,-r-22,24+math.cos(b)*z*1.6,-r-22+math.sin(b)*z*1.6,P(C(255,170,40),5))
    c.drawCircle(24,-r-22,z*.6,P(C(255,240,150))); c.restore()
def star(x,y,R,r,n,rot,rg):
    return path(*[(x+math.cos(rot+k*math.pi/n)*(R*rg.uniform(.82,1.12) if k%2 else r),y+math.sin(rot+k*math.pi/n)*(R*rg.uniform(.82,1.12) if k%2 else r)) for k in range(2*n)])
def boom(c,x,y,R,kind,d,seed,word=True):
    """d frames since the bang"""
    if d>34: return
    big=kind in('bomb','belly'); rg=random.Random(seed); u=d/34; g=1-(1-min(1,d/7))**3; f=max(0,1-max(0,d-7)/11)
    c.drawCircle(x,y,R*(.35+.95*(1-(1-u)**3)),P(0xffffffff,(20 if big else 11)*(1-u)**2+.5,a=int(230*(1-u))))
    if f>0:
        K=R*(.72 if big else .66)*g*(.5+.5*f)+1; rot=rg.uniform(0,1)
        for col,w in((OUT,1.09),(C(235,60,35),1.0),(C(255,160,35),.76),(C(255,236,120),.5),(0xffffffff,.26)): c.drawPath(star(x,y,K*w,K*w*.6,11,rot,random.Random(seed)),P(col))
    for k in range(16 if big else 9):   # debris on ballistic arcs
        a=rg.uniform(0,6.28); v=rg.uniform(.7,1.9)*R; s=(rg.uniform(9,20) if big else rg.uniform(6,12))*(1-u); px,py=x+math.cos(a)*v*(u*1.5),y+math.sin(a)*v*(u*1.5)+520*u*u; c.save(); c.translate(px,py); c.rotate(d*17+k*40); c.drawRect(skia.Rect.MakeXYWH(-s/2,-s/2,s,s),P(C(255,190,50) if k%2 else C(58,52,80))); c.drawRect(skia.Rect.MakeXYWH(-s/2,-s/2,s,s),P(OUT,3)); c.restore()
    if big and word and d<30:
        q=min(1,d/5)*(1+.25*max(0,1-abs(d-5)/4)); a=1 if d<22 else 1-(d-22)/8; X=max(215,min(865,x)); c.save(); c.translate(X,y-20-d*1.5); c.rotate(-7); c.scale(max(.01,q*a),max(.01,q*a)); text(c,'BOOM!',0,30,120,0xffffffff,30); text(c,'BOOM!',0,30,120,C(255,226,70)); c.restore()
def scorch(c,x,y,r,seed):
    rg=random.Random(seed); c.drawPath(star(x,y,r,r*.68,10,rg.uniform(0,1),rg),P(C(30,20,36),a=80)); c.drawPath(star(x,y,r*.62,r*.42,9,rg.uniform(0,1),rg),P(C(30,20,36),a=95))
def fireball(c,x,y,r,vx,vy,t,seed):
    flame(c,x,y,r,vx,vy,1.15,t,seed); c.drawCircle(x,y,r,P(C(255,176,44))); c.drawCircle(x,y,r,P(OUT,5)); c.drawCircle(x-6,y-7,r*.45,P(C(255,244,170)))
def soot(c,x,y,r,ang,a,seed):
    if a<=0: return
    c.save(); c.clipPath(skia.Path().addCircle(x,y,r-3),doAntiAlias=True); rg=random.Random(seed)
    for k in range(7): b=rg.uniform(0,6.28); q=rg.uniform(.45,.95)*r; c.drawCircle(x+math.cos(b)*q,y+math.sin(b)*q,rg.uniform(.22,.42)*r,P(C(34,28,40),a=int(150*a)))
    c.restore()

def wind(c,mx,my,s,g,XL,XR,yb):
    """air rushing into his mouth: tapering streaks that speed up on the way, plus crumbs"""
    rg=random.Random(11)
    for q in range(30):
        x0=rg.uniform(XL+20,XR-20); y0=my+rg.uniform(420,1050); ph=rg.uniform(0,1); sp=rg.uniform(.028,.05); u=(g*sp+ph)%1
        if y0>yb-30: y0=yb-30
        p=lambda e:(x0+(mx-x0)*e**1.6+22*math.sin(e*9+q)*(1-e),y0+(my+70-y0)*e**1.6)
        a=int(200*s*min(1,u*5)*min(1,(1-u)*4)); pts=[p(max(0,u-.05*k)) for k in range(5)]
        if a<=4: continue
        for k in range(4): c.drawLine(*pts[k],*pts[k+1],P(0xffffffff,8*(1-k/4.5),a=a))
        if q%4==0: x,y=p((u+.35)%1); c.save(); c.translate(x,y); c.rotate(g*13+q*50); z=8*s*(1-((u+.35)%1)*.5); c.drawRect(skia.Rect.MakeXYWH(-z,-z,2*z,2*z),P(C(255,206,90),a=a)); c.drawRect(skia.Rect.MakeXYWH(-z,-z,2*z,2*z),P(OUT,3,a=a)); c.restore()
def snap(c,x,y,d,hit):
    """teeth meet on air (or on a ball that gets knocked away)"""
    u=d/22; R=(150 if hit else 105)*(.5+u); 
    for k in range(10): b=k*math.pi/5+.2; c.drawLine(x+math.cos(b)*R*(.8+.3*u),y+math.sin(b)*R*(.8+.3*u),x+math.cos(b)*R*1.25,y+math.sin(b)*R*1.25,P(0xffffffff,11*(1-u)+1,a=int(255*(1-u))))
    if hit: q=min(1,d/4)*(1-max(0,d-15)/7); c.save(); c.translate(x,y-20); c.rotate(-6); c.scale(max(.01,q),max(.01,q)); text(c,'SNAP!',0,30,104,0xffffffff,28); text(c,'SNAP!',0,30,104,C(255,110,110)); c.restore()
def sooty(c,x,y,s,a,d,m):
    """after the bomb went off in his mouth: blackened face, smoke from mouth and ears"""
    if a<=0: return
    c.save(); c.translate(x,y); c.scale(s,s); rg=random.Random(7); H=60+m*250; topy=-H*.55-190
    for k in range(16):
        b=rg.uniform(0,6.28); q=rg.uniform(.15,1); px,py=math.cos(b)*225*q,math.sin(b)*150*q+20
        c.drawPath(star(px,py,rg.uniform(34,64),rg.uniform(24,40),8,b,rg),P(C(30,22,36),a=int(120*a)))
    for sx in(-1,0,1):
        for k in range(5):
            u=(d*.018+k*.2+sx*.07)%1; r=(18+58*u); X=sx*250+30*math.sin(u*6+k)+sx*70*u; Y=(topy+70 if sx else 20)-260*u
            c.drawCircle(X,Y,r,P(C(70,62,82),a=int(190*a*(1-u)*min(1,u*6)))); c.drawCircle(X-r*.2,Y-r*.2,r*.6,P(C(120,112,132),a=int(120*a*(1-u)*min(1,u*6))))
    c.restore()

def signs(c,two,y,d,t):
    """the two boards above the holes. d = frames since the trick came out (negative: still a secret)"""
    for q,(kind,x) in enumerate(sorted(two.items(),key=lambda v:v[1])):
        fake=kind=='fake'; Y=y-262; f=1; new=d>=0
        if 0<=d<14: f=abs(math.cos(math.pi*d/14)); new=d>=7
        c.save(); c.translate(x,Y); c.rotate(3*math.sin(t*2.2+q*2)+(6*math.sin(d*.8)*math.exp(-d/18) if d>0 else 0))
        for s in(-1,1): c.drawLine(s*52,-46,s*30,-96,P(OUT,7))
        c.drawCircle(0,-98,9,P(OUT)); c.scale(max(.02,f),1)
        col=C(255,206,70) if not new else C(240,70,84) if fake else C(60,190,96)
        r=skia.Rect.MakeXYWH(-92,-48,184,96); p=skia.Path(); p.addRoundRect(r,20,20); ar=path((-30,44),(30,44),(0,82)); c.drawPath(ar,P(OUT,14)); c.drawPath(p,P(OUT,14)); c.drawPath(ar,P(col)); c.drawPath(p,P(col)); c.drawRoundRect(skia.Rect.MakeXYWH(-80,-40,160,11),5,5,P(0xffffffff,a=95))
        if not new: text(c,'AB'[q],0,30,84,0xffffffff,14)
        elif fake: text(c,'NOPE',0,22,58,0xffffffff,11)
        else: text(c,'EXIT',0,22,62,0xffffffff,11)
        c.restore()
def curtain(c,x,y,HOLE,col,t):
    """dark flap over each hole, so both look the same"""
    e=HOLE/2-1; r=skia.Rect.MakeLTRB(x-e,y+2,x+e,y+94); c.drawRect(r,P(col)); c.save(); c.clipRect(r)
    for k in range(-3,4): X=x+k*26+3*math.sin(t*2+k); c.drawLine(X,y,X+2*math.sin(t*2.4+k),y+96,P(shade((60,40,80),.5),6,a=90))
    c.restore(); c.drawLine(x-e,y+3,x+e,y+3,P(C(255,214,60),9)); c.drawRect(r,P(OUT,5))
def glove(c,x,y,d):
    """boxing glove on a spring; d = frames since the punch"""
    if d is None: return
    h=(300*(1-(1-min(1,d/5))**2) if d<9 else 300*(1-min(1,(d-9)/15))**1.4); w=9*math.sin(d*1.6)*math.exp(-d/9); Y=y+60-h
    if h<12: return
    n=9; pts=[(x+(26 if k%2 else -26)*(1 if 0<k<n else 0)+w*(1-k/n),Y+(y+90-Y)*k/n) for k in range(n+1)]
    for wd,col in((17,OUT),(8,C(196,200,216))):
        for a,b in zip(pts,pts[1:]): c.drawLine(*a,*b,P(col,wd))
    c.save(); c.translate(x+w,Y); g=path((-46,14),(-66,-60,-34,-92,8,-90),(66,-88,66,-20,44,14)); c.drawPath(g,P(C(238,56,66))); c.drawPath(g,P(OUT,8)); th=path((-40,-6),(-84,-22,-66,-66,-34,-46),(-22,-34,-26,-14,-40,-6)); c.drawPath(th,P(C(238,56,66))); c.drawPath(th,P(OUT,7)); c.drawOval(skia.Rect.MakeXYWH(2,-78,34,20),P(0xffffffff,a=130)); r=skia.Rect.MakeXYWH(-46,10,92,28); c.drawRoundRect(r,8,8,P(0xffffffff)); c.drawRoundRect(r,8,8,P(OUT,7)); c.restore()
def pow_(c,x,y,d):
    q=min(1,d/4)*(1-max(0,d-13)/7); R=128*q
    if R<2: return
    c.save(); c.translate(max(200,min(880,x)),y-150-d*2); c.rotate(-8); rg=random.Random(4); s=star(0,0,R*1.25,R*.8,11,.2,rg); c.drawPath(s,P(C(255,226,70))); c.drawPath(s,P(OUT,8)); c.scale(q,q); text(c,'POW!',0,28,84,0xffffffff,20); text(c,'POW!',0,28,84,C(238,56,66)); c.restore()

LIT=[C(255,90,90),C(255,214,80),C(90,220,130),C(90,180,255),C(230,130,255)]
def garland(c,x0,x1,y,seed):
    """string of lights swagged under the gate"""
    n=4; w=(x1-x0)/n
    for k in range(n):
        a=x0+k*w; c.drawPath(path((a,y),(a+w/2,y+74,a+w,y),close=False),P(OUT,6))
        for j in range(1,6): u=j/6; X=a+w*u; Y=y+4*37*u*(1-u); col=LIT[(k*5+j+seed)%5]; c.drawCircle(X,Y+13,26,P(col,a=60)); c.drawOval(skia.Rect.MakeXYWH(X-9,Y+2,18,25),P(col)); c.drawOval(skia.Rect.MakeXYWH(X-9,Y+2,18,25),P(OUT,4))
def snowcap(c,a,b,seed,s=1):
    """snow lying on a surface from a (left) to b (right)"""
    rg=random.Random(seed); L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(2,int(L/(44*s))); pt=lambda u,h:(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u-h)
    p=skia.Path(); p.moveTo(*pt(0,-9*s))
    for k in range(n): m=pt((k+.5)/n,rg.uniform(17,30)*s); e=pt((k+1)/n,(9 if k<n-1 else -9)*s); p.quadTo(*m,*e)
    for k in range(n,0,-1): m=pt((k-.5)/n,-rg.uniform(14,26)*s); e=pt((k-1)/n,-9*s); p.quadTo(*m,*e)
    p.close(); c.drawPath(p,P(OUT,9*s)); c.drawPath(p,P(C(246,250,255)))
def santa(c,x,y,s,m,t):
    H=60+m*250; top=-H*.55-190; w=6*math.sin(t*3); c.save(); c.translate(x,y); c.scale(s,s)
    cone=path((-150,top-4),(-120,top-150,30,top-215),(150,top-205,208+w,top-70),(140,top-120,150,top-4)); c.drawPath(cone,P(C(222,44,58))); c.drawPath(cone,P(OUT,11)); c.drawCircle(208+w,top-62,34,P(C(246,250,255))); c.drawCircle(208+w,top-62,34,P(OUT,9))
    for wd,col in((74,OUT),(54,C(246,250,255))): c.drawPath(path((-160,top+6),(0,top-34,160,top+6),close=False),P(col,wd))
    c.restore()
def party(c,x,y,r,tilt,col,t):
    c.save(); c.translate(x,y); c.rotate(math.degrees(tilt)+10); c.scale(r/52,r/52); p=path((-25,-42),(0,-104),(25,-42),(0,-34,-25,-42)); c.drawPath(p,P(col)); c.save(); c.clipPath(p,doAntiAlias=True)
    for k in range(4): c.drawLine(-34,-52-k*20,34,-64-k*20,P(0xffffffff,7))
    c.restore(); c.drawPath(p,P(OUT,5)); c.drawCircle(0,-106,9,P(C(255,226,70))); c.drawCircle(0,-106,9,P(OUT,4)); c.restore()
def snowball(c,x,y,r,vx,vy,t,seed):
    sp=math.hypot(vx,vy)+1
    for k in range(1,6): c.drawCircle(x-vx/sp*k*19,y-vy/sp*k*19,r*(1-k*.15),P(0xffffffff,a=120-20*k))
    c.drawCircle(x,y,r,P(C(240,247,255))); c.drawCircle(x+6,y+7,r*.6,P(C(196,216,240),a=150)); c.drawCircle(x-7,y-8,r*.4,P(0xffffffff)); c.drawCircle(x,y,r,P(OUT,5))
def snowpuff(c,x,y,R,d,seed):
    rg=random.Random(seed); u=d/34; q=min(1,d/6)
    for k in range(9): a=k*.7+rg.uniform(0,.5); z=R*.42*q*(1-u)*rg.uniform(.6,1); X,Y=x+math.cos(a)*R*.5*q,y+math.sin(a)*R*.5*q; c.drawCircle(X,Y,z,P(0xffffffff,a=int(235*(1-u))))
    for k in range(14): a=rg.uniform(0,6.28); v=rg.uniform(.5,1.7)*R; s=rg.uniform(6,14)*(1-u*.6); X,Y=x+math.cos(a)*v*u*1.5,y+math.sin(a)*v*u*1.5+430*u*u; c.drawCircle(X,Y,s,P(0xffffffff,a=int(255*(1-u)))); c.drawCircle(X,Y,s,P(OUT,3,a=int(255*(1-u))))
def snowfall(c,g,a=1):
    rg=random.Random(21)
    for k in range(70):
        z=rg.uniform(.4,1); x=(rg.uniform(0,1130)+28*math.sin(g*.02*z+k)+g*.5*z)%1130-25; y=(rg.uniform(0,1960)+g*3.6*z)%1960-20; c.drawCircle(x,y,7.5*z,P(0xffffffff,a=int(210*z)))
def nycard(c,q,f,win,ball,t,lines):
    if q<=0: return
    c.save(); c.translate(540,640); c.scale(q,q); R=skia.Rect.MakeXYWH(-430,-430,860,860); c.drawRoundRect(R,46,46,P(C(28,30,72))); c.drawRoundRect(R,46,46,P(C(255,226,70),9))
    for k in range(14): X=-390+k*60; col=LIT[(k+f//14)%5]; c.drawCircle(X,-392,15,P(col)); c.drawCircle(X,392,15,P(LIT[(k+2+f//14)%5]))
    z=1+.03*math.sin(t*6); c.save(); c.scale(z,z); text(c,'2027',0,-110,300,0xffffffff,44); text(c,'2027',0,-110,300,C(255,226,70)); c.restore()
    ball(c,win,0,50,74,mood='happy',t=t); text(c,lines[0],0,212,66,0xffffffff); text(c,lines[1],0,272,42,C(150,240,140)); text(c,lines[2],0,350,48,C(255,226,70)); c.restore()
