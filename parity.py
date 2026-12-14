T=b"0"*36+b"1"*220
def parity(raw,R,C,w,s,e):
 sr,sc=divmod(s,w);gr,gc=divmod(e,w);M=abs(sr-gr)+abs(sc-gc)
 if abs(sr-gr)<=40:
  lo=max(0,min(sr,gr)-40);hi=min(R,max(sr,gr)+41)
  if hi-lo<R:
   ans=core(raw[lo*w:hi*w],hi-lo,C,w,s-lo*w,e-lo*w)
   if ans is not None and 0<=ans<=M+82:return ans
 elif abs(sc-gc)<=40:
  lo=max(0,min(sc,gc)-40);hi=min(C,max(sc,gc)+42)
  if (hi-lo)%2:hi-=1
  if hi-lo<C:
   nw=hi-lo+1
   sub=b"\n".join(raw[r*w+lo:r*w+hi] for r in range(R))+b"\n"
   ans=core(sub,R,hi-lo,nw,sr*nw+sc-lo,gr*nw+gc-lo)
   if ans is not None and 0<=ans<=M+82:return ans
 return core(raw,R,C,w,s,e)
def core(raw,R,C,w,s,e):
 a=(w-1)//2;b=a+1;total=R*w;t=raw.translate(T)
 rev=total%2==0 and s//2>total//4
 if rev:
  free=[int(t[0::2],2),int(t[1::2],2)]
  f=1<<(total//2-1-s//2);target=1<<(total//2-1-e//2)
 else:
  free=[int(t[0::2][::-1],2),int(t[1::2][::-1],2)]
  f=1<<(s//2);target=1<<(e//2)
 cur=s&1;gp=e&1;d=0;hist=[0,0];hist[cur]=f
 while f:
  nxt=cur^1;tt=f|(f<<b)
  f=(((tt>>1)|(tt>>b)) if (cur==0)!=rev else (tt|(tt>>a)))&free[nxt]
  d+=1
  if nxt==gp and f&target:return d
  if f==hist[nxt]:return -1
  if d==64 and (f^hist[nxt]).bit_count()<6:return None
  if d>=4000:return None
  hist[nxt]=f;cur=nxt
 return -1
