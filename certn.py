T=b"\0"*36+b"\xff"*220
def solve(raw,R,C,w,s,e,q):
 sr,sc=divmod(s,w);gr,gc=divmod(e,w);M=abs(sr-gr)+abs(sc-gc)
 a,b=min(sc,gc),max(sc,gc);c,d=min(sr,gr),max(sr,gr)
 if raw.find(35,gr*w+a,gr*w+b+1)<0 and raw[c*w+sc:d*w+sc+1:w].find(35)<0:return M
 t=raw.translate(T);F=int.from_bytes
 def go(r1,c1,r2,c2):
  if c2>c1:r1,c1,r2,c2=r2,c2,r1,c1
  dr=w if r2>=r1 else-w;reach=255
  for base in range(r1*w,r2*w+dr,dr):
   rb=F(t[base+c2:base+c1+1],"big");seed=reach&rb
   if not seed:return 0
   reach=seed|(rb&~(rb+seed))
  return reach>>8*(c1-c2)
 needle=b"#"*(C//2);i=raw.find(needle,(c+1)*w,d*w)
 while i>=0:
  r=i//w;row=raw[r*w:r*w+C]
  if row.count(35)==C-1:
   g=row.find(46)
   if g>=0 and go(sr,sc,r,g)and go(gr,gc,r,g):
    return abs(sr-r)+abs(sc-g)+abs(gr-r)+abs(gc-g)
  i=raw.find(needle,(r+1)*w,d*w)
