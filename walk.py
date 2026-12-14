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
def ld(n):
 try:return __import__(n)
 except ImportError:return None
def solve(raw,R,C,w,s,e,gr,gc,cell):
 g=bytearray(b"#"*w+raw+b"#"*w)
 ans,p,prev,walked=walk(g,w,R,C,s+w,e+w,((gr,gc),))
 if ans is not None:return ans
 if walked>=2000:return cell(g,w,p,e+w,walked,prev)
 sr,sc=divmod(s,w)
 if sr&sc&gr&gc&1:
  m=ld("lattice")
  if m:
   ans=m.lattice(raw,R,C,w,s,e)
   if ans is not None:return ans
 m=ld("junction")
 if m:return m.junction(raw,R,C,w,s,e,walk)
 return None
