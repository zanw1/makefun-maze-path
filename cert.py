T=b"0"*36+b"1"*220
def mono(t,C,w,sr,sc,gr,gc):
 dr=1 if gr>=sr else -1;dc=gc>=sc;reach=0;r=sr
 while True:
  rb=int(t[r*w:r*w+C][::-1],2) if dc else int(t[r*w:r*w+C],2)
  seed=(1<<(sc if dc else C-1-sc)) if r==sr else reach&rb
  if not seed:return False
  reach=seed|(rb&~(rb+seed))
  if r==gr:return bool(reach&(1<<(gc if dc else C-1-gc)))
  r+=dr
def solve(raw,R,C,w,s,e,walls):
 sr,sc=divmod(s,w);gr,gc=divmod(e,w);cells=R*C;M=abs(sr-gr)+abs(sc-gc)
 lo_c,hi_c=min(sc,gc),max(sc,gc);lo_r,hi_r=min(sr,gr),max(sr,gr)
 for cr,cc in ((sr,gc),(gr,sc)):
  if raw[cr*w+lo_c:cr*w+hi_c+1].find(35)<0 and raw[lo_r*w+cc:hi_r*w+cc+1:w].find(35)<0:
   return M
 t=raw.translate(T)
 if walls*10<=cells:
  if mono(t,C,w,sr,sc,gr,gc):return M
 else:
  needle=b"#"*max(8,(C-1)//2);i=raw.find(needle,(lo_r+1)*w,hi_r*w)
  while i>=0:
   r=i//w;row=raw[r*w:r*w+C]
   if row.count(35)==C-1:
    gc2=row.find(46)
    if gc2>=0 and mono(t,C,w,sr,sc,r,gc2) and mono(t,C,w,gr,gc,r,gc2):
     return abs(sr-r)+abs(sc-gc2)+abs(gr-r)+abs(gc-gc2)
   i=raw.find(needle,(r+1)*w,hi_r*w)
 return None
