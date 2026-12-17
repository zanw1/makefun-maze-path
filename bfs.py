def solve(raw,R,C,w,s,e,q=0):
 if R<2 or C<2:
  return abs(s//w-e//w)+abs(s%w-e%w)if 35 not in raw[min(s,e):max(s,e)]else-1
 if .4<=q<.485:
  a=__import__("walk").solve(raw,R,C,w,s,e,q)
  if a:return a
 return cont(bytearray(b"#"*w+raw+b"#"*w),w,s+w,e+w)
def cont(g,w,s,e,base=0,blocked=-1):
 if blocked>=0:g[blocked]=35
 g[s]=35;f=[s];d=base
 while f:
  d+=1;n=[];ap=n.append
  for p in f:
   for q in p-1,p+1,p-w,p+w:
    if g[q]>35:g[q]=35;ap(q)
  if g[e]==35:return d
  f=n
 return-1
