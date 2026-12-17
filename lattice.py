U=b"\0"*36+b"\1"*220
def solve(raw,R,C,w,s,e,a=0):
 sr,sc=divmod(s,w);gr,gc=divmod(e,w);pr,pc=sr&1,sc&1
 if gr&1!=pr or gc&1!=pc:return
 if a:
  for i in range((1-pr)*w+1-pc,R*w,2*w):
   if raw[i:i+C-1+pc:2].count(46):return
 rw=(R+1-pr)//2;cw=(C+1-pc)//2
 rp=b"".join(raw[i:i+2*cw-2:2]+b"#"for i in range(pr*w+pc+1,R*w,2*w)).translate(U)
 dp=(b"".join(raw[i:i+2*cw:2]for i in range((pr+1)*w+pc,(R-1)*w,2*w))+b"#"*cw).translate(U)
 F=int.from_bytes;ri=F(rp,"little");di=F(dp,"little")
 dirs=(ri*258+di*8+(di<<cw*8+2)).to_bytes(rw*cw,"little")
 if a and len(dirs[::7].translate(None,b"\0\1\2\3\4\5\6\10\11\12\14"))<rw*cw//280:return
 dl=list(dirs);dd=dl[:];si=(sr-pr)//2*cw+(sc-pc)//2;gi=(gr-pr)//2*cw+(gc-pc)//2
 dd[si]=0;dd[gi]=16;f=[si];d=0
 H=(),(-1,),(1,),(-1,1);tb=[h+v for v in((),(-cw,),(cw,),(-cw,cw))for h in H]
 while f:
  d+=2;n=[];ap=n.append
  for p in f:
   for o in tb[dl[p]]:
    q=p+o
    if dd[q]:dd[q]=0;ap(q)
  if not dd[gi]:return d
  if a:
   if len(n)>1:a=0
   elif d>800:return
  f=n
 return-1
