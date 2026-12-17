T=b"\0"*36+b"\xff"*220
def solve(raw,R,C,w,s,e,q):
 sr,sc=divmod(s,w);gr,gc=divmod(e,w);M=abs(sr-gr)+abs(sc-gc)
 a,b=min(sc,gc),max(sc,gc);c,d=min(sr,gr),max(sr,gr)
 for cr,cc in((sr,gc),(gr,sc)):
  if raw.find(35,cr*w+a,cr*w+b+1)<0 and raw[c*w+cc:d*w+cc+1:w].find(35)<0:return M
 t=raw.translate(T)
 def go(r1,c1,r2,c2):
  if c2>c1:r1,c1,r2,c2=r2,c2,r1,c1
  dr=1 if r2>=r1 else-1;reach=0;r=r1
  while 1:
   rb=int.from_bytes(t[r*w+c2:r*w+c1+1],"big");seed=255 if r==r1 else reach&rb
   if not seed:return 0
   reach=seed|(rb&~(rb+seed))
   if r==r2:return reach>>8*(c1-c2)
   r+=dr
 if q<=.1:
  if go(sr,sc,gr,gc):return M
 else:
  needle=b"#"*max(8,(C-1)//2);i=raw.find(needle,(c+1)*w,d*w)
  while i>=0:
   r=i//w;row=raw[r*w:r*w+C]
   if row.count(35)==C-1:
    g=row.find(46)
    if g>=0 and go(sr,sc,r,g)and go(gr,gc,r,g):
     return abs(sr-r)+abs(sc-g)+abs(gr-r)+abs(gc-g)
   i=raw.find(needle,(r+1)*w,d*w)
