T=b"0"*36+b"1"*220
def junction(raw,R,C,w,s,e,walk):
 total=R*w;m=int(raw.translate(T),2)
 L=m<<1;Rt=m>>1;Up=m<<w;Dn=m>>w
 br=m&((L&Rt&(Up|Dn))|(Up&Dn&(L|Rt)))
 nodes=br|(m&(L^Rt^Up^Dn)&~br)|(1<<(total-1-s))|(1<<(total-1-e))
 if nodes.bit_count()>160:return None
 pos=[];base=0;cm=(1<<1024)-1
 while nodes:
  chunk=nodes&cm
  while chunk:
   lsb=chunk&-chunk;pos.append(total-base-lsb.bit_length()+w);chunk^=lsb
  nodes>>=1024;base+=1024
 idx={p:i for i,p in enumerate(pos)};nset=set(pos)
 g=bytearray(b"#"*w+raw+b"#"*w);caps=(divmod(s,w),divmod(e,w))
 adj=[[] for _ in pos];done=set()
 for p in pos:
  for step in (-1,1,-w,w):
   if g[p+step]<=35 or (p,step) in done:continue
   ln,q,prev,_=walk(g,w,R,C,p+step,e+w,caps,p,nset)
   if ln is None or ln<0:return None
   ln+=1;last=q-prev
   done.add((p,step));done.add((q,-last))
   adj[idx[p]].append((idx[q],ln))
   if q!=p:adj[idx[q]].append((idx[p],ln))
 src=idx[s+w];dst=idx[e+w];n=len(pos);dist=[10**18]*n;dist[src]=0;used=bytearray(n)
 for _ in range(n):
  u=-1;best=10**18
  for i in range(n):
   if not used[i] and dist[i]<best:best=dist[i];u=i
  if u<0 or u==dst:break
  used[u]=1
  for v,wt in adj[u]:
   if best+wt<dist[v]:dist[v]=best+wt
 return dist[dst] if dist[dst]<10**17 else -1
