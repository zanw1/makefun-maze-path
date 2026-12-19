T=b"0"*36+b"1"*220
def solve(raw,R,C,w,s,e,q=0):
 sr,sc=divmod(s,w);gr,gc=divmod(e,w);M=abs(sr-gr)+abs(sc-gc);m=28+(q>.25)*4;k=M+2*m+3
 if C&1:return
 lo=max(0,min(sr,gr)-m);hi=min(R,max(sr,gr)+m+2)
 if hi-lo>=R:return
 raw=raw[lo*w:hi*w];R,s,e=hi-lo,(sr-lo)*w+sc,(gr-lo)*w+gc
 t=raw.translate(T);n=len(raw);p=n&1
 f=int(t[1-p::2],2),int(t[p::2],2);a,b=n-1-s,n-1-e
 if a>b:a,b=b,a
 c=a&1;x=C//2+c;y=C+1-x;u,v=f[c],f[1-c];f=1<<(a//2);g=1<<(b//2);d=0;h=f
 if M&1:
  f|=f<<x;f|=f>>y;f&=v;d=1
  if M==1:return 1
  x,y=y,x;u,v=v,u
 while f:
  f|=f<<x;f|=f>>y;f&=v
  f|=f<<y;f|=f>>x;f&=u;d+=2
  if d>=M and f&g:return d if d<k else None
  if d&15<2:
   if f==h or d>=k:return
   h=f
