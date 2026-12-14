T=b"0"*36+b"1"*220
def adv(g,w,R,C,p,step,caps):
 r,c=divmod(p,w);r-=1
 lim=C-1-c if step==1 else c if step==-1 else R-1-r if step==w else r
 perp=w if step in (1,-1) else 1;a=lim
 for off in (0,perp,-perp):
  lo=p+step+off;hi=p+step*(lim+1)+off
  seg=g[lo:hi if hi>=0 else None:step]
  if off==0:
   for ch in (35,10):
    j=seg.find(ch)
    if 0<=j<a:a=j
  else:
   j=seg.translate(T).find(49)
   if 0<=j and j+1<a:a=j+1
 for cr,cc in caps:
  if step==1 and cr==r and c<cc<c+a:a=cc-c
  elif step==-1 and cr==r and c-a<cc<c:a=c-cc
  elif step==w and cc==c and r<cr<r+a:a=cr-r
  elif step==-w and cc==c and r-a<cr<r:a=r-cr
 return a
def walk(g,w,R,C,s,e,caps,prev=-1,stop=None):
 p=s;d=0;it=0
 while True:
  if p==e or (stop is not None and p in stop):return d,p,prev,d
  nxt=-1;cnt=0
  for q in (p-1,p+1,p-w,p+w):
   if q!=prev and g[q]>35:cnt+=1;nxt=q
  if cnt==0:return -1,p,prev,d
  if cnt>1 or it>=4000:return None,p,prev,d
  it+=1;step=nxt-p;a=adv(g,w,R,C,p,step,caps)
  if a>=1:prev=p+step*(a-1);p+=step*a;d+=a
  else:prev,p=p,nxt;d+=1
def lattice(raw,R,C,w,s,e):
 sr,sc=divmod(s,w);gr,gc=divmod(e,w)
 if sr%2==0 or sc%2==0 or gr%2==0 or gc%2==0:return None
 for r in range(0,R,2):
  if max(raw[r*w:r*w+C:2])>35:return None
 g=bytearray(b"#"*w+raw+b"#"*w);s+=w;e+=w;g[s]=35;f=[s];d=0;w2=w*2
 while f:
  d+=2;n=[];ap=n.append
  for p in f:
   if g[p-1]>35 and g[p-2]>35:g[p-2]=35;ap(p-2)
   if g[p+1]>35 and g[p+2]>35:g[p+2]=35;ap(p+2)
   if g[p-w]>35 and g[p-w2]>35:g[p-w2]=35;ap(p-w2)
   if g[p+w]>35 and g[p+w2]>35:g[p+w2]=35;ap(p+w2)
  if g[e]==35:return d
  f=n
 return -1
def junction(raw,R,C,w,s,e):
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
def solve(raw,R,C,w,s,e,gr,gc,cell):
 g=bytearray(b"#"*w+raw+b"#"*w)
 ans,p,prev,walked=walk(g,w,R,C,s+w,e+w,((gr,gc),))
 if ans is not None:return ans
 if walked>=2000:return cell(g,w,p,e+w,walked,prev)
 ans=lattice(raw,R,C,w,s,e)
 if ans is not None:return ans
 return junction(raw,R,C,w,s,e)
