from art import *
s=skia.Surface(1080,1100);c=s.getCanvas();c.clear(C(150,205,235))
for j,m in enumerate(('calm','happy','scared','hurt')):
    for i,n in enumerate(COL): ball(c,n,90+i*128,110+j*150,52,.4,0,mood=m,look=(.5,.3),t=.1)
munch(c,280,850,.6,.05); munch(c,800,850,.6,1)
s.makeImageSnapshot().save('t.png')
