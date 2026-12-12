from bisect import*
import os
p='/input/'+os.listdir('/input')[0]
d=list(map(int,open(p).read().split()));i=1;r=[]
for _ in[0]*d[0]:
 n=d[i];i+=1;t=[]
 for x in d[i:i+n]:
  j=bisect_left(t,x)
  if j<len(t):t[j]=x
  else:t+=x,
 i+=n;r+=len(t),
open('/output/'+p[7:-3]+'.out','w').write('\n'.join(map(str,r)))
