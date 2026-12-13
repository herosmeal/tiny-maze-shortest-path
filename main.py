import os
f=os.listdir("/input")[0];a=open('/input/'+f).read().split()[1:];h=open('/output/'+f[:-2]+'out','w')
while a:
 r,c=map(int,a[:2]);g='#'.join(a[2:r+2])+'#'*-~c;a=a[r+2:];q={g.index('S')};e=g.index('E');v=q;d=0
 while q and e not in q:q={x+o for x in q for o in(-1,1,~c,-~c)if g[x+o]!='#'}-v;v|=q;d+=1
 h.write(f'{d if e in q else-1}\n')