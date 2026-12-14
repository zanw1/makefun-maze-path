import os,sys
sys.dont_write_bytecode=True
sys.path.insert(0,__file__.rsplit("/",1)[0])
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
  if walls*200>=cells*97:
   m=ld("walk")
   if m:
    ans=m.solve(raw,R,C,w,s,e,gr,gc,cell)
    if ans is not None:return ans
  if C%2==0 or walls*4<=cells:
   m=ld("parity")
   if m:
    ans=m.solve(raw,R,C,w,s,e,walls)
    if ans is not None:return ans
    if walls*5>=cells*2 and walls*200<cells*97:
     m=ld("walk")
     if m:
      ans=m.solve(raw,R,C,w,s,e,gr,gc,cell)
      if ans is not None:return ans
 g=bytearray(b"#"*w+raw+b"#"*w);return cell(g,w,s+w,e+w)
E=os.environ.get;indir=E("MAKEFUN_INPUT_DIR","/input");outdir=E("MAKEFUN_OUTPUT_DIR","/output")
name=[n for n in os.listdir(indir) if n.endswith(".in")][0]
data=open(indir+"/"+name,"rb").read();nl=data.index(10);head=data[:nl].split()
answer=solve(data[nl+1:],int(head[0]),int(head[1]))
fh=open(outdir+"/"+name[:-3]+".out","wb");fh.write(str(answer).encode()+b"\n");fh.close()
os._exit(0)
