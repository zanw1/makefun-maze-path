import os,sys
sys.dont_write_bytecode=1;sys.path[:0]=[__file__[:-7]]
E=os.getenv;i=E("MAKEFUN_INPUT_DIR","/input");n=os.listdir(i)[0]
h,raw=os.read(os.open(i+"/"+n,0),99999).split(b"\n",1);R,C=map(int,h.split())
w=C+1;s=raw.find(83);e=raw.find(69);sr,sc=divmod(s,w);gr,gc=divmod(e,w)
a=abs(sr-gr)+abs(sc-gc)
if 35 in raw[sr*w:sr*w+C]or 35 in raw[gc::w]:
 a=-1
 if not(gr<R-1 and raw[e-w]+raw[e-1]+raw[e+1]+raw[e+w]==140 or C==2 and b"##"in raw[min(s,e):max(s,e)]):
  seq,q="bfs",0
  if R*C>4095:
   q=raw[::11].count(35)*11/R/C
   seq="cert parity bfs"if q<=.25 and(q<=.1 or abs(sr-gr)>1)else"parity bfs"if q<.485 else"lattice "*(q>=.5 or sr&sc&gr&gc&1)+"walk parity bfs"
  for m in seq.split():
   a=__import__(m).solve(raw,R,C,w,s,e,q)
   if a:break
os.write(os.open(E("MAKEFUN_OUTPUT_DIR","/output")+"/"+n[:-3]+".out",577),b"%d\n"%a);os._exit(0)
