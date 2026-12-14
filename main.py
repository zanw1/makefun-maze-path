import os
T=bytes(48 if b in (35,10) else 49 for b in range(256))
U=bytes(1 if b>35 else 0 for b in range(256))
def cell(g,w,s,e,base=0,blocked=-1):
 if blocked>=0:g[blocked]=35
 g[s]=35;f=[s];d=base
 while f:
  d+=1;n=[];ap=n.append
  for p in f:
   q=p-1
   if g[q]>35:g[q]=35;ap(q)
   q=p+1
   if g[q]>35:g[q]=35;ap(q)
   q=p-w
   if g[q]>35:g[q]=35;ap(q)
   q=p+w
   if g[q]>35:g[q]=35;ap(q)
  if g[e]==35:return d
  f=n
 return -1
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
   j=seg.translate(U).find(1)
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
def mono(raw,R,C,w,sr,sc,gr,gc):
 dr=1 if gr>=sr else -1;dc=gc>=sc
 t=raw.translate(T);reach=0;r=sr
 while True:
  rb=int(t[r*w:r*w+C][::-1],2) if dc else int(t[r*w:r*w+C],2)
  seed=(1<<(sc if dc else C-1-sc)) if r==sr else reach&rb
  if not seed:return False
  reach=seed|(rb&~(rb+seed))
  if r==gr:return bool(reach&(1<<(gc if dc else C-1-gc)))
  r+=dr
def separator(raw,R,C,w,sr,sc,gr,gc):
 for r in range(min(sr,gr)+1,max(sr,gr)):
  row=raw[r*w:r*w+C]
  if row.count(35)==C-1:
   gc2=row.translate(U).find(1)
   if mono(raw,R,C,w,sr,sc,r,gc2) and mono(raw,R,C,w,gr,gc,r,gc2):
    return abs(sr-r)+abs(sc-gc2)+abs(gr-r)+abs(gc-gc2)
 return None
def parity(raw,R,C,w,s,e):
 a=(w-1)//2;b=a+1;total=R*w;t=raw.translate(T)
 rev=total%2==0 and s//2>total//4
 if rev:
  free=[int(t[0::2],2),int(t[1::2],2)]
  f=1<<(total//2-1-s//2);target=1<<(total//2-1-e//2)
 else:
  free=[int(t[0::2][::-1],2),int(t[1::2][::-1],2)]
  f=1<<(s//2);target=1<<(e//2)
 cur=s&1;gp=e&1;free[cur]^=f;d=0
 while f:
  nxt=cur^1;tt=f|(f<<b)
  f=(((tt>>1)|(tt>>b)) if (cur==0)!=rev else (tt|(tt>>a)))&free[nxt]
  d+=1
  if nxt==gp and f&target:return d
  if not f:return -1
  if d==64 and f.bit_count()<6:return None
  if d>=4000:return None
  free[nxt]^=f;cur=nxt
 return -1
def solve(raw,R,C):
 w=C+1;s=raw.find(83);e=raw.find(69)
 sr,sc=divmod(s,w);gr,gc=divmod(e,w);walls=raw.count(35)
 if walls==0:return abs(sr-gr)+abs(sc-gc)
 for p,r,c in ((s,sr,sc),(e,gr,gc)):
  if ((c==0 or raw[p-1]==35) and (c==C-1 or raw[p+1]==35)
      and (r==0 or raw[p-w]==35) and (r==R-1 or raw[p+w]==35)):return -1
 cells=R*C
 if cells>=4096:
  if walls*10<=cells and mono(raw,R,C,w,sr,sc,gr,gc):return abs(sr-gr)+abs(sc-gc)
  if walls*10>cells and walls*4<=cells:
   ans=separator(raw,R,C,w,sr,sc,gr,gc)
   if ans is not None:return ans
  if walls*5>=cells*2:
   g=bytearray(b"#"*w+raw+b"#"*w)
   ans,p,prev,walked=walk(g,w,R,C,s+w,e+w,((gr,gc),))
   if ans is not None:return ans
   if walked>=2000:return cell(g,w,p,e+w,walked,prev)
   ans=lattice(raw,R,C,w,s,e)
   if ans is not None:return ans
   if walls*100>=cells*49:
    ans=junction(raw,R,C,w,s,e)
    if ans is not None:return ans
  if C%2==0:
   ans=parity(raw,R,C,w,s,e)
   if ans is not None:return ans
 g=bytearray(b"#"*w+raw+b"#"*w)
 return cell(g,w,s+w,e+w)
indir=os.environ.get("MAKEFUN_INPUT_DIR","/input")
outdir=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
name=[n for n in os.listdir(indir) if n.endswith(".in")][0]
with open(indir+"/"+name,"rb") as fh:data=fh.read()
nl=data.index(10);head=data[:nl].split()
answer=solve(data[nl+1:],int(head[0]),int(head[1]))
with open(outdir+"/"+name[:-3]+".out","wb") as fh:fh.write(str(answer).encode()+b"\n")
