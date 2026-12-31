"""Ball Rivals: room-by-room elimination simulation. Recorded per frame, drawn by render.py."""
import math, random, pickle, sys
from multiprocessing import Pool
import pymunk
FPS=60; SUB=4; W=1080; XL,XR=60,1020; ANTE=250; BODY=1030; PITCH=ANTE+BODY+140; HOLE=156
CH={ # radius, mass, hop eagerness, bounciness
 'blaze':(52,1.0,1.3,.55),'splash':(52,.9,1.0,.6),'boulder':(60,2.4,.45,.2),'zip':(48,.7,1.9,.75),
 'duchess':(52,1.0,.7,.45),'sprout':(46,.6,.9,.6),'boo':(50,.6,.8,.65),'patch':(54,1.2,1.0,.5)}
ORDER=list(CH)
WIN=[None,None]; LAY=list(range(7))          # room layouts used by the episode, set from the script's "rooms"
EXIT=[None]*7                # per room: None (fixed funnel) or a moving hatch, see hatch()
BOMBS=[[]]*7; SPIT=[0]*7     # per room: bomb positions; frames between Munch's fireballs (0 = none)
BR=44; FR=30; BLAST=300
HUNGRY=[None]*7   # per room: Munch creeps down and inhales. per/dur in frames, pw px/s2, drop px/s, feed = inhale number that also sucks in the bombs (0 = never)
REST=118
TWO=[None]*7      # per room: two holes, {real:x, fake:x}. The fake one is a pit with a boxing glove on a spring
KNOWS=[None]
NS=[7]; HOLD=[0]*7; SAVED=[0]*7; OPEN0=[90]; VOTE=[0]; HS=18   # number of rooms; frames the catch freezes for the shield roll; rooms where the shield works
def km(k,h): return k if k<HS else HS if k<HS+h else k-h   # catch clock without the freeze
def setup(script):
    n=NS[0]=len(script.get('rooms',range(7))); HOLD[:]=script.get('hold',[0]*n); SAVED[:]=script.get('saved',[0]*n); OPEN0[0]=script.get('open0',90); VOTE[0]=script.get('vote',0)
    TWO[:]=script.get('two',[None]*n); KNOWS[0]=script.get('knows'); HUNGRY[:]=script.get('hungry',[None]*n); BOMBS[:]=script.get('bombs',[[]]*n); SPIT[:]=script.get('spit',[0]*n); WIN[1]=script.get('fav'); WIN[0]=script['winner'] if script.get('fav') else None; LAY[:]=script.get('rooms',list(range(7))); EXIT[:]=script.get('exit',[None]*n)
