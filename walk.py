D=__file__.rsplit("/",1)[0]+"/"
def walk(g,gt,w,s,e,prev=-1):
 p=s;d=0;it=0
 while 1:
  if p==e:return d,p,prev,d
  nxt=-1;cnt=0
  for q in p-1,p+1,p-w,p+w:
   if q!=prev and g[q]>35:cnt+=1;nxt=q
  if cnt!=1 or it>=4000:return(None if cnt else-1),p,prev,d
  it+=1;step=nxt-p;perp=abs(step)^1^w
  lo=p+step;z=p+step*281
  if z<0:z=-99999
  a=gt[lo:z:step].find(35)
  j=g[lo+perp:lo+perp+step*a:step].find(46)
  if j>=0:a=j+1
  j=g[lo-perp:lo-perp+step*a:step].find(46)
  if j>=0:a=j+1
  if a>=1:prev=p+step*(a-1);p+=step*a;d+=a
  else:prev,p=p,nxt;d+=1
def solve(raw,R,C,w,s,e,*a):
 S,E=s+w,e+w
 g=bytearray(b"#"*w);g+=raw;g+=b"#"*w;g[S]=g[E]=46;gt=g[:];gt[S]=gt[E]=35;gt[w+C::w]=b"#"*-~R
 ans,p,prev,walked=walk(g,gt,w,S,E)
 if ans:return ans
 d={"D":D,"__file__":D+"walkfb.py"};exec(open(D+"walkfb.py","rb").read(),d);return d["solve"](g,gt,w,R,C,S,E,walk,p,prev,walked,raw,s,e)
