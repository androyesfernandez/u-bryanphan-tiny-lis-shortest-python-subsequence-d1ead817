import bisect,glob
f,=glob.glob('/input/*')
w=open('/output'+f[6:-2]+'out','w')
for r in[*open(f)][2::2]:
 t=[]
 for x in map(int,r.split()):t[(i:=bisect.bisect(t,x-1)):i+1]=x,
 print(len(t),file=w)