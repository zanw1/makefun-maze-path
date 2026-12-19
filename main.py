import os
D=__file__[:-7]
E=os.getenv;i=E("MAKEFUN_INPUT_DIR","/input");n=os.listdir(i)[0]
h,raw=os.read(os.open(i+"/"+n,0),99999).split(b"\n",1);R,C=map(int,h.split())
w=C+1;s=raw.find(83);e=raw.find(69);sr,sc=divmod(s,w);gr,gc=divmod(e,w)
dr=abs(sr-gr);dc=abs(sc-gc);a=dr+dc
if 35 in raw[sr*w:sr*w+C]+raw[gc::w]:
 a=-1
 if not(gr<R-1 and raw[e-w]+raw[e-1]+raw[e+1]+raw[e+w]==140 or C==2 and b"##"in raw[min(s,e):max(s,e)]):
  seq,q="bfs",0
  if R*C>4095:
   q=raw[::11].count(35)*11/R/C
   seq=("certg "if q<=.1 else"certn "if q<=.25 and dr>1 else"")+("bandc "if dc<33 else"bandr "if dr<33 else"")+"parity bfs"if q<.485 else"lattice "*(q>=.5 or sr&sc&gr&gc&1)+"walk parity bfs"
  for m in seq.split():
   d={"D":D,"__file__":D+m+".py"};exec(open(D+m+".py","rb").read(),d);a=d["solve"](raw,R,C,w,s,e,q)
   if a:break
os.write(os.open(E("MAKEFUN_OUTPUT_DIR","/output")+"/"+n[:-3]+".out",577),b"%d\n"%a);os._exit(0)
