from art import *; import random
def stars(c,pts):
    for x,y,s,col in pts: c.drawPath(path(*[(x+(s if h%2==0 else s*.45)*math.sin(h*math.pi/5),y-(s if h%2==0 else s*.45)*math.cos(h*math.pi/5)) for h in range(10)]),P(col))
s=skia.Surface(800,800);c=s.getCanvas()
c.drawRect(skia.Rect.MakeWH(800,800),skia.Paint(Shader=skia.GradientShader.MakeRadial((400,420),560,[C(255,232,110),C(255,176,40)])))
munch(c,400,440,1.12,.86,(0,.9)); ball(c,'blaze',290,500,100,0,-.15,mood='scared',look=(.2,-.8),t=.15); ball(c,'sprout',505,520,92,0,.12,mood='scared',look=(-.2,-.8),t=.3)
s.makeImageSnapshot().save('avatar.png')
W,H=2560,1440; s=skia.Surface(W,H);c=s.getCanvas()
c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,H)],[C(150,214,242),C(120,190,232)])))
for y in range(0,H,150):
    for x in range(0,W+150,150): c.drawCircle(x+(75 if (y//150)%2 else 0),y+60,20,P(0xffffffff,a=50))
munch(c,1280,330,1.25,.35,(0,.8),t=.4)
q=skia.Rect.MakeXYWH(-10,862,W+20,34); c.drawRect(q,P(C(255,214,60))); c.save(); c.clipRect(q)
for k in range(-1,40): c.drawPath(path((k*70,860),(k*70+34,860),(k*70+14,898),(k*70-20,898)),P(OUT))
c.restore(); c.drawRect(q,P(OUT,7))
for x,y,t in((1280,690,'BALL RIVALS'),): 
    text(c,t,x,y-26,138,C(255,226,70),34); text(c,t,x,y-26,138,C(255,226,70))
text(c,'8 BALLS. 1 MONSTER. LAST ONE OUT GETS EATEN.',1280,728,44,0xffffffff,14)
xs=[745,885,1025,1165,1395,1535,1675,1815]
for n,x,m in zip(['blaze','splash','boulder','zip','duchess','sprout','boo','patch'],xs,['calm','happy','calm','happy','calm','scared','scared','calm']): ball(c,n,x,818,44,0,0,mood=m,look=(0,-.6),t=.2)
for n,x in(('zip',120),('boo',330),('blaze',520),('sprout',2040),('boulder',2240),('duchess',2440)): ball(c,n,x,762,98,0,.1,mood='happy' if x<1280 else 'scared',look=(-.4,-.4),t=.2)
s.makeImageSnapshot().save('banner.png')
s=skia.Surface(150,150);c=s.getCanvas();c.clear(0); ball(c,'sprout',75,88,54,mood='happy'); s.makeImageSnapshot().save('watermark.png')
