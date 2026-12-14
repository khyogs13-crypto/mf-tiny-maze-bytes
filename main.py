from glob import*;f=glob('/input/*')[0];a=open(f).read().split()[1:];o=''
while a:
 r,c=map(int,a[:2]);w=c+1;s='#'*w+'#'.join(a[2:r+2])+'#'*w;a=a[r+2:];x=s.index;q={x('S')};e=x('E');seen=q;d=0
 while q and e not in q:
  q={p+n for p in q for n in(1,-1,w,-w)if s[p+n]>'#'}-seen;seen|=q;d+=1
 o+=f'{d if q else-1}\n'
open('/output/'+f[7:-2]+'out','w').write(o)