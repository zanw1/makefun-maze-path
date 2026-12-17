T=b"0"*36+b"1"*220
def solve(raw,R,C,w,s,e,*a):
 if C&1:return
 sr,sc=divmod(s,w);gr,gc=divmod(e,w);M=abs(sr-gr)+abs(sc-gc)
 if abs(sr-gr)<41 and not R&1:
  raw=b"\n".join(raw[c:R*w:w]for c in range(C))+b"\n";R,C=C,R;w=C+1;sr,sc,gr,gc=sc,sr,gc,gr;s=sr*w+sc;e=gr*w+gc
 if abs(sc-gc)<41:
  lo=max(0,min(sc,gc)-40);hi=min(C,max(sc,gc)+42);lo-=(hi-lo)&1 and lo>0;hi+=(hi-lo)&1 and hi<C
  if hi-lo<C:
   n=hi-lo;a=core(b"\n".join(raw[r*w+lo:r*w+hi]for r in range(R))+b"\n",n,n+1,sr*(n+1)+sc-lo,gr*(n+1)+gc-lo,M)
   if a and 0<a<M+83:return a
 return core(raw,C,w,s,e,M)
def core(raw,C,w,s,e,M):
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
