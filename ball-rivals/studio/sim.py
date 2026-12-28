"""Ball Rivals: room-by-room elimination simulation. Recorded per frame, drawn by render.py."""
import math, random, pickle, sys
from multiprocessing import Pool
import pymunk
FPS=60; SUB=4; W=1080; XL,XR=60,1020; ANTE=250; BODY=1030; PITCH=ANTE+BODY+140; HOLE=156
CH={ # radius, mass, hop eagerness, bounciness
 'blaze':(52,1.0,1.3,.55),'splash':(52,.9,1.0,.6),'boulder':(60,2.4,.45,.2),'zip':(48,.7,1.9,.75),
 'duchess':(52,1.0,.7,.45),'sprout':(46,.6,.9,.6),'boo':(50,.6,.8,.65),'patch':(54,1.2,1.0,.5)}
ORDER=list(CH)
def top(i): return i*PITCH            # antechamber top of room i
def gate_y(i): return top(i)+ANTE
def floor_y(i): return gate_y(i)+BODY # level of the hole
def room(i):
    """obstacles, local coords: y from gate"""
    o=[]; hole=540; guide=None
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
    return o,hole,guide
def pose(o,t):
    if o['t']=='spin': return o['x'],o['y'],o['p']+o['w']*t
    if o['t']=='shelf': return o['x']+o['amp']*math.sin(o['w']*t+o['p']),o['y'],0
    if o['t']=='hammer':
        a=o['amp']*math.sin(o['w']*t+o['p']); return o['x']+o['L']*math.sin(a),o['y']+o['L']*math.cos(a),-a
