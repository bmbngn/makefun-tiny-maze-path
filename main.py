import os;f=os.listdir('/input')[0];t=open('/input/'+f).read().split()[1:];h=open('/output/'+f[:-2]+'out','w')
while t:
 R,C=map(int,t[:2]);w=C+1;g='#'*w+'#'.join(t[2:2+R])+'#'*w;t=t[2+R:];s=g.find('S');q=[s];d={s:0}
 for x in q:
  for u in x-w,x+w,x-1,x+1:
   if g[u]!='#'and u not in d:d[u]=d[x]+1;q+=u,
 print(d.get(g.find('E'),-1),file=h)
