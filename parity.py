T=b"0"*36+b"1"*220
def solve(raw,R,C,w,s,e,*a):
 if C&1:return
 sr,sc=divmod(s,w);gr,gc=divmod(e,w);M=abs(sr-gr)+abs(sc-gc)
 if abs(sr-gr)<41:
  lo=max(0,min(sr,gr)-40);hi=min(R,max(sr,gr)+41);lo-=(hi-lo)&1 and lo>0;hi+=(hi-lo)&1 and hi<R
  if hi-lo<R:
   n=hi-lo;a=core(b"\n".join(raw[lo*w+c:hi*w:w]for c in range(C))+b"\n",n,n+1,sc*(n+1)+sr-lo,gc*(n+1)+gr-lo,M)
   if a and 0<a<M+83:return a
 elif abs(sc-gc)<41:
  lo=max(0,min(sc,gc)-40);hi=min(C,max(sc,gc)+42);lo-=(hi-lo)&1 and lo>0;hi+=(hi-lo)&1 and hi<C
  if hi-lo<C:
   n=hi-lo;a=core(b"\n".join(raw[r*w+lo:r*w+hi]for r in range(R))+b"\n",n,n+1,sr*(n+1)+sc-lo,gr*(n+1)+gc-lo,M)
   if a and 0<a<M+83:return a
 return core(raw,C,w,s,e,M)
def core(raw,C,w,s,e,M):
 t=raw.translate(T);total=len(raw);p=total&1
 f=[int(t[1-p::2],2),int(t[p::2],2)];js,je=total-1-s,total-1-e
 if js>je:js,je=je,js
 cur=js&1;x,y=C//2+cur,C//2+1-cur;f0,f1=f[cur],f[cur^1]
 f=1<<(js//2);target=1<<(je//2);d=0;hist=f
 while f:
  g=f|(f<<x);f=(g|(g>>y))&f1;d+=1
  if d>=M and d&1==M&1 and f&target:return d
  x,y=y,x;f0,f1=f1,f0
  if d&15<1:
   if f==hist:return-1
   if d>3999:return
   hist=f
 return-1
