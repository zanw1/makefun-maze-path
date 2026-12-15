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
def solve(raw,R,C):
 w=C+1;s=raw.find(83);e=raw.find(69);sr,sc=divmod(s,w);gr,gc=divmod(e,w);cells=R*C
 if raw.find(35)<0:return abs(sr-gr)+abs(sc-gc)
 if 0<gr<R-1 and 0<gc<C-1 and raw[e-1]==raw[e+1]==raw[e-w]==raw[e+w]==35:return -1
 if cells>=4096:
  walls=raw[::7].count(35)*7;seq=()
  if walls*200>=cells*97:
   if sr&sc&gr&gc&1:seq=("lattice",)
   seq+=("walk","parity")if C%2==0 else("walk",)
  elif walls*4<=cells and(walls*10<=cells or abs(sr-gr)>1):
   seq=("cert","parity")if C%2==0 else("cert",)
  elif C%2==0:
   seq=("parity","walk")if walls*5>=cells*2 else("parity",)
  for n in seq:
   ans=__import__(n).solve(raw,R,C,w,s,e,gr,gc,cell,walls)
   if ans is not None:return ans
 return cell(bytearray(b"#"*w+raw+b"#"*w),w,s+w,e+w)
E=os.environ.get;i=E("MAKEFUN_INPUT_DIR","/input");o=E("MAKEFUN_OUTPUT_DIR","/output");n=os.listdir(i)[0]
d=open(i+"/"+n,"rb").read();k=d.index(10);a=solve(d[k+1:],*map(int,d[:k].split()))
os.write(os.open(o+"/"+n[:-3]+".out",577),str(a).encode()+b"\n")
os._exit(0)