def top(i): return i*PITCH            # antechamber top of room i
def gate_y(i): return top(i)+ANTE
def floor_y(i): return gate_y(i)+BODY # level of the hole
def room(i):
    """obstacles, local coords: y from gate"""
    o=[]; hole=540; guide=None; k_=i; i=LAY[i]
    if i==0:
        for r in range(4):
            for k in range(6 if r%2 else 5):
                x=540+(k-(2.5 if r%2 else 2))*192
                if 90<x<990: o.append(dict(t='peg',x=x,y=190+r*165,r=27))
    if i==1:
        hole=330
        o+=[dict(t='spin',x=330,y=290,L=165,n=2,w=2.4,p=0),dict(t='spin',x=755,y=330,L=165,n=2,w=-2.4,p=.6),
            dict(t='spin',x=560,y=640,L=150,n=2,w=2.9,p=.3),dict(t='peg',x=140,y=560,r=27),dict(t='peg',x=930,y=640,r=27)]
    if i==2:
        hole=760
        o+=[dict(t='ramp',a=(XL,170),b=(770,300)),dict(t='ramp',a=(XR,430),b=(310,560)),dict(t='ramp',a=(XL,690),b=(560,770)),
            dict(t='bumper',x=890,y=610,r=46)]
        guide=lambda x,y:(900 if y<300 else 170 if y<560 else 760)
    if i==3:
        hole=540
        for x,y,r in((250,230,66),(540,330,80),(830,230,66),(330,560,70),(750,560,70),(540,740,52)): o.append(dict(t='bumper',x=x,y=y,r=r))
    if i==4:
        hole=250
        o+=[dict(t='shelf',x=540,amp=250,y=230,L=210,w=1.7,p=0),dict(t='shelf',x=540,amp=250,y=450,L=210,w=-2.0,p=1.2),
            dict(t='shelf',x=540,amp=230,y=670,L=200,w=2.3,p=2.1)]
    if i==5:
        hole=720
        o+=[dict(t='hammer',x=330,y=60,L=330,r=74,amp=.68,w=2.5,p=0),dict(t='hammer',x=740,y=230,L=330,r=74,amp=.68,w=2.7,p=1.4),
            dict(t='peg',x=200,y=640,r=27),dict(t='peg',x=430,y=700,r=27),dict(t='peg',x=930,y=660,r=27)]
    if i==6:
        hole=540
        o+=[dict(t='spin',x=300,y=230,L=150,n=2,w=3,p=0),dict(t='spin',x=780,y=230,L=150,n=2,w=-3,p=.4),dict(t='bumper',x=540,y=430,r=62),
            dict(t='bumper',x=170,y=560,r=46),dict(t='bumper',x=910,y=560,r=46),dict(t='spin',x=540,y=760,L=185,n=2,w=2.2,p=0)]
    if i==7: # zigzag of two ramps with bumpers at the turns
        hole=300
        o+=[dict(t='ramp',a=(XR,190),b=(400,330)),dict(t='bumper',x=170,y=400,r=54),dict(t='ramp',a=(XL,560),b=(640,690)),
            dict(t='bumper',x=905,y=620,r=54),dict(t='spin',x=790,y=430,L=95,n=2,w=2.2,p=0)]
        guide=lambda x,y:(240 if y<330 else 820 if y<690 else 300)
    if i==8: # twin hammers over a moving shelf
        hole=540
        o+=[dict(t='hammer',x=300,y=50,L=300,r=70,amp=.56,w=2.8,p=0),dict(t='hammer',x=780,y=50,L=300,r=70,amp=.56,w=2.8,p=3.14),
            dict(t='shelf',x=540,amp=230,y=600,L=190,w=1.9,p=0),dict(t='peg',x=190,y=760,r=27),dict(t='peg',x=890,y=760,r=27)]
    if i==9: # pegs feeding three small spinners
        hole=800
        for x in(180,420,660,900): o.append(dict(t='peg',x=x,y=170,r=27))
        o+=[dict(t='spin',x=230,y=430,L=120,n=2,w=2.6,p=0),dict(t='spin',x=540,y=430,L=120,n=2,w=-2.6,p=.8),dict(t='spin',x=850,y=430,L=120,n=2,w=2.6,p=.4),
            dict(t='bumper',x=385,y=690,r=54),dict(t='bumper',x=660,y=700,r=46)]
    if i==10: # shelves above a row of bumpers
        hole=420
        o+=[dict(t='shelf',x=540,amp=240,y=220,L=200,w=2.0,p=0),dict(t='shelf',x=540,amp=240,y=420,L=200,w=-2.3,p=.9),
            dict(t='bumper',x=245,y=650,r=50),dict(t='bumper',x=600,y=660,r=54),dict(t='bumper',x=845,y=690,r=42)]
    if i==11: # final: bumpers guard the exit
        hole=540
        o+=[dict(t='spin',x=540,y=220,L=170,n=2,w=2.6,p=0),dict(t='bumper',x=245,y=480,r=54),dict(t='bumper',x=835,y=480,r=54),
            dict(t='bumper',x=540,y=600,r=60),dict(t='bumper',x=380,y=770,r=48),dict(t='bumper',x=700,y=770,r=48)]
    if TWO[k_]: o=[q for q in o if not(q['t'] in('peg','bumper') and q['y']>600 and min(abs(q['x']-v) for v in TWO[k_].values())<150)]   # room for the signs
    return o,hole,guide
