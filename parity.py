T=b"0"*36+b"1"*220
def mono(t,C,w,sr,sc,gr,gc):
 dr=1 if gr>=sr else -1;dc=gc>=sc;reach=0;r=sr
 while True:
  rb=int(t[r*w:r*w+C][::-1],2) if dc else int(t[r*w:r*w+C],2)
  seed=(1<<(sc if dc else C-1-sc)) if r==sr else reach&rb
  if not seed:return False
  reach=seed|(rb&~(rb+seed))
  if r==gr:return bool(reach&(1<<(gc if dc else C-1-gc)))
  r+=dr
def solve(raw,R,C,w,s,e,walls):
 sr,sc=divmod(s,w);gr,gc=divmod(e,w);cells=R*C;M=abs(sr-gr)+abs(sc-gc)
 if walls*4<=cells:
  lo_c,hi_c=min(sc,gc),max(sc,gc);lo_r,hi_r=min(sr,gr),max(sr,gr)
  for cr,cc in ((sr,gc),(gr,sc)):
   if raw[cr*w+lo_c:cr*w+hi_c+1].find(35)<0 and raw[lo_r*w+cc:hi_r*w+cc+1:w].find(35)<0:
    return M
  t=raw.translate(T)
  if walls*10<=cells:
   if mono(t,C,w,sr,sc,gr,gc):return M
  else:
   needle=b"#"*max(8,(C-1)//2);i=raw.find(needle,(lo_r+1)*w,hi_r*w)
   while i>=0:
    r=i//w;row=raw[r*w:r*w+C]
    if row.count(35)==C-1:
     gc2=row.find(46)
     if gc2>=0 and mono(t,C,w,sr,sc,r,gc2) and mono(t,C,w,gr,gc,r,gc2):
      return abs(sr-r)+abs(sc-gc2)+abs(gr-r)+abs(gc-gc2)
    i=raw.find(needle,(r+1)*w,hi_r*w)
 if C%2:return None
 return band(raw,R,C,w,s,e,sr,sc,gr,gc,M)
def band(raw,R,C,w,s,e,sr,sc,gr,gc,M):
 if abs(sr-gr)<=40:
  lo=max(0,min(sr,gr)-40);hi=min(R,max(sr,gr)+41)
  if hi-lo<R:
   ans=core(raw[lo*w:hi*w],hi-lo,C,w,s-lo*w,e-lo*w)
   if ans is not None and 0<=ans<=M+82:return ans
 elif abs(sc-gc)<=40:
  lo=max(0,min(sc,gc)-40);hi=min(C,max(sc,gc)+42)
  if (hi-lo)%2:
   if lo>0:lo-=1
   else:hi+=1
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
 cur=s&1;gp=e&1;d=0;hist=f
 while f:
  nxt=cur^1
  if (cur==0)!=rev:
   g=f|(f<<a);f=(g|(g>>b))&free[nxt]
  else:
   g=f|(f<<b);f=(g|(g>>a))&free[nxt]
  d+=1
  if nxt==gp and f&target:return d
  if (nxt==0)!=rev:
   g=f|(f<<a);f=(g|(g>>b))&free[cur]
  else:
   g=f|(f<<b);f=(g|(g>>a))&free[cur]
  d+=1
  if cur==gp and f&target:return d
  if f==hist:return -1
  if d==64 and (f^hist).bit_count()<6:return None
  if d>=4000:return None
  hist=f
 return -1
