import skia, math
C=skia.Color; OUT=C(38,26,56)
TF=skia.Typeface.MakeFromFile('/root/br/LilitaOne-Regular.ttf')
def P(col,st=None,a=255,**k):
    p=skia.Paint(AntiAlias=True,Color=col,**k)
    if a<255: p.setAlpha(a)
    if st: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(st); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    return p
def path(*pts,close=True):
    p=skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]:
        if len(q)==2: p.lineTo(*q)
        elif len(q)==4: p.quadTo(*q)
        else: p.cubicTo(*q)
    if close: p.close()
    return p
def shape(c,p,col,st=5): c.drawPath(p,P(col)); c.drawPath(p,P(OUT,st))
def text(c,s,x,y,size,col=0xffffffff,st=None,align=.5,a=255,stc=OUT):
    f=skia.Font(TF,size); w=f.measureText(s); x-=w*align
    if st: c.drawString(s,x,y,f,P(stc,st,a))
    c.drawString(s,x,y,f,P(col,None,a)); return w
COL={'blaze':(238,62,52),'splash':(52,152,235),'boulder':(140,146,158),'zip':(255,205,30),'duchess':(168,92,214),'sprout':(104,196,72),'boo':(240,243,252),'patch':(247,138,38)}
def shade(rgb,f): return C(*[max(0,min(255,int(v*f if f<=1 else v+(255-v)*(f-1)))) for v in rgb])
def eye(c,x,y,rx,ry,lx,ly,pr,lid=0,ang=0):
    c.save(); c.translate(x,y); r=skia.Rect.MakeLTRB(-rx,-ry,rx,ry)
    c.drawOval(r,P(0xffffffff)); c.save(); c.clipPath(skia.Path().addOval(r),doAntiAlias=True)
    c.drawCircle(lx*(rx-pr*.7),ly*(ry-pr*.7),pr,P(C(24,16,36))); c.drawCircle(lx*(rx-pr*.7)-pr*.3,ly*(ry-pr*.7)-pr*.35,pr*.32,P(0xffffffff)); c.restore()
    c.drawOval(r,P(OUT,3.2)); c.restore()
