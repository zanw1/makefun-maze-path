import os,sys
sys.dont_write_bytecode=1
sys.path[:0]=[__file__[:-7]]
def solve(raw,R,C):
 w=C+1;s=raw.find(83);e=raw.find(69);sr,sc=divmod(s,w);gr,gc=divmod(e,w)
 if raw.find(35,sr*w,sr*w+C)<0 and raw[gc::w].find(35)<0:return abs(sr-gr)+abs(sc-gc)
 if gr<R-1 and raw[e-w]+raw[e-1]+raw[e+1]+raw[e+w]==140:return-1
 if C==2 and b"##\n"in raw[min(sr,gr)*3:max(sr,gr)*3]:return-1
 seq=("bfs",);q=0
 if R*C>4095:
  q=raw[::7].count(35)*7/R/C
  if q>=.485:seq=("lattice",)*(q>=.5 or sr&sc&gr&gc&1)+("walk","parity","bfs")
  elif q<=.25 and(q<=.1 or abs(sr-gr)>1):seq=("cert","parity","bfs")
  else:seq=("parity","walk","bfs")if q>=.4 else("parity","bfs")
 for n in seq:
  a=__import__(n).solve(raw,R,C,w,s,e,q)
  if a:return a
 return a
E=os.getenv;i=E("MAKEFUN_INPUT_DIR","/input");o=E("MAKEFUN_OUTPUT_DIR","/output");n=os.listdir(i)[0]
h,raw=os.read(os.open(i+"/"+n,0),99999).split(b"\n",1)
os.write(os.open(o+"/"+n[:-3]+".out",577),b"%d\n"%solve(raw,*map(int,h.split())))
os._exit(0)
