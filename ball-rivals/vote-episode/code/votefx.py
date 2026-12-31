"""Vote special: risk percentages, shield roll, shield bubble, broken teeth, rules card."""
import math, random
from art import *
GREEN=C(110,235,130); RED=C(255,96,100); YEL=C(255,226,70)
def pct(o,n): return round(100*o.get(n,0))
def ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def back(x): return 0 if x<=0 else 1+2.7*(min(1,x)-1)**3+1.7*(min(1,x)-1)**2
def risk(c,odds,last,f,k,i,ORDER):
    """row under the league bar: share of simulated runs in which each ball is the one caught in this room"""
    if not odds: return
    hi=max(odds.values()); u=ease(f/20)
    for q,n in enumerate(ORDER):
        if n in odds and not(k>=46 and n==last): text(c,'<1%' if odds[n]<.005 else f'{round(100*odds[n]*u)}%',66+59+q*118.5,230,40,RED if odds[n]==hi else 0xffffffff)
    text(c,'CHANCE TO BE CAUGHT',540,58,40,YEL if i<2 else 0xffffffff,11)
def needle(kr,h,stop):
    """needle position 0..1 while the roll runs; slows down and rests on stop"""
    u=max(0,min(1,(kr-4)/(14+h))); return .5-.5*math.cos(math.acos(1-2*stop)+17*(1-u)**2.2)
ZONE=(.62,.18,.70,.44,.30,.76,.12,.55)
def roll(c,n,kr,k,h,i,sv,share,stop,ball):
    if k>=44: return
    q=back((kr-1)/8)*(1-ease((k-38)/6))
    if q<=0: return
    done=kr>=18+h; z=ZONE[i]; c.save(); c.translate(540,1390); c.scale(q,q); R=skia.Rect.MakeXYWH(-440,-120,880,240)
    c.drawRoundRect(R,46,46,P(C(38,26,56),a=240)); c.drawRoundRect(R,46,46,P((GREEN if sv else RED) if done else YEL,9))
    if done: text(c,'SHIELD!' if sv else 'NO SHIELD',0,-38,78,GREEN if sv else RED)
    else: text(c,f'SHIELD CHANCE {share}%',0,-42,64,0xffffffff)
    b=skia.Rect.MakeXYWH(-390,10,780,64); c.drawRoundRect(b,20,20,P(C(120,40,66))); w=780*share/100; x0=-390+780*(z-share/200)
    c.drawRect(skia.Rect.MakeXYWH(x0,10,w,64),P(GREEN)); c.drawRoundRect(b,20,20,P(0xffffffff,6))
    X=-390+780*needle(kr,h,stop); c.drawPath(path((X-20,-8),(X+20,-8),(X+5,34),(X+5,92),(X-5,92),(X-5,34)),P(OUT,12)); c.drawPath(path((X-20,-8),(X+20,-8),(X+5,34),(X+5,92),(X-5,92),(X-5,34)),P(0xffffffff)); c.restore()
def shield(c,x,y,r,k,t,back=False):
    q=1+2.7*(min(1,(k-20)/8)-1)**3+1.7*(min(1,(k-20)/8)-1)**2; a=1-ease((k-112)/14); R=r*1.5*q*(1+(.10*math.sin(k*1.4)*math.exp(-(k-46)/7) if k>=46 else 0))
    if a<=0 or R<=0: return
    if back: c.drawCircle(x,y,R*1.12,P(C(120,220,255),a=int(70*a))); return
    c.drawCircle(x,y,R,skia.Paint(AntiAlias=True,Alphaf=a,Shader=skia.GradientShader.MakeRadial((x,y),R,[C(150,230,255) & 0x00ffffff,(C(150,230,255)&0x00ffffff)|0x30000000,(C(110,210,255)&0x00ffffff)|0xa0000000],[0,.65,1])))
    c.drawCircle(x,y,R,P(OUT,11,a=int(255*a))); c.drawCircle(x,y,R,P(C(120,225,255),6,a=int(255*a)))
    c.save(); c.translate(x,y); c.drawArc(skia.Rect.MakeXYWH(-R*.78,-R*.78,R*1.56,R*1.56),200,50,False,P(0xffffffff,9,a=int(220*a))); c.restore()
def teeth(c,x,y,d):
    if d<0: return
    if d<16:
        u=d/16; rg=random.Random(4)
        for q in range(12): b=rg.uniform(0,6.28); a0=80+190*u; c.drawLine(x+a0*math.cos(b),y+a0*math.sin(b),x+(a0+70*(1-u))*math.cos(b),y+(a0+70*(1-u))*math.sin(b),P(YEL,11*(1-u)+1))
    for q,(vx,vy,w) in enumerate(((-330,-560,9),(260,-640,-11),(420,-380,7))):
        s=d/60; X=x+vx*s; Y=y-60+vy*s+750*s*s; c.save(); c.translate(X,Y); c.rotate(d*w); c.scale(1.6,1.6); shape(c,path((-17,-22),(17,-22),(2,26)),0xfffffbee,4); c.restore()
def card(c,q,f,ball,t,L,ORDER):
    if q<=0: return
    c.save(); c.translate(540,690); c.scale(q,q); R=skia.Rect.MakeXYWH(-460,-530,920,1060); c.drawRoundRect(R,46,46,P(C(48,34,72))); c.drawRoundRect(R,46,46,P(YEL,9))
    z=1+.025*math.sin(t*6); c.save(); c.translate(0,-425); c.scale(z,z); text(c,L[0],0,0,92,YEL); c.restore(); text(c,L[1],0,-342,54,0xffffffff)
    for k,n in enumerate(ORDER):
        x=-324+(k%4)*216; y=-225+(k//4)*190; hop=max(0,math.sin(t*5-k*.8))*16; ball(c,n,x,y-hop,46,mood='happy' if (f//24)%8==k else 'calm',t=t); text(c,n.upper(),x,y+86,36,0xffffffff)
    u=ease((f-40)/45); text(c,L[2],0,150,46,0xffffffff)
    b=skia.Rect.MakeXYWH(-390,180,780,62); c.drawRoundRect(b,20,20,P(C(120,40,66))); c.save(); c.clipRect(skia.Rect.MakeXYWH(-390,170,780*.3*u,90)); c.drawRoundRect(b,20,20,P(GREEN)); c.restore(); c.drawRoundRect(b,20,20,P(0xffffffff,6)); text(c,L[3],0,300,46,GREEN)
    text(c,L[4],0,388,44,0xffffffff); text(c,L[5],0,470,48,YEL); c.restore()
def dizzy(c,x,y,s,t,a):
    """stars circling his head after the hit"""
    for q in range(5):
        b=t*7+q*1.2566; X=x+210*s*math.cos(b); Y=y+46*s*math.sin(b); z=(1+.25*math.sin(b))*30*a
        if z<1: continue
        p=path(*[((z if h%2==0 else z*.45)*math.sin(h*math.pi/5)+X,-(z if h%2==0 else z*.45)*math.cos(h*math.pi/5)+Y) for h in range(10)]); c.drawPath(p,P(YEL)); c.drawPath(p,P(OUT,5))