def ball(c,n,x,y,r,ang=0,tilt=0,sq=0,sqa=0,mood='calm',look=(0,0),t=0,blink=False,dead=False):
    """mood: calm happy scared hurt"""
    rgb=COL[n] if not dead else (120,116,130); s=r/52
    c.save(); c.translate(x,y)
    if sq: c.rotate(math.degrees(sqa)); c.scale(1-sq,1+sq*.8); c.rotate(-math.degrees(sqa))
    c.scale(s,s); R=52
    face=skia.Path().addCircle(0,0,R)
    # behind-body accessories
    c.save(); c.rotate(math.degrees(tilt))
    if n=='sprout':
        c.drawPath(path((0,-46),(2,-62,-2,-74),close=False),P(OUT,11)); c.drawPath(path((0,-46),(2,-62,-2,-74),close=False),P(C(70,140,50),6))
        w=math.sin(t*7)*4
        shape(c,path((-2,-72),(-34,-98+w,-42,-70+w),(-24,-56,-2,-72)),C(126,220,86),4); shape(c,path((-2,-72),(26,-102-w,40,-76-w),(22,-58,-2,-72)),C(126,220,86),4)
    if n=='blaze':
        w=math.sin(t*16)*5
        shape(c,path((-34,-36),(-44,-66,-26,-82+w),(-22,-66,-12,-64),(-10,-88,8,-102-w),(6,-82,18,-70),(26,-78,30,-88+w),(44,-62,34,-36)),C(255,150,30),4)
        c.drawPath(path((-18,-40),(-20,-60,-8,-62),(0,-74,6,-82),(12,-62,20,-58),(22,-46,18,-38)),P(C(255,222,80)))
    c.restore()
    sh=skia.GradientShader.MakeRadial((-16,-20),R*1.55,[shade(rgb,1.45),shade(rgb,1.0),shade(rgb,.62)],[0,.42,1])
    c.drawPath(face,skia.Paint(AntiAlias=True,Shader=sh))
    c.save(); c.clipPath(face,doAntiAlias=True); c.rotate(math.degrees(ang))
    k=P(shade(rgb,.8))
    if n=='boulder':
        for q in((-30,-26,9),(28,22,11),(-8,36,7),(34,-22,6)): c.drawCircle(*q,k)
        c.drawPath(path((-52,6),(-34,12),(-28,2),(-16,8),close=False),P(shade(rgb,.6),3))
    elif n=='splash':
        for a in(0,120,240): c.save(); c.rotate(a); c.drawOval(skia.Rect.MakeXYWH(-14,-50,28,16),P(shade(rgb,1.5),a=130)); c.restore()
    elif n=='zip':
        for a in(20,200): c.save(); c.rotate(a); c.drawPath(path((-10,-54),(8,-54),(0,-40),(12,-40),(-8,-18),(-2,-34),(-14,-34)),P(shade(rgb,.82))); c.restore()
    elif n=='patch': c.drawRect(skia.Rect.MakeXYWH(-60,22,120,10),k); c.drawRect(skia.Rect.MakeXYWH(-60,38,120,8),k)
    elif n=='duchess':
        for a in range(0,360,60): c.drawCircle(40*math.cos(math.radians(a)),40*math.sin(math.radians(a)),5,P(shade(rgb,1.4)))
    c.restore()
    c.drawPath(face,P(OUT,5)); c.drawOval(skia.Rect.MakeXYWH(-32,-42,24,13),P(0xffffffff,a=150))
    # face
    c.save(); c.rotate(math.degrees(tilt)); lx,ly=look
    big=mood=='scared'; ex=17; ey=-6
    if dead: mood='hurt'
    if mood=='hurt':
        for sx in(-1,1):
            c.drawPath(path((sx*26,-16),(sx*10,-7),(sx*26,2),close=False),P(OUT,5.5))
        c.drawOval(skia.Rect.MakeXYWH(-9,13,18,16),P(OUT))
        if n=='patch' and not dead: c.drawPath(path((-48,-24),(0,-30,50,-20),close=False),P(OUT,6)); shape(c,path((4,-20),(32,-22),(32,-4,18,8),(5,-4,4,-20)),C(34,28,44),3)
    else:
        rx,ry,pr={'calm':(13,15,7),'happy':(13,15,7.5),'scared':(16,20,4.5)}[mood]
        if n=='boo' : rx+=2; ry+=2
        if mood=='happy' or blink:
            for sx in(-1,1): c.drawPath(path((sx*ex-12,ey+4),(sx*ex,ey-13,sx*ex+12,ey+4),close=False),P(OUT,5.5))
        else:
            for sx in(-1,1):
                if n=='patch' and sx==1: continue
                eye(c,sx*ex,ey,rx,ry,lx,ly,pr)
        if n=='patch' :
            c.drawPath(path((-48,-24),(0,-30,50,-20),close=False),P(OUT,6)); shape(c,path((4,-20),(32,-22),(32,-4,18,8),(5,-4,4,-20)),C(34,28,44),3)
        # brows
        if mood!='happy':
            b={'blaze':(-9,3),'boulder':(-5,3),'duchess':(5,5),'patch':(-6,1)}.get(n)
            if big: b=(-2,-9)   # inner up
            if b:
                for sx in(-1,1):
                    if n=='patch' and sx==1: continue
                    inn=(-22-b[0]) if not big else -32; o_=(-22-b[1]) if not big else -23
                    c.drawPath(path((sx*7,inn),(sx*30,o_),close=False),P(OUT,6))
        if n=='duchess' and not big:
            for sx in(-1,1): c.drawPath(path((sx*29,-14),(sx*37,-20),close=False),P(OUT,3.5))
        if n=='boulder':
            pass
        # mouth
        if mood=='scared':
            wob=math.sin(t*40)*2; m=path((-14,28+wob),(-14,12,0,12),(14,12,14,28-wob),(0,22,-14,28+wob)); shape(c,m,C(120,20,40),3.5)
        elif mood=='happy':
            m=path((-18,10),(0,16,18,10),(16,34,0,34),(-16,34,-18,10)); shape(c,m,C(130,24,44),3.5); c.drawOval(skia.Rect.MakeXYWH(-8,23,16,9),P(C(255,120,130)))
        else:
            if n=='boulder': shape(c,path((0,12),(-16,6,-26,20),(-12,26,0,18),(12,26,26,20),(16,6,0,12)),C(70,72,84),3)
            elif n=='blaze': c.drawPath(path((-12,22),(2,14,14,16),close=False),P(OUT,5))
            elif n=='zip': shape(c,path((-15,12),(15,12),(13,26,0,26),(-13,26,-15,12)),0xffffffff,3.5)
            elif n=='boo': c.drawOval(skia.Rect.MakeXYWH(-6,14,12,12),P(OUT))
            elif n=='duchess': c.drawPath(path((-9,20),(0,14,10,20),close=False),P(OUT,5))
            else: c.drawPath(path((-13,14),(0,26,13,14),close=False),P(OUT,5))
    if n=='duchess': 
        c.save(); c.translate(0,-48); c.rotate(-8); shape(c,path((-26,6),(-30,-24),(-13,-9),(0,-32),(13,-9),(30,-24),(26,6)),C(255,208,50),4); c.drawCircle(0,-4,5,P(C(235,60,90))); c.restore()
    if mood=='scared':
        for k in range(2):
            q=(t*2+k*.5)%1; c.drawOval(skia.Rect.MakeXYWH(34+q*16,-34+q*q*30,8,12),P(C(140,215,255),a=int(255*(1-q))))
    c.restore(); c.restore()
