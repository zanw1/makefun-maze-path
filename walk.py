U=b"0"*46+b"1"+b"0"*22+b"1"+b"0"*13+b"1"+b"0"*172
def adv(gt,gs,w,R,C,p,step):
 r,c=divmod(p,w);r-=1
 if step==1:
  lim=C-1-c;a=lim;lo=p+1;hi=lo+lim
  j=gt.find(48,lo,hi)
  if 0<=j:a=j-lo
  j=gs.find(49,lo+w,hi+w)
  if 0<=j and j-lo-w+1<a:a=j-lo-w+1
  j=gs.find(49,lo-w,hi-w)
  if 0<=j and j-lo+w+1<a:a=j-lo+w+1
  return a
 lim=c if step==-1 else R-1-r if step==w else r
 perp=w if step==-1 else 1;a=lim
 lo=p+step;hi=p+step*(lim+1)
 j=gt[lo:hi if hi>=0 else None:step].find(48)
 if 0<=j<a:a=j
 lo+=perp;hi+=perp
 j=gs[lo:hi if hi>=0 else None:step].find(49)
 if 0<=j and j+1<a:a=j+1
 lo-=2*perp;hi-=2*perp
 j=gs[lo:hi if hi>=0 else None:step].find(49)
 if 0<=j and j+1<a:a=j+1
 return a
def walk(g,gt,gs,w,R,C,s,e,prev=-1):
 p=s;d=0;it=0
 while True:
  if p==e:return d,p,prev,d
  nxt=-1;cnt=0
  for q in(p-1,p+1,p-w,p+w):
   if q!=prev and g[q]>35:cnt+=1;nxt=q
  if cnt==0:return -1,p,prev,d
  if cnt>1 or it>=4000:return None,p,prev,d
  it+=1;step=nxt-p;a=adv(gt,gs,w,R,C,p,step)
  if a>=1:prev=p+step*(a-1);p+=step*a;d+=a
  else:prev,p=p,nxt;d+=1
def solve(raw,R,C,w,s,e,gr,gc,cell,*a):
 g=bytearray(b"#"*w+raw+b"#"*w);gs=g.translate(U);gt=bytearray(gs);gt[s+w]=48;gt[e+w]=48;sr,sc=divmod(s,w)
 ans,p,prev,walked=walk(g,gt,gs,w,R,C,s+w,e+w)
 if ans is not None:return ans
 if walked>=2000:return cell(g,w,p,e+w,walked,prev)
 if sr%2==gr%2 and sc%2==gc%2:
  for r in range(1-sr%2,R,2):
   if raw[r*w+1-sc%2:r*w+C:2].count(46):break
  else:
   ans=__import__("lattice").solve(raw,R,C,w,s,e)
   if ans is not None:return ans
 def wk(g,w,R,C,s,e,prev=-1):return walk(g,gt,gs,w,R,C,s,e,prev)
 return __import__("junction").solve(g,w,R,C,s+w,e+w,wk,p,prev,walked)
