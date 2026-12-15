T=b"0"*36+b"1"*220
def mono(rows,C,sr,sc,gr,gc):
 dr=1 if gr>=sr else -1;dc=gc>=sc;reach=0;r=sr
 while 1:
  rb=rows[r];seed=(1<<(sc if dc else C-1-sc))if r==sr else reach&rb
  if not seed:return 0
  reach=seed|(rb&~(rb+seed))
  if r==gr:return reach&(1<<(gc if dc else C-1-gc))
  r+=dr
def solve(raw,R,C,w,s,e,gr,gc,cell,walls):
 sr,sc=divmod(s,w);M=abs(sr-gr)+abs(sc-gc)
 a,b=min(sc,gc),max(sc,gc);c,d=min(sr,gr),max(sr,gr)
 for cr,cc in((sr,gc),(gr,sc)):
  if raw.find(35,cr*w+a,cr*w+b+1)<0 and raw[c*w+cc:d*w+cc+1:w].find(35)<0:return M
 cache={};t=[]
 def rows(dc,lo,hi):
  k=dc,lo,hi
  if k not in cache:
   if not t:t.append(raw.translate(T))
   u=t[0];cache[k]=[int(u[r*w+lo:r*w+hi+1][::-1]if dc else u[r*w+lo:r*w+hi+1],2)for r in range(R)]
  return cache[k]
 def go(r1,c1,r2,c2):
  lo,hi=min(c1,c2),max(c1,c2)
  return mono(rows(c2>=c1,lo,hi),hi-lo+1,r1,c1-lo,r2,c2-lo)
 if walls*10<=R*C:
  if go(sr,sc,gr,gc):return M
 else:
  needle=b"#"*max(8,(C-1)//2);i=raw.find(needle,(c+1)*w,d*w)
  while i>=0:
   r=i//w;row=raw[r*w:r*w+C]
   if row.count(35)==C-1:
    g2=row.find(46)
    if g2>=0 and go(sr,sc,r,g2)and go(gr,gc,r,g2):
     return abs(sr-r)+abs(sc-g2)+abs(gr-r)+abs(gc-g2)
   i=raw.find(needle,(r+1)*w,d*w)
 return None
