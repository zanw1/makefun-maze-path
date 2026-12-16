U=b"\0"*36+b"\1"*220
J=b"\0"*7+b"\1\0\0\0\1\0\1\1\1"+b"\0"*240
def solve(raw,R,C,w,s,e,a=0):
 sr,sc=divmod(s,w);gr,gc=divmod(e,w);pr,pc=sr&1,sc&1
 if gr&1!=pr or gc&1!=pc:return
 if a:
  for r in range(1-pr,R,2):
   if raw[r*w+1-pc:r*w+C:2].count(46):return
 rw=(R+1-pr)//2;cw=(C+1-pc)//2;t=raw.translate(U)
 rp=b"".join(t[r*w+pc+1:r*w+pc+2*cw-1:2]+b"\0"for r in range(pr,R,2))
 dp=b"".join(t[r*w+pc:r*w+pc+2*cw:2]for r in range(pr+1,R-1,2))+b"\0"*cw
 ri=int.from_bytes(rp,"little");di=int.from_bytes(dp,"little")
 dirs=(ri*258+di*8+(di<<cw*8+2)).to_bytes(rw*cw,"little")
 if a and dirs[::7].translate(J).count(1)<rw*cw//280:return
 rm=bytearray().join(t[r*w+pc:r*w+pc+2*cw:2]for r in range(pr,R,2))
 si=(sr-pr)//2*cw+(sc-pc)//2;gi=(gr-pr)//2*cw+(gc-pc)//2;rm[si]=0;f=[si];d=0;run=0 if a else-1
 tb=[tuple(o for o,b in zip((-1,1,-cw,cw),(1,2,4,8))if m&b)for m in range(16)]
 while f:
  d+=2;n=[];ap=n.append
  for p in f:
   for o in tb[dirs[p]]:
    q=p+o
    if rm[q]:rm[q]=0;ap(q)
  if not rm[gi]:return d
  if run>=0:
   if len(n)>1:run=-1
   else:
    run+=1
    if run>400:return
  f=n
 return-1
