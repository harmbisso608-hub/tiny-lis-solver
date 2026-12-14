from bisect import*
from glob import*
i=glob('/input/*')[0]
a=iter(map(int,open(i).read().split()))
o=[]
for _ in[0]*next(a,0):
 t=[]
 for x in[next(a)for _ in[0]*next(a)]:
  j=bisect_left(t,x);t[j:j+1]=x,
 o+=str(len(t)),
open(i.replace('in','out',1)[:-2]+'out','w').write('\n'.join(o))
