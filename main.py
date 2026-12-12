from bisect import*;from os import*
f=listdir('/input')[0]
d=[*map(int,open('/input/'+f).read().split())];i=1;r=()
while i<len(d):
 n=d[i];i+=1;t=[]
 for x in d[i:i+n]:j=bisect_left(t,x);t[j:j+1]=x,
 i+=n;r+=len(t),
open('/output/'+f[:-3]+'.out','w').write('\n'.join(map(str,r)))
