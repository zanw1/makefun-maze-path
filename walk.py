U=b"0"*36+b"1"*220
def adv(gt,gs,w,R,C,p,step):
 r,c=divmod(p,w);r-=1
 lim=c if step==-1 else C-1-c if step==1 else R-1-r if step==w else r
 perp=w if step*step==1 else 1;a=lim
 lo=p+step;z=p+step*(lim+1)
 if z<0:z=-99999
 j=gt[lo:z:step].find(48)
 if 0<=j<a:a=j
 j=gs[lo+perp:z+perp:step].find(49)
 if 0<=j and j+1<a:a=j+1
 j=gs[lo-perp:z-perp:step].find(49)
 if 0<=j and j+1<a:a=j+1
 return a
def walk(g,gt,gs,w,R,C,s,e,prev=-1):
 p=s;d=0;it=0
 while 1:
  if p==e:return d,p,prev,d
  nxt=-1;cnt=0
  for q in(p-1,p+1,p-w,p+w):
   if q!=prev and g[q]>35:cnt+=1;nxt=q
  if cnt==0:return -1,p,prev,d
  if cnt>1 or it>=4000:return None,p,prev,d
  it+=1;step=nxt-p;a=adv(gt,gs,w,R,C,p,step)
  if a>=1:prev=p+step*(a-1);p+=step*a;d+=a
  else:prev,p=p,nxt;d+=1
def solve(raw,R,C,w,s,e,*a):
 g=bytearray(b"#"*w+raw+b"#"*w);gs=g.translate(U);gt=gs[:];gt[s+w]=gt[e+w]=48
 ans,p,prev,walked=walk(g,gt,gs,w,R,C,s+w,e+w)
 if ans:return ans
 if walked>=2000:return __import__("bfs").solve(g,w,p,e+w,walked,prev)
 return __import__("junction").solve(g,gt,gs,w,R,C,s+w,e+w,walk,p,prev,walked,raw,s,e)
