import os;a=os.listdir('/input')[0];t=open('/input/'+a).read().split()[1:];o=open('/output/'+a[:-2]+'out','w')
while t:
 R,C=map(int,t[:2]);w=C+1;g='#'*w+'#'.join(t[2:2+R])+'#'*w;t=t[2+R:];d={g.find('S'):0};q=[*d]
 for x in q:
  for u in x-w,x+w,x-1,x+1:
   if u not in d and g[u]>'#':d[u]=1+d[x];q+=u,
 print(d.get(g.find('E'),-1),file=o)
