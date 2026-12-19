def solve(g,gt,w,R,C,S,E,walk,p,prev,walked,raw,s,e):
 if walked>=2000:
  exec(open(D+"bfs.py","rb").read(),globals());return cont(g,w,p,E,walked,prev)
 if not walked:
  gg=g[:];gg[S]=35;f=[S];d=0
  while f and d<16:
   d+=1;n=[]
   for u in f:
    for q in u-1,u+1,u-w,u+w:
     if gg[q]>35:gg[q]=35;n.append(q);par=u
   if E in n:return d
   if len(n)==1:
    a2=walk(g,gt,w,n[0],E,par)[0]
    if a2 and a2>0:return d+a2
    break
   f=n
 exec(open(D+"junction.py","rb").read(),globals());return solve(g,gt,w,R,C,S,E,walk,p,prev,walked,raw,s,e)
