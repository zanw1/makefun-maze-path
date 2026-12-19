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
 if go(sr,sc,gr,gc):return M