GAP=[()]   # broken upper teeth, by index
def munch(c,x,y,s,m,look=(0,0),t=0,blink=False,chew=0,cheek=0):
    """(x,y) = mouth centre. m = opening 0..1"""
    c.save(); c.translate(x,y); c.scale(s*(1+chew*.05),s*(1-chew*.06))
    H=60+m*250; topy=-H*.55-190; bot=H*.55+80; W=400+cheek*40
    for sx in(-1,1):
        c.save(); c.scale(sx,1); shape(c,path((190,topy+50),(300,topy-10,310,topy-120),(330,topy-10,290,topy+110)),C(255,226,160),9); c.restore()
    body=path((-W*.72,topy+90),(-W*.5,topy-30,0,topy-26),(W*.5,topy-30,W*.72,topy+90),(W*1.02,0,W*.78,bot-40),(W*.5,bot+66,0,bot+60),(-W*.5,bot+66,-W*.78,bot-40),(-W*1.02,0,-W*.72,topy+90))
    c.drawPath(body,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,topy),(0,bot+60)],[C(96,205,190),C(28,120,130)]))); c.drawPath(body,P(OUT,11))
    for q in((-250,40,26),(262,90,20),(-215,130,15),(240,-40,16)): c.drawCircle(q[0],q[1],q[2],P(C(22,100,112),a=150))
    for k in range(-2,3): c.drawPath(path((k*40-14,topy-20),(k*40+math.sin(t*3+k)*8,topy-64),(k*40+16,topy-20),close=False),P(OUT,20)); 
    for k in range(-2,3): c.drawPath(path((k*40-14,topy-14),(k*40+math.sin(t*3+k)*8,topy-60),(k*40+16,topy-14),close=False),P(C(96,205,190),9))
    mw=W*.62; mp=path((-mw,-H*.32),(0,-H*.66,mw,-H*.32),(mw*1.05,H*.62,0,H*.62),(-mw*1.05,H*.62,-mw,-H*.32))
    c.drawPath(mp,P(C(74,12,38))); c.save(); c.clipPath(mp,doAntiAlias=True)
    c.drawOval(skia.Rect.MakeXYWH(-mw*.6,H*.2,mw*1.2,H*.8),P(C(236,96,120)))
    for k in range(-3,4):
        tx=k*mw*.29; th=30+m*34
        if k not in GAP[0]: c.drawPath(path((tx-32,-H*.7),(tx+32,-H*.7),(tx,-H*.5+th+abs(k)*6)),P(0xfffffbee))
        else: c.drawPath(path((tx-32,-H*.7),(tx+32,-H*.7),(tx+20,-H*.5+8),(tx+4,-H*.5-2),(tx-12,-H*.5+10)),P(C(238,226,196)))
        c.drawPath(path((tx-32,H*.8),(tx+32,H*.8),(tx,H*.56-th)),P(0xfffffbee))
    c.restore(); c.drawPath(mp,P(OUT,9))
    for sx,rr in((-1,74),(1,60)):
        ey=topy+78
        if blink: c.drawPath(path((sx*92-50,ey),(sx*92,ey+26,sx*92+50,ey),close=False),P(OUT,10))
        else:
            r=skia.Rect.MakeLTRB(sx*92-rr,ey-rr,sx*92+rr,ey+rr); c.drawOval(r,P(C(255,250,225))); c.drawCircle(sx*92+look[0]*rr*.5,ey+look[1]*rr*.5,rr*.34,P(C(30,14,40))); c.drawCircle(sx*92+look[0]*rr*.5-7,ey+look[1]*rr*.5-9,rr*.1,P(0xffffffff)); c.drawOval(r,P(OUT,9))
            c.drawPath(path((sx*30,ey-rr*.55),(sx*(100+rr*.75),ey-rr*1.12),close=False),P(OUT,20))
    c.restore()
