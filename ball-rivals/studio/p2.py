from sim import *; import json,collections
s=json.load(open('ep01.json')); balls={n:(XL+68+k*117,gate_y(0)-62,0,0,0,0) for k,n in enumerate(s['start'])}
for i,sd in enumerate((314,770,882)):
    R=run((i,balls,sd,True,TAIL)); balls=R['end']; print(i,R['last'],{n:(round(v[0]),round(v[1]-gate_y(i+1))) for n,v in balls.items()})
r=[run((3,balls,s,False,0)) for s in range(40)]; print(collections.Counter(x['last'] if x else None for x in r))
R=None
