T=b"\0"*36+b"\xff"*220
def solve(raw,R,C,w,s,e,q=0):
 sr,sc=divmod(s,w);gr,gc=divmod(e,w);M=abs(sr-gr)+abs(sc-gc)
 a,b=min(sc,gc),max(sc,gc);c,d=min(sr,gr),max(sr,gr)
 if raw.find(35,gr*w+a,gr*w+b+1)<0 and raw[c*w+sc:d*w+sc+1:w].find(35)<0:return M
 t=raw.translate(T);F=int.from_bytes
 def go(r1,c1,r2,c2):
  if c2>c1:r1,c1,r2,c2=r2,c2,r1,c1
  dr=1 if r2>=r1 else-1;reach=0
  for r in range(r1,r2+dr,dr):
   rb=F(t[r*w+c2:r*w+c1+1],"big");seed=255 if r==r1 else reach&rb
   if not seed:return 0
   reach=seed|(rb&~(rb+seed))
  return reach>>8*(c1-c2)
 if go(sr,sc,gr,gc):return M