def pose(o,t):
    if o['t']=='spin': return o['x'],o['y'],o['p']+o['w']*t
    if o['t']=='shelf': return o['x']+o['amp']*math.sin(o['w']*t+o['p']),o['y'],0
    if o['t']=='hammer':
        a=o['amp']*math.sin(o['w']*t+o['p']); return o['x']+o['L']*math.sin(a),o['y']+o['L']*math.cos(a),-a
class Hatch:
    """floor hatch that slides along the floor. modes: sine; dart (rests, then jumps elsewhere); dodge (flees the nearest ball, then has to catch its breath)"""
    def __init__(s,cfg,rnd):
        s.c=cfg; s.r=rnd; s.t=0; s.p=rnd.uniform(0,6.28); s.x=540+(cfg.get('amp',0)*math.sin(s.p)); s.v=0; s.busy=0; s.timer=rnd.uniform(.3,.9); s.goal=s.x
        if cfg['m']!='sine': s.x=s.goal=rnd.uniform(250,830)
    def step(s,dt,balls):
        c=s.c; s.t+=dt; x0=s.x; s.timer-=dt
        if c['m']=='sine': s.x=540+c['amp']*math.sin(s.p+c['w']*s.t); s.busy=1
        else:
            if s.timer<0:
                s.busy=1-s.busy; s.timer=(c['run'] if s.busy else c['rest'])*s.r.uniform(.8,1.2)
                if s.busy and c['m']=='dart': s.goal=s.r.uniform(190,890) if abs(s.x-540)<140 else 1080-s.x+s.r.uniform(-90,90)
            tv=0
            if s.busy and c['m']=='dodge' and balls:
                near=min(balls,key=lambda p:abs(p[0]-s.x)+.6*abs(p[1])); d=s.x-near[0]
                if s.goal is None or s.x<185 or s.x>895: s.goal=1 if s.x<540 else -1
                elif s.goal not in(1,-1): s.goal=1 if d>0 else -1
                tv=s.goal*c['v']
            if not s.busy and c['m']=='dodge': s.goal=0
            if c['m']=='dart' and s.busy: tv=max(-c['v'],min(c['v'],(s.goal-s.x)*9))
            s.v+=(tv-s.v)*min(1,dt*14); s.x+=s.v*dt
        s.x=max(150,min(930,s.x)); return (s.x-x0)/dt
