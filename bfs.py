def solve(g,w,s,e,base=0,blocked=-1):
 if blocked>=0:g[blocked]=35
 g[s]=35;f=[s];d=base
 while f:
  d+=1;n=[]
  for p in f:
   for q in p-1,p+1,p-w,p+w:
    if g[q]>35:g[q]=35;n.append(q)
  if g[e]==35:return d
  f=n
 return -1
