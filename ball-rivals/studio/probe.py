from sim import *; import collections,sys
names={3:['duchess','sprout','patch','boulder','boo'],4:['patch','sprout','boulder','boo'],5:['sprout','boulder','boo'],6:['sprout','boulder']}
pool=Pool(4)
for i,ns in names.items():
    b={n:(200+k*150,gate_y(i)-62,0,0,0,0) for k,n in enumerate(ns)}
    r=pool.map(run,[(i,b,s,False,0) for s in range(80)],4); ok=[x for x in r if x]
    print(i,len(ok),collections.Counter(x['last'] for x in ok),sorted(round(x['dur'],1) for x in ok)[::6])
