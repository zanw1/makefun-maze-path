T=b"0"*36+b"1"*220
def solve(raw,R,C,w,s,e):
 sr,sc=divmod(s,w);gr,gc=divmod(e,w);M=abs(sr-gr)+abs(sc-gc)
 if abs(sr-gr)<=40:
  lo=max(0,min(sr,gr)-40);hi=min(R,max(sr,gr)+41)
  if hi-lo<R:
   ans=core(raw[lo*w:hi*w],hi-lo,C,w,s-lo*w,e-lo*w,M)
   if ans is not None and 0<=ans<=M+82:return ans
 elif abs(sc-gc)<=40:
  lo=max(0,min(sc,gc)-40);hi=min(C,max(sc,gc)+42)
  if (hi-lo)%2:
   if lo>0:lo-=1
   else:hi+=1
  if hi-lo<C:
   nw=hi-lo+1
   sub=b"\n".join(raw[r*w+lo:r*w+hi] for r in range(R))+b"\n"
   ans=core(sub,R,hi-lo,nw,sr*nw+sc-lo,gr*nw+gc-lo,M)
   if ans is not None and 0<=ans<=M+82:return ans
 return core(raw,R,C,w,s,e,M)
def core(raw,R,C,w,s,e,M):
 a=(w-1)//2;b=a+1;total=R*w;t=raw.translate(T)
 rev=total%2==0 and s//2>total//4
 if rev:
  free=[int(t[0::2],2),int(t[1::2],2)]
  f=1<<(total//2-1-s//2);target=1<<(total//2-1-e//2)
 else:
  free=[int(t[-2::-2] if total%2==0 else t[-1::-2],2),
        int(t[-1::-2] if total%2==0 else t[-2::-2],2)]
  f=1<<(s//2);target=1<<(e//2)
 cur=s&1;gp=e&1;d=0;hist=f
 # first-layer shift pair (x,y): g=f|(f<<x); f=(g|(g>>y))&free[next]
 if (cur==0)!=rev:x,y=a,b
 else:x,y=b,a
 f0,f1=free[cur],free[cur^1]
 while f:
  g=f|(f<<x);f=(g|(g>>y))&f1;d+=1
  if d>=M and (d&1)==(M&1) and f&target:return d
  g=f|(f<<y);f=(g|(g>>x))&f0;d+=1
  if d>=M and (d&1)==(M&1) and f&target:return d
  if f==hist:return -1
  if d==64 and (f^hist).bit_count()<6:return None
  if d>=4000:return None
  hist=f
 return -1