def run(args):
    """one room. balls: {name:(x,y,vx,vy,ang,w)} waiting on the gate of room i"""
    i,balls,seed,rec,tail,slowpoke=args
    rnd=random.Random(seed*7919+i)
    sp=pymunk.Space(); sp.gravity=(0,1500); sp.iterations=20
    S=sp.static_body; gy=gate_y(i); fy=floor_y(i); obs,hole,guide=room(i)
    def seg(a,b,r=12,e=.4,f=.25,ct=2,body=None):
        s=pymunk.Segment(body or S,a,b,r); s.elasticity=e; s.friction=f; s.collision_type=ct; return s
    st=[seg((XL-40,top(i)-900),(XL-40,fy+900),40),seg((XR+40,top(i)-900),(XR+40,fy+900),40)]
    hl,hr=hole-HOLE/2,hole+HOLE/2
    st+=[seg((XL,fy-min(150,(hl-XL)*.42)),(hl-10,fy+4),14,.3,.1),seg((XR,fy-min(150,(XR-hr)*.42)),(hr+10,fy+4),14,.3,.1),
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
    B={}
    for n,(x,y,vx,vy,a,w) in balls.items():
        r,m,h,e=CH[n]; b=pymunk.Body(m,pymunk.moment_for_circle(m,0,r)); b.position=(x,y); b.velocity=(vx,vy); b.angle=a; b.angular_velocity=w
        c=pymunk.Circle(b,r); c.elasticity=e; c.friction=.35; c.collision_type=1; c.n=n; sp.add(b,c); B[n]=b
    hits=[]; kicks=[]; now=[0]
    def post(arb,space,data):
        j=arb.total_impulse.length
        s1,s2=arb.shapes; ball=s1 if s1.collision_type==1 else s2; oth=s2 if ball is s1 else s1
        if j<140: return
        hits.append((now[0],oth.collision_type,ball.n,getattr(oth,'n',None),j/CH[ball.n][1],ball.body.position.x,ball.body.position.y))
        if oth.collision_type==5 and arb.is_first_contact:
            d=(ball.body.position-pymunk.Vec2d(oth.o['x'],oth.o['y']+gy)).normalized(); kicks.append((ball.body,d,oth.o))
    for k in(1,2,3,4,5): sp.on_collision(1,k,post_solve=post)
    out=[]; exits=[]; clock=0.; fr=0; slow={n:0. for n in B}; OPEN=int(.55*FPS) if i else int(1.5*FPS)
    frames=[]; last=None; bump={}; hopat={n:rnd.uniform(.1,.6) for n in B}; k_after=0
    for n,b in B.items(): b.velocity+=(rnd.uniform(-60,60),rnd.uniform(-120,0))
    while True:
        now[0]=fr
        if fr==OPEN: sp.remove(gate)
        ts=1.
        if last is not None:
            k_after=fr-lastf; ts=.25 if k_after<50 else 1.
        dt=ts/FPS/SUB
        for _ in range(SUB):
            for o,b in kin:
                x0,y0,a0=pose(o,clock); x1,y1,a1=pose(o,clock+dt); b.position=(x0,y0+gy); b.angle=a0
                b.velocity=((x1-x0)/dt,(y1-y0)/dt); b.angular_velocity=(a1-a0)/dt
            sp.step(dt); clock+=dt
            for b,d,o in kicks: b.velocity=b.velocity*.35+d*780; bump[(o['x'],o['y'])]=fr
            kicks.clear()
        for n,b in B.items():
            v=b.velocity
            if v.length>1500: b.velocity=v*(1500/v.length)
            p=b.position; inroom=n not in exits
            if n==last and k_after>=50: continue
            slow[n]=slow[n]+1/FPS if v.length<130 else 0
            if fr>OPEN+10 and inroom and slow[n]>hopat[n]/CH[n][2]*(2.2 if n==slowpoke else 1):
                tx=(guide(p.x,p.y-gy) if guide else hole)
                dx=tx-p.x; b.velocity=(math.copysign(min(420,120+abs(dx)*.9),dx)+rnd.uniform(-90,90),-rnd.uniform(220,480) if abs(dx)>50 else -80)
                b.angular_velocity=b.velocity.x/60; slow[n]=0; hopat[n]=rnd.uniform(.12,.7)
            if not inroom and slow[n]>.5 and rnd.random()<.02: b.velocity=(rnd.uniform(-60,60),-rnd.uniform(150,300)); slow[n]=0
            if inroom and p.y>fy+75: exits.append(n); out.append((fr,n))
        if last is None and len(exits)==len(B)-1:
            last=[n for n in B if n not in exits][0]; lastf=fr; lp=tuple(B[last].position)
        if rec: frames.append(dict(b={n:(b.position.x,b.position.y,b.angle,b.velocity.x,b.velocity.y,n in exits) for n,b in B.items()},ck=clock,k=k_after if last else -1,bump=dict(bump)))
        fr+=1
        if last is None and fr>OPEN+11*FPS: return None
        if last is not None:
            if tail==0: 
                p=B[last].position; return dict(seed=seed,last=last,dur=(lastf-OPEN)/FPS,gap=(lastf-out[-2][0])/FPS if len(out)>1 else 0,h=fy-p.y,first=exits[0],exits=list(exits))
            if fr-lastf>=tail: break
    end={n:(b.position.x,b.position.y,b.velocity.x,b.velocity.y,b.angle,b.angular_velocity) for n,b in B.items() if n!=last}
    return dict(room=i,frames=frames,hits=hits,lastf=lastf,last=last,exits=out,open=OPEN,end=end)
TAIL=132
if __name__=='__main__':
    import json
    script=json.load(open(sys.argv[1])); order=script['out']; pool=Pool(4)
    line=script['start']; balls={n:(XL+68+k*117,gate_y(0)-62,0,0,0,0) for k,n in enumerate(line)}
    rooms=[]
    for i in range(7):
        tgt=script['dur'][i]
        res=[r for r in pool.imap_unordered(run,[(i,balls,s,False,0,order[i]) for s in range(script.get('seeds',480))],20) if r and r['last']!=script['winner']]
        if not res: sys.exit(f'room {i}: no seed')
        def sc(r):
            h=r['h']; s=(1.6 if r['last']==order[i] else 0)-abs(r['dur']-tgt)*1.2-(max(0,h-420)/150)-(3 if h<20 else 0)-max(0,r['gap']-1.2)*1.5
            if i<6 and r['first']==order[min(i+1,6)]: s+=.4
            return s
        b=max(res,key=sc); R=run((i,balls,b['seed'],True,TAIL,order[i])); rooms.append(R); balls=R['end']
        order=order[:i]+[b['last']]+[n for n in order[i:] if n!=b['last']]
        print(i,len(res),{k:(round(v,2) if isinstance(v,float) else v) for k,v in b.items()},len(R['frames'])/60)
    pickle.dump(rooms,open(sys.argv[2],'wb')); print('total',sum(len(r['frames']) for r in rooms)/60)
