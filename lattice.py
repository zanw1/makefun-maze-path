U=b"\0"*36+b"\1"*220
def solve(raw,R,C,w,s,e,*a):
 sr,sc=divmod(s,w);gr,gc=divmod(e,w);pr,pc=sr&1,sc&1
 if gr&1!=pr or gc&1!=pc:return None
 if a:
  for r in range(1-pr,R,2):
   if raw[r*w+1-pc:r*w+C:2].count(46):return None
 rw=(R-1-pr)//2+1;cw=(C-1-pc)//2+1;t=raw.translate(U)
 rp=b"".join(t[(pr+2*i)*w+pc+1:(pr+2*i)*w+pc+2*cw-1:2]+b"\0" for i in range(rw))
 dp=b"".join(t[(pr+2*i+1)*w+pc:(pr+2*i+1)*w+pc+2*cw:2] for i in range(rw-1))+b"\0"*cw
 rm=bytearray().join(t[(pr+2*i)*w+pc:(pr+2*i)*w+pc+2*cw:2]for i in range(rw))
 ri=int.from_bytes(rp,"little");di=int.from_bytes(dp,"little")
 dirs=(ri*2+(ri<<8)+di*8+(di<<cw*8)*4).to_bytes(rw*cw,"little")
 si=(sr-pr)//2*cw+(sc-pc)//2;gi=(gr-pr)//2*cw+(gc-pc)//2;rm[si]=0;f=[si];d=0
 tb=[tuple(o for o,b in zip((-1,1,-cw,cw),(1,2,4,8))if m&b)for m in range(16)]
 while f:
  d+=2;n=[];ap=n.append
  for p in f:
   for o in tb[dirs[p]]:
    q=p+o
    if rm[q]:rm[q]=0;ap(q)
  if not rm[gi]:return d
  f=n
 return -1
