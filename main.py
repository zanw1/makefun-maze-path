import os,sys
sys.dont_write_bytecode=True
sys.path.insert(0,__file__.rsplit("/",1)[0])
def cell(g,w,s,e,base=0,blocked=-1):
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
def go(n,*a):
 try:return __import__(n).solve(*a)
 except ImportError:return None
def solve(raw,R,C):
 w=C+1;s=raw.find(83);e=raw.find(69);sr,sc=divmod(s,w);gr,gc=divmod(e,w);cells=R*C
 if raw.find(35)<0:return abs(sr-gr)+abs(sc-gc)
 if 0<gr<R-1 and 0<gc<C-1 and raw[e-1]==raw[e+1]==raw[e-w]==raw[e+w]==35:return -1
 if cells>=4096:
  walls=raw[::7].count(35)*7
  if walls*200>=cells*97:
   if sr&sc&gr&gc&1:
    ans=go("lattice",raw,R,C,w,s,e)
    if ans is not None:return ans
   ans=go("walk",raw,R,C,w,s,e,gr,gc,cell)
   if ans is not None:return ans
  if walls*4<=cells and(walls*10<=cells or abs(sr-gr)>1):
   ans=go("cert",raw,R,C,w,s,e,walls)
   if ans is not None:return ans
  if C%2==0:
   ans=go("parity",raw,R,C,w,s,e)
   if ans is not None:return ans
   if walls*5>=cells*2 and walls*200<cells*97:
    ans=go("walk",raw,R,C,w,s,e,gr,gc,cell)
    if ans is not None:return ans
 return cell(bytearray(b"#"*w+raw+b"#"*w),w,s+w,e+w)
E=os.environ.get;indir=E("MAKEFUN_INPUT_DIR","/input");outdir=E("MAKEFUN_OUTPUT_DIR","/output")
name=os.listdir(indir)[0]
data=open(indir+"/"+name,"rb").read();nl=data.index(10)
ans=solve(data[nl+1:],*map(int,data[:nl].split()))
os.write(os.open(outdir+"/"+name[:-3]+".out",os.O_WRONLY|os.O_CREAT|os.O_TRUNC),str(ans).encode()+b"\n")
os._exit(0)
