D=__file__.rsplit("/",1)[0]+"/"
def solve(g,gt,w,R,C,S,E,walk,p0,prev0,d0,raw,s,e):
 sr,sc=divmod(s,w);gr,gc=divmod(e,w)
 if sr&1==gr&1 and sc&1==gc&1:
  for r in range(1-(sr&1),R,2):
   if 46 in raw[r*w+1-(sc&1):r*w+C:2]:break
  else:
   d={"D":D,"__file__":D+"lattice.py"};exec(open(D+"lattice.py","rb").read(),d);a=d["solve"](raw,R,C,w,s,e)
   if a:return a
 dist={p0:d0};prev={p0:prev0};done=set();edges=set();total=0
 while 1:
  p=-1;best=99999
  for q,d in dist.items():
   if q not in done and d<best:best=d;p=q
  if p<0:return-1
  if p==E:return best
  done.add(p)
  if len(done)>200:return
  for step in-1,1,-w,w:
   q=p+step
   if g[q]<=35 or q==prev[p]or(p,step)in edges:continue
   ans,node,pv,walked=walk(g,gt,w,q,E,p)
   edges.add((p,step));total+=walked+1
   if total>90000:return
   if pv>=0 and node!=pv:edges.add((node,pv-node))
   if ans is not None and ans<0:continue
   nd=best+1+walked
   if nd<dist.get(node,99999):dist[node]=nd;prev[node]=pv
