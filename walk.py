def walk(g,gt,gs,w,R,C,s,e,prev=-1):
 p=s;d=0;it=0
 while 1:
  if p==e:return d,p,prev,d
  nxt=-1;cnt=0
  for q in(p-1,p+1,p-w,p+w):
   if q!=prev and g[q]>35:cnt+=1;nxt=q
  if cnt==0:return-1,p,prev,d
  if cnt>1 or it>=4000:return None,p,prev,d
  it+=1;step=nxt-p;perp=w if step*step==1 else 1
  lo=p+step;z=p+step*281
  if z<0:z=-99999
  a=gt[lo:z:step].find(35)
  j=gs[lo+perp:lo+perp+step*a:step].find(46)
  if j>=0:a=j+1
  j=gs[lo-perp:lo-perp+step*a:step].find(46)
  if j>=0:a=j+1
  if a>=1:prev=p+step*(a-1);p+=step*a;d+=a
  else:prev,p=p,nxt;d+=1
def solve(raw,R,C,w,s,e,*a):
 g=bytearray(b"#"*w+raw+b"#"*w);g[s+w]=g[e+w]=46;gt=g[:];gt[s+w]=gt[e+w]=35;gt[w+C::w]=b"#"*-~R
 ans,p,prev,walked=walk(g,gt,g,w,R,C,s+w,e+w)
 if ans:return ans
 if walked>=2000:return __import__("bfs").cont(g,w,p,e+w,walked,prev)
 if not walked:
  gg=g[:];gg[s+w]=35;f=[s+w];d=0
  while f and d<16:
   d+=1;n=[]
   for u in f:
    for q in u-1,u+1,u-w,u+w:
     if gg[q]>35:gg[q]=35;n.append(q);par=u
   if e+w in n:return d
   if len(n)==1:
    a2=walk(g,gt,g,w,R,C,n[0],e+w,par)[0]
    if a2 and a2>0:return d+a2
    break
   f=n
 return __import__("junction").solve(g,gt,g,w,R,C,s+w,e+w,walk,p,prev,walked,raw,s,e)
