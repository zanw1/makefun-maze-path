T=b"0"*36+b"1"*220
def solve(raw,R,C,w,s,e,q=0):
 if C&1:return
 sr,sc=divmod(s,w);gr,gc=divmod(e,w);M=abs(sr-gr)+abs(sc-gc)
 if q>=0:
  if abs(sc-gc)<33:
   lo=max(0,min(sc,gc)-32);hi=min(C,max(sc,gc)+34);lo-=(hi-lo)&1 and lo>0;hi+=(hi-lo)&1 and hi<C
   if hi-lo<C:
    n=hi-lo;a=solve(b"\n".join(raw[r*w+lo:r*w+hi]for r in range(R))+b"\n",R,n,n+1,sr*(n+1)+sc-lo,gr*(n+1)+gc-lo,-1)
    if a and 0<a<M+67:return a
  elif abs(sr-gr)<33:
   lo=max(0,min(sr,gr)-32);hi=min(R,max(sr,gr)+34)
   if hi-lo<R:
    a=solve(raw[lo*w:hi*w],hi-lo,C,w,(sr-lo)*w+sc,(gr-lo)*w+gc,-1)
    if a and 0<a<M+67:return a
 t=raw.translate(T);n=len(raw);p=n&1
 f=[int(t[1-p::2],2),int(t[p::2],2)];a,b=n-1-s,n-1-e
 if a>b:a,b=b,a
 c=a&1;x,y=C//2+c,C//2+1-c;u,v=f[c],f[c^1];f=1<<(a//2);g=1<<(b//2);d=0;h=f
 while f:
  q=f|(f<<x);f=(q|(q>>y))&v;d+=1
  if d>=M and d&1==M&1 and f&g:return d
  x,y=y,x;u,v=v,u
  if d&15<1:
   if f==h:return-1
   if d>3999:return
   h=f
 return-1