def run(args):
    """one room. balls: {name:(x,y,vx,vy,ang,w)} waiting on the gate of room i"""
    i,balls,seed,rec,tail,slowpoke=args
    rnd=random.Random(seed*7919+i)
    sp=pymunk.Space(); sp.gravity=(0,1500); sp.iterations=20
    S=sp.static_body; gy=gate_y(i); fy=floor_y(i); obs,hole,guide=room(i)
    def seg(a,b,r=12,e=.4,f=.25,ct=2,body=None):
        s=pymunk.Segment(body or S,a,b,r); s.elasticity=e; s.friction=f; s.collision_type=ct; return s
    st=[seg((XL-40,top(i)-900),(XL-40,fy+900),40),seg((XR+40,top(i)-900),(XR+40,fy+900),40)]
    hat=Hatch(EXIT[i],rnd) if EXIT[i] else None; hl,hr=hole-HOLE/2,hole+HOLE/2
    if hat:
        hb=pymunk.Body(body_type=pymunk.Body.KINEMATIC); hb.position=(hat.x,fy); e=HOLE/2+10
        sp.add(hb,seg((-1500,0),(-e,0),14,.3,.35,2,hb),seg((e,0),(1500,0),14,.3,.35,2,hb),seg((-e,0),(-e,60),14,.2,.1,2,hb),seg((e,0),(e,60),14,.2,.1,2,hb))
    elif TWO[i]:
        a,b=sorted((TWO[i]['real'],TWO[i]['fake'])); e=HOLE/2; mid=(a+b)/2; fk=TWO[i]['fake']
        st+=[seg((XL,fy-min(130,(a-e-XL)*.5)),(a-e-10,fy+4),14,.3,.1),seg((XR,fy-min(130,(XR-b-e)*.5)),(b+e+10,fy+4),14,.3,.1),
             seg((a+e+10,fy+4),(mid,fy-min(120,(b-a-2*e)*.4)),14,.3,.1),seg((mid,fy-min(120,(b-a-2*e)*.4)),(b-e-10,fy+4),14,.3,.1),seg((fk-e,fy+84),(fk+e,fy+84),12,.1,.4)]
        for q in(a-e-10,a+e+10,b-e-10,b+e+10): st.append(seg((q,fy),(q,fy+84),14,.2,.1))
    else: st+=[seg((XL,fy-min(150,(hl-XL)*.42)),(hl-10,fy+4),14,.3,.1),seg((XR,fy-min(150,(XR-hr)*.42)),(hr+10,fy+4),14,.3,.1),
         seg((hl-10,fy),(hl-10,fy+70),14,.2,.1),seg((hr+10,fy),(hr+10,fy+70),14,.2,.1)]
    st.append(seg((XL,gate_y(i+1)+12),(XR,gate_y(i+1)+12),12,.3,.6))
    gate=seg((XL,gy+12),(XR,gy+12),12,.3,.6); sp.add(gate)
    kin=[]
    for o in obs:
        y=o.get('y',0)+gy
        if o['t'] in('peg','bumper'):
            c=pymunk.Circle(S,o['r'],(o['x'],y)); c.elasticity=.7; c.friction=.2; c.collision_type=3 if o['t']=='peg' else 5; c.o=o; st.append(c)
        elif o['t']=='ramp':
            a,b=o['a'],o['b']; st.append(seg((a[0],a[1]+gy),(b[0],b[1]+gy),14,.3,.12))
        else:
            b=pymunk.Body(body_type=pymunk.Body.KINEMATIC); x,yy,a=pose(o,0); b.position=(x,yy+gy); b.angle=a
            if o['t']=='spin': sh=[seg((-o['L']*math.cos(k*math.pi/o['n']),-o['L']*math.sin(k*math.pi/o['n'])),(o['L']*math.cos(k*math.pi/o['n']),o['L']*math.sin(k*math.pi/o['n'])),15,.5,.4,4,b) for k in range(o['n'])]
            elif o['t']=='shelf': sh=[seg((-o['L'],0),(o['L'],0),16,.3,.5,2,b)]
            else:
                c=pymunk.Circle(b,o['r']); c.elasticity=.9; c.collision_type=4; sh=[c]
            sp.add(b,*sh); kin.append((o,b))
    sp.add(*st)
    BM=[dict(x=x,y=y+gy,s=0,t=0) for x,y in BOMBS[i]]; FB=[]; booms=[]; spits=[]; pend=[]; nextspit=[0]   # bombs, fireballs
    for q in BM: c=pymunk.Circle(S,BR,(q['x'],q['y'])); c.elasticity=.6; c.friction=.2; c.collision_type=7; c.bomb=q; q['c']=c; sp.add(c)
    B={}; SHP={}; sv=SAVED[i]; free=False
    for n,(x,y,vx,vy,a,w) in balls.items():
        r,m,h,e=CH[n]; b=pymunk.Body(m,pymunk.moment_for_circle(m,0,r)); b.position=(x,y); b.velocity=(vx,vy); b.angle=a; b.angular_velocity=w
        c=pymunk.Circle(b,r); c.elasticity=e; c.friction=.35; c.collision_type=1; c.n=n; sp.add(b,c); B[n]=b; SHP[n]=c
    hits=[]; kicks=[]; robs=[]; now=[0]
    def post(arb,space,data):
        j=arb.total_impulse.length
        s1,s2=arb.shapes; ball=s1 if s1.collision_type==1 else s2; oth=s2 if ball is s1 else s1
        if j<140: return
        hits.append((now[0],oth.collision_type,ball.n,getattr(oth,'n',None),j/CH[ball.n][1],ball.body.position.x,ball.body.position.y))
        if oth.collision_type==5 and arb.is_first_contact:
            d=(ball.body.position-pymunk.Vec2d(oth.o['x'],oth.o['y']+gy)).normalized(); kicks.append((ball.body,d,oth.o)); robs.append((now[0],ball.n,ball.body.position.y-fy))
    for k in(1,2,3,4,5): sp.on_collision(1,k,post_solve=post)
    def lit(arb,space,data):
        for q in arb.shapes:
            if q.collision_type==7 and q.bomb['s']==0 and last is None: q.bomb.update(s=1,t=.32)
    def burn(arb,space,data):
        for q in arb.shapes:
            if q.collision_type==6 and q.fire['on']:   # bounces twice off the room, bursts on a ball or a bomb
                if not any(z.collision_type in(1,7) for z in arb.shapes) and last is None:
                    if not arb.is_first_contact: continue
                    q.fire['n']+=1; hits.append((now[0],6,'blaze',None,300,q.body.position.x,q.body.position.y))
                    if q.fire['n']<3: continue
                q.fire['on']=0; pend.append((q.fire,'fire'))
            if q.collision_type==7 and q.bomb['s']<2: q.bomb.update(s=1,t=min(q.bomb['t'] or 9,.05))
    sp.on_collision(1,7,post_solve=lit)
    for k in(1,2,3,4,5,7): sp.on_collision(6,k,post_solve=burn)
    def boom(x,y,R,pw,kind,f):
        vic=[]
        for n,b in B.items():
            d=b.position-pymunk.Vec2d(x,y); D=d.length
            if n in exits or D>R+CH[n][0]: continue
            u=max(.35,1-max(0,D-60)/R); v=b.velocity*.3+d.normalized()*pw*u/CH[n][1]**.35; b.velocity=(v.x,max(-880,v.y)); b.angular_velocity+=v.x/40; vic.append(n); robs.append((f,n,b.position.y-fy))
        for q in BM:
            if q['s']==0 and math.hypot(q['x']-x,q['y']-y)<R: q.update(s=1,t=.12)
        booms.append((f,x,y,R,kind,vic))
    H=HUNGRY[i]; my=top(i)+REST; suck=0.; stun=0; cut=-1; belly=[]; fly=[]; snaps=[]; gulps=[]; ncyc=0; safe_until={}
    T2=TWO[i]; pit={}; punches=[]; pick={}; hit_n={n:0 for n in B}
    def choose(n):
        p=1. if n==KNOWS[0] else .15 if n==slowpoke else (.5 if not hit_n[n] else .72)
        return T2['real'] if rnd.random()<p else T2['fake']
    if T2: pick={n:choose(n) for n in B}
    out=[]; exits=[]; clock=0.; fr=0; slow={n:0. for n in B}; OPEN=int(.55*FPS) if i else OPEN0[0]
    frames=[]; last=None; bump={}; hopat={n:rnd.uniform(.1,.6) for n in B}; k_after=0
    for n,b in B.items(): b.velocity+=(rnd.uniform(-60,60),rnd.uniform(-120,0))
    if (WIN[0] or VOTE[0]) and i==NS[0]-1: # final: both contestants hop about nervously and the gate opens at a random moment
        OPEN+=rnd.randint(5,60)
        for b in B.values(): b.velocity+=(rnd.uniform(-420,420),rnd.uniform(-260,0))
    while True:
        now[0]=fr
        if fr==OPEN: sp.remove(gate)
        ts=1.
        if last is not None:
            kr=fr-lastf; k_after=km(kr,HOLD[i]); ts=.01 if HS<=kr<HS+HOLD[i] else .25 if k_after<50 else 1.
        dt=ts/FPS/SUB
        if sv and last is not None and not free:   # the shield holds: his jaws kick the ball off on an arc that drops it down the hole
            b=B[last]
            if k_after==50 and SHP[last].filter.mask: SHP[last].filter=pymunk.ShapeFilter(mask=0); T_=.72; dy=fy+110-b.position.y; b.velocity=((hole-b.position.x)/T_,dy/T_-750*T_); b.angular_velocity=9
            if k_after>50 and b.position.y>fy+100: free=True; exits.append(last); SHP[last].filter=pymunk.ShapeFilter(); b.velocity=(b.velocity.x*.2,min(500,b.velocity.y))
        for _ in range(SUB):
            for o,b in kin:
                x0,y0,a0=pose(o,clock); x1,y1,a1=pose(o,clock+dt); b.position=(x0,y0+gy); b.angle=a0
                b.velocity=((x1-x0)/dt,(y1-y0)/dt); b.angular_velocity=(a1-a0)/dt
            if hat:
                vx=hat.step(dt,[(b.position.x,fy-b.position.y) for n,b in B.items() if n not in exits]) if last is None else 0
                hb.velocity=(vx,0)
            if H and suck>0 and last is None:
                for n,b in B.items():
                    if n in exits: continue
                    d=pymunk.Vec2d(540,my)-b.position; D=d.length
                    if D>240 and d.y<-60: b.velocity+=d/D*(H['pw']*suck*max(.45,min(1,1.3-D/1250))*dt)
            sp.step(dt); clock+=dt
            if hat: hb.position=(hat.x,fy)
            if last is None:
                for q in BM:
                    if q['s']==1:
                        q['t']-=dt
                        if q['t']<=0: q['s']=2; sp.remove(q['c']); boom(q['x'],q['y'],BLAST,1150,'bomb',fr)
            for q,kd in pend: boom(q['b'].position.x,q['b'].position.y,170,760,'fire',fr) if last is None else booms.append((fr,q['b'].position.x,q['b'].position.y,110,'puff',[])); sp.remove(q['b'],q['c'])
            pend.clear()
            for b,d,o in kicks: b.velocity=b.velocity*.35+d*780; bump[(o['x'],o['y'])]=fr
            kicks.clear()
        if H and last is None and fr>OPEN:
            rem=[b.position.y for n,b in B.items() if n not in exits]
            goal=min(top(i)+REST+H['drop']*(fr-OPEN)/FPS,min(rem)-330 if rem else 1e9); goal=max(top(i)+REST-(60 if stun else 0),goal)
            my+=max(-14,min(5,(goal-my)*.10)); stun=max(0,stun-1)
            c0=fr-OPEN-H.get('wait',30); cy=c0//H['per'] if c0>=0 else -1; u=c0%H['per']
            on=cy>=0 and u<H['dur'] and cy!=cut and not stun
            if on and u==0: ncyc=cy+1
            suck=max(0,min(1,suck+(.12 if on else -.2)))
            if cy>=0 and u==H['dur'] and cy!=cut and not stun: snaps.append((fr,540,my,None))
            if on and H.get('feed') and ncyc>=H['feed'] and suck>.8:
                for q in BM:
                    if q['s']==0 and not any(z[0] is q for z in fly): sp.remove(q['c']); fly.append([q,0,q['x'],q['y']]); break
            for z in fly:
                q,k0,x0,y0=z
                if k0>=0:
                    z[1]=k0+1; e=min(1,z[1]/30)**2; q.update(x=x0+(540-x0)*e,y=y0+(my-y0)*e,s=1,t=.3*(1-e)+.02)
                    if z[1]>=30: q['s']=2; z[1]=-1; gulps.append(fr); belly.append(fr+42); stun=175; cut=cy
            for n,b in B.items():   # touched the teeth: he snaps, the ball is knocked back down
                if n in exits: continue
                d=b.position-pymunk.Vec2d(540,my)
                if d.length<235 and suck>.3 and fr>safe_until.get(n,-1):
                    u_=d.normalized(); b.velocity=pymunk.Vec2d(u_.x*520,max(260,u_.y*620)); b.angular_velocity+=u_.x*9; snaps.append((fr,b.position.x,b.position.y,n)); hits.append((fr,3,n,None,900,b.position.x,b.position.y)); cut=cy; safe_until[n]=fr+30
            for f0 in belly:
                if f0==fr:
                    booms.append((fr,540,my,240,'belly',[])); 
                    for n,b in B.items():
                        if n in exits: continue
                        d=b.position-pymunk.Vec2d(540,my); D=d.length; b.velocity+=d/D*(620*max(.35,1-D/1100)); b.angular_velocity+=d.x/60
        if T2 and last is None:   # a ball in the wrong hole waits a moment, then the glove punches it out
            for n,b in B.items():
                if n in exits: continue
                if abs(b.position.x-T2['fake'])<HOLE/2+12 and b.position.y>fy-22:
                    pit[n]=pit.get(n,0)+1
                    if pit[n]>=11:
                        pit[n]=-20; hit_n[n]+=1; pick[n]=choose(n); b.velocity=pymunk.Vec2d(rnd.uniform(-190,190),-rnd.uniform(1180,1480)); b.angular_velocity=rnd.uniform(-14,14)
                        punches.append((fr,n)); hits.append((fr,3,n,None,950,b.position.x,b.position.y))
                elif pit.get(n,0)<0: pit[n]+=1
                else: pit[n]=0
        if SPIT[i] and last is None and fr>=OPEN+40+nextspit[0]:   # Munch spits a fireball at someone still in the room
            nextspit[0]=fr-OPEN-40+int(SPIT[i]*rnd.uniform(.8,1.25)); tg=[b for n,b in B.items() if n not in exits and b.position.y>top(i)+520]
            if tg:
                p=rnd.choice(tg).position; x0,y0=540,top(i)+215; T=max(.35,math.hypot(p.x-x0,p.y-y0)/1050); vx,vy=(p.x-x0)/T,(p.y-y0)/T-750*T
                b=pymunk.Body(.5,pymunk.moment_for_circle(.5,0,FR)); b.position=(x0,y0); b.velocity=(vx,vy); c=pymunk.Circle(b,FR); c.collision_type=6; c.elasticity=.95; q=dict(b=b,c=c,on=1,n=0,id=len(spits)); c.fire=q; sp.add(b,c); FB.append(q); spits.append((fr,vx,vy))
        for n,b in B.items():
            v=b.velocity
            if n==last and sv and not free and k_after>=50: continue
            if v.length>1500: b.velocity=v*(1500/v.length)
            p=b.position; inroom=n not in exits
            if n==last and k_after>=50 and not sv: continue
            if H and inroom and fr>OPEN+30 and p.y<top(i)+400 and b.velocity.y<0: b.velocity=pymunk.Vec2d(b.velocity.x,b.velocity.y*.8)   # nobody flies above his chin
            slow[n]=slow[n]+1/FPS if v.length<130 or (hat and abs(v.y)<45 and p.y>fy-90) else 0
            if fr>OPEN+10 and inroom and slow[n]>hopat[n]/CH[n][2]*(2.2 if n==slowpoke else .4 if n==WIN[0] and i<6 else .5 if n==WIN[1] else 1):
                tx=hat.x+hat.v*.25 if hat else pick[n] if T2 else (guide(p.x,p.y-gy) if guide else hole)
                dx=tx-p.x; b.velocity=(math.copysign(min(420,120+abs(dx)*.9),dx)+rnd.uniform(-90,90),-rnd.uniform(220,480) if abs(dx)>50 else -80)
                b.angular_velocity=b.velocity.x/60; slow[n]=0; hopat[n]=rnd.uniform(.12,.7)
            if not inroom and slow[n]>.5 and rnd.random()<.02: b.velocity=(rnd.uniform(-60,60),-rnd.uniform(150,300)); slow[n]=0
            if inroom and p.y>fy+75: exits.append(n); out.append((fr,n))
        if last is None and len(exits)==len(B)-1:
            last=[n for n in B if n not in exits][0]; lastf=fr; lp=tuple(B[last].position)
            if hat: sp.add(seg((-HOLE,0),(HOLE,0),14,.3,.35,2,hb))   # the hatch slams shut behind the last survivor
        if rec: frames.append(dict(mu=(my,suck,stun,gulps[-1] if gulps else -999),b={n:(b.position.x,b.position.y,b.angle,b.velocity.x,b.velocity.y,n in exits) for n,b in B.items()},ck=clock,k=k_after if last else -1,fb=[(q['id'],*q['b'].position,*q['b'].velocity) for q in FB if q['on']],bomb=[(q['x'],q['y'],q['s'],q['t']) for q in BM],bump=dict(bump),hole=(hat.x,hat.v if hat.c['m']!='sine' else hat.c['amp']*hat.c['w']*math.cos(hat.p+hat.c['w']*hat.t),hat.busy) if hat else None))
        fr+=1
        if last is None and fr>OPEN+11*FPS: return None
        if last is not None:
            if tail==0: 
                p=B[last].position; return dict(seed=seed,last=last,dur=(lastf-OPEN)/FPS,gap=(lastf-out[-2][0])/FPS if len(out)>1 else 0,h=fy-p.y,first=exits[0],exits=list(exits),my=round(my-top(i)),gulp=len(gulps),pow=len(punches),lp=hit_n[last],miss=sum(1 for q in snaps if q[3]),rob=max([y for f,n,y in robs if n==last and lastf-f<60] or [-999]))
            if fr-lastf>=tail+HOLD[i]: break
    end={n:(b.position.x,b.position.y,b.velocity.x,b.velocity.y,b.angle,b.angular_velocity) for n,b in B.items() if n!=last or sv}
    return dict(room=i,frames=frames,hits=hits,lastf=lastf,last=last,exits=out,open=OPEN,end=end,booms=booms,spits=spits,snaps=snaps,gulps=gulps,punches=punches)
