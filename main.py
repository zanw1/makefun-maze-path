import os,sys
sys.dont_write_bytecode=1
sys.path.insert(0,__file__[:-7])
def solve(raw,R,C):
 w=C+1;s=raw.find(83);e=raw.find(69);sr,sc=divmod(s,w);gr,gc=divmod(e,w)
 if raw.find(35,sr*w,sr*w+C)<0 and raw[gc::w].find(35)<0:return abs(sr-gr)+abs(sc-gc)
 if 0<gr<R-1 and 0<gc<C-1 and raw[e-1]==raw[e+1]==raw[e-w]==raw[e+w]==35:return -1
 if C==2 and raw.find(b"##\n",min(sr,gr)*3,max(sr,gr)*3)>=0:return -1
 if R*C>=4096:
  q=raw[::7].count(35)*7/R/C;seq=();v=not C&1
  if q>=.485:
   seq=("lattice",)*(q>=.5 or sr&sc&gr&gc&1)+("walk",)+("parity",)*v
  elif q<=.25 and(q<=.1 or abs(sr-gr)>1):
   seq=("cert",)+("parity",)*v
  elif v:
   seq=("parity","walk")if q>=.4 else("parity",)
  for n in seq:
   a=__import__(n).solve(raw,R,C,w,s,e,q)
   if a:return a
 return __import__("bfs").solve(bytearray(b"#"*w+raw+b"#"*w),w,s+w,e+w)
E=os.getenv;i=E("MAKEFUN_INPUT_DIR","/input");o=E("MAKEFUN_OUTPUT_DIR","/output");n=os.listdir(i)[0]
d=os.read(os.open(i+"/"+n,0),99999);k=d.index(10);a=solve(d[k+1:],*map(int,d[:k].split()))
os.write(os.open(o+"/"+n[:-3]+".out",577),b"%d\n"%a)
os._exit(0)
