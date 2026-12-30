import sim,random,collections
from multiprocessing import Pool
def f(a):
    lay,s,names=a; sim.LAY[:]=[lay]*7
    bl={n:(sim.XL+68+k*117,sim.gate_y(3)-62,0,0,0,0) for k,n in enumerate(random.Random(s).sample(names,len(names)))}
    r=sim.run((3,bl,s,False,0,'zip')); return lay,len(names),r and (r['last'],r['dur'],r['rob'])
J=[(l,s,n) for l in(7,8,9,10,11,1) for n in(sim.ORDER,['blaze','boulder']) for s in range(48)]
d=collections.defaultdict(list)
for l,n,r in Pool(4).imap_unordered(f,J,8): d[l,n].append(r)
for k,v in sorted(d.items()):
    ok=[x for x in v if x]; ds=sorted(x[1] for x in ok)
    print(k,'ok',len(ok),'/48 median',ds and round(ds[len(ds)//2],1),collections.Counter(x[0] for x in ok).most_common(4),'rob',sum(x[2]>-420 for x in ok))