TAIL=132
if __name__=='__main__':
    import json
    script=json.load(open(sys.argv[1])); order=script['out']; setup(script); fav=script.get('fav'); pool=Pool(4)
    line=script['start']; balls={n:(XL+68+k*117,gate_y(0)-62,0,0,0,0) for k,n in enumerate(line)}
    rooms=[]
    for i in range(NS[0]):
        tgt=script['dur'][i]
        res=[r for r in pool.imap_unordered(run,[(i,balls,s,False,0,None if VOTE[0] else order[i]) for s in range(script.get('seeds',480)*(5 if fav and i==6 else 3 if fav and i==0 else 1))],20) if r]
        cnt={n:sum(r['last']==n for r in res) for n in balls}; odds={n:v/len(res) for n,v in cnt.items()}   # real share of simulated runs in which each ball is caught here
        res=[r for r in res if r['last']!=script['winner'] or SAVED[i]]
        if not res: sys.exit(f'room {i}: no seed')
        def sc(r):
            h=r['h']; s=((5 if fav else 5 if HUNGRY[i] or TWO[i] or VOTE[0] else 1.6) if r['last']==order[i] else 0)-abs(r['dur']-tgt)*(2.4 if fav and i==0 else 1.2)-(max(0,h-420)/150)-(3 if h<20 else 0)-max(0,r['gap']-1.2)*1.5
            if HUNGRY[i]: s+=min(2,r['miss'])*1.0+(2.5*min(1,r['gulp']) if HUNGRY[i].get('feed') else 0)
            if TWO[i]: s+=.45*min(4,r['pow'])+1.2*min(1,r['lp'])+(1.0 if r['first']==KNOWS[0] else 0)
            if i<6 and r['first']==order[min(i+1,NS[0]-1)]: s+=.4
            if fav and i<6: s+=6*(r['first']==fav)-9*(r['last']==fav)
            if fav and i==6: s+=5*(r['rob']>-430)
            return s
        if VOTE[0]: res=[r for r in res if r['last']==order[i]] or sys.exit(f'room {i}: {order[i]} never last, {odds}')
        b=max(res,key=sc); R=run((i,balls,b['seed'],True,TAIL,None if VOTE[0] else order[i])); R.update(odds=odds,saved=SAVED[i]); print({n:round(100*v) for n,v in odds.items()}); rooms.append(R); balls=R['end']
        order=order if VOTE[0] else order[:i]+[b['last']]+[n for n in order[i:] if n!=b['last']]
        print(i,len(res),{k:(round(v,2) if isinstance(v,float) else v) for k,v in b.items()},len(R['frames'])/60)
    pickle.dump(rooms,open(sys.argv[2],'wb')); print('total',sum(len(r['frames']) for r in rooms)/60)
