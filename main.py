import os,sys
sys.dont_write_bytecode=True
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
T=b"0"*36+b"1"*220
def cell(g,w,s,e,base=0,blocked=-1):
 if blocked>=0:g[blocked]=35
 g[s]=35;f=[s];d=base
 while f:
  d+=1;n=[]
  for p in f:
   for q in (p-1,p+1,p-w,p+w):
    if g[q]>35:g[q]=35;n.append(q)
  if g[e]==35:return d
  f=n
 return -1
def mono(raw,C,w,sr,sc,gr,gc):
 dr=1 if gr>=sr else -1;dc=gc>=sc;t=raw.translate(T);reach=0;r=sr
 while True:
  rb=int(t[r*w:r*w+C][::-1],2) if dc else int(t[r*w:r*w+C],2)
  seed=(1<<(sc if dc else C-1-sc)) if r==sr else reach&rb
  if not seed:return False
  reach=seed|(rb&~(rb+seed))
  if r==gr:return bool(reach&(1<<(gc if dc else C-1-gc)))
  r+=dr
def ld(n):
 try:return __import__(n)
 except ImportError:return None
def solve(raw,R,C):
 w=C+1;s=raw.find(83);e=raw.find(69);sr,sc=divmod(s,w);gr,gc=divmod(e,w)
 walls=raw.count(35);cells=R*C
 if walls==0:return abs(sr-gr)+abs(sc-gc)
 for p,r,c in ((s,sr,sc),(e,gr,gc)):
  if ((c==0 or raw[p-1]==35) and (c==C-1 or raw[p+1]==35)
      and (r==0 or raw[p-w]==35) and (r==R-1 or raw[p+w]==35)):return -1
 if cells>=4096:
  if walls*10<=cells:
   if mono(raw,C,w,sr,sc,gr,gc):return abs(sr-gr)+abs(sc-gc)
  elif walls*4<=cells:
   for r in range(min(sr,gr)+1,max(sr,gr)):
    row=raw[r*w:r*w+C]
    if row.count(35)==C-1:
     gc2=row.find(46)
     if mono(raw,C,w,sr,sc,r,gc2) and mono(raw,C,w,gr,gc,r,gc2):
      return abs(sr-r)+abs(sc-gc2)+abs(gr-r)+abs(gc-gc2)
  if walls*200>=cells*97:
   h=ld("heavy")
   if h:
    ans=h.solve(raw,R,C,w,s,e,gr,gc,cell)
    if ans is not None:return ans
  if C%2==0:
   m=ld("parity")
   if m:
    ans=m.parity(raw,R,C,w,s,e)
    if ans is not None:return ans
    if walls*5>=cells*2 and walls*200<cells*97:
     h=ld("heavy")
     if h:
      ans=h.solve(raw,R,C,w,s,e,gr,gc,cell)
      if ans is not None:return ans
 g=bytearray(b"#"*w+raw+b"#"*w);return cell(g,w,s+w,e+w)
E=os.environ.get;indir=E("MAKEFUN_INPUT_DIR","/input");outdir=E("MAKEFUN_OUTPUT_DIR","/output")
name=[n for n in os.listdir(indir) if n.endswith(".in")][0]
data=open(indir+"/"+name,"rb").read();nl=data.index(10);head=data[:nl].split()
answer=solve(data[nl+1:],int(head[0]),int(head[1]))
fh=open(outdir+"/"+name[:-3]+".out","wb");fh.write(str(answer).encode()+b"\n");fh.close()
os._exit(0)
