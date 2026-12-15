def solve(raw,R,C,w,s,e,*a):
 sr,sc=divmod(s,w);gr,gc=divmod(e,w)
 if sr%2!=gr%2 or sc%2!=gc%2:return None
 for r in range(1-sr%2,R,2):
  if raw[r*w+1-sc%2:r*w+C:2].count(46):return None
 g=bytearray(b"#"*2*w+raw+b"#"*2*w);s+=2*w;e+=2*w;g[s]=35;f=[s];d=0;w2=w*2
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
