T=b"0"*36+b"1"*220
def mono(rows,C,sr,sc,gr,gc):
 dr=1 if gr>=sr else -1;dc=gc>=sc;reach=0;r=sr
 while True:
  rb=rows[r];seed=(1<<(sc if dc else C-1-sc))if r==sr else reach&rb
  if not seed:return False
  reach=seed|(rb&~(rb+seed))
  if r==gr:return bool(reach&(1<<(gc if dc else C-1-gc)))
  r+=dr
def solve(raw,R,C,w,s,e,walls):
 sr,sc=divmod(s,w);gr,gc=divmod(e,w);cells=R*C;M=abs(sr-gr)+abs(sc-gc)
 lo_c,hi_c=min(sc,gc),max(sc,gc);lo_r,hi_r=min(sr,gr),max(sr,gr)
 for cr,cc in((sr,gc),(gr,sc)):
  if raw[cr*w+lo_c:cr*w+hi_c+1].find(35)<0 and raw[lo_r*w+cc:hi_r*w+cc+1:w].find(35)<0:return M
 t=raw.translate(T);cache={}
 def rows(dc):
  if dc not in cache:cache[dc]=[int(t[r*w:r*w+C][::-1]if dc else t[r*w:r*w+C],2)for r in range(R)]
  return cache[dc]
 if walls*10<=cells:
  if mono(rows(gc>=sc),C,sr,sc,gr,gc):return M
 else:
  needle=b"#"*max(8,(C-1)//2);i=raw.find(needle,(lo_r+1)*w,hi_r*w)
  while i>=0:
   r=i//w;row=raw[r*w:r*w+C]
   if row.count(35)==C-1:
    g2=row.find(46)
    if g2>=0 and mono(rows(g2>=sc),C,sr,sc,r,g2)and mono(rows(g2>=gc),C,gr,gc,r,g2):
     return abs(sr-r)+abs(sc-g2)+abs(gr-r)+abs(gc-g2)
   i=raw.find(needle,(r+1)*w,hi_r*w)
 return None
