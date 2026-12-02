import os,json,time,urllib.request as R
def Q(a,b): return a*4+b//2 if 0<=a<8 and 0<=b<8 else -1
NB=[];JP=[];D=((-1,-1),(-1,1),(1,-1),(1,1))
for s in range(32):
 r,p=s>>2,s&3;f=2*p+1 if r%2==0 else 2*p
 NB.append([Q(r+dr,f+df) for dr,df in D]);JP.append([Q(r+2*dr,f+2*df) for dr,df in D])
def J(B,s,sd,path,cap,out):
 p=B[s];g=0
 for d in range(4):
  m=NB[s][d];l=JP[s][d]
  if l>=0 and B[m]*sd<0 and B[l]==0:
   g=1;v=B[m];B[m]=0;B[l]=p;B[s]=0
   if abs(p)==1 and (l<4 if sd>0 else l>27): out.append((path+[l],cap+[m]))
   else: J(B,l,sd,path+[l],cap+[m],out)
   B[m]=v;B[l]=0;B[s]=p
 if not g and cap: out.append((path,cap))
def M(B,sd):
 o=[]
 for s in range(32):
  if B[s]*sd>0: J(B,s,sd,[s],[],o)
 if o: return o
 for s in range(32):
  p=B[s]
  if p*sd>0:
   for d in (range(4) if abs(p)==2 else ((0,1) if sd>0 else (2,3))):
    t=NB[s][d]
    if t>=0 and B[t]==0: o.append(([s,t],[]))
 return o
def K(B,mv):
 p,c=mv;s=p[0];e=p[-1];pc=B[s];t=[B[x] for x in c]
 for x in c: B[x]=0
 B[s]=0;B[e]=pc*2 if abs(pc)==1 and (e<4 if pc>0 else e>27) else pc
 return (p,c,t,pc)
def U(B,u):
 p,c,t,pc=u;B[p[-1]]=0;B[p[0]]=pc
 for x,v in zip(c,t): B[x]=v
def V(B):
 s=0
 for i,p in enumerate(B):
  if p:
   r,q=i>>2,i&3;f=2*q+1 if r%2==0 else 2*q;z=2<=f<=5 and 2<=r<=5
   if abs(p)==1:
    a=7-r if p>0 else r
    v=100+9*a+(12 if a>4 else 0)+(4 if z else 0)+(6 if r==(7 if p>0 else 0) else 0)
   else: v=295+(6 if z else 0)
   s+=v if p>0 else -v
 return s
TT={};ND=[0];NC=20000
class X(Exception): pass
def S(B,sd,d,a,b,ply,nc):
 ND[0]+=1
 if ND[0]>NC: raise X
 if nc>=40: return 0
 ms=M(B,sd)
 if not ms: return -9000+ply
 if d<=0 and not ms[0][1]: return sd*V(B)
 tm=None
 if d>0:
  key=(tuple(B),sd);e=TT.get(key)
  if e:
   if e[0]>=d:
    if e[2]==1: a=max(a,e[1])
    elif e[2]==2: b=min(b,e[1])
    else: return e[1]
    if a>=b: return e[1]
   tm=e[3]
 ms.sort(key=lambda mv: 9999 if mv==tm else (1000+sum(abs(B[c])*100 for c in mv[1]) if mv[1] else 0),reverse=True)
 bst=-99999;bm=ms[0];a0=a
 for mv in ms:
  u=K(B,mv);v=-S(B,-sd,d-1 if d>0 else 0,-b,-a,ply+1,0 if mv[1] else nc+1);U(B,u)
  if v>bst: bst=v;bm=mv
  if v>a: a=v
  if a>=b: break
 if d>0: TT[key]=(d,bst,2 if bst<=a0 else 1 if bst>=b else 0,bm)
 return bst
def best(B,sd,nc):
 ms=M(B,sd)
 if len(ms)<2: return ms[0] if ms else None
 ND[0]=0;bm=ms[0];d=1
 while d<=48:
  try: S(B,sd,d,-99999,99999,0,nc)
  except X: break
  e=TT.get((tuple(B),sd))
  if e: bm=e[3]
  d+=1
 return bm
def NM(s):
 r,p=s>>2,s&3;f=2*p+1 if r%2==0 else 2*p
 return chr(97+f)+str(8-r)
def PF(t):
 ps=t.strip().split(":");sd=-1 if ps[0] in "Bb" else 1;B=[0]*32
 for part,col in((ps[1],1),(ps[2],-1)):
  part=part.lstrip("WBwb")
  for tk in part.split(","):
   tk=tk.strip()
   if tk: B[int(tk.lstrip("Kk"))-1]=col*(2 if tk[0] in "Kk" else 1)
 return B,sd
def PB(x):
 if isinstance(x,str):
  if ":" in x: return PF(x)
  B=[0]*32
  for i,ch in enumerate(x[:32]):
   if ch in ".wWbB": B[i]=(0,1,2,-1,-2)[".wWbB".index(ch)]
  return B,1
 return [0]*32,1
def CL(v): return -1 if str(v).lower() in ("b","black","-1","0") else 1
def main():
 E=os.environ.get("MAKEFUN_ENV_URL","")
 if not E: return
 def rq(path,data=None):
  q=R.Request(E+path,data=json.dumps(data).encode() if data else None,headers={"Content-Type":"application/json"})
  with R.urlopen(q,timeout=30) as rp: return json.loads(rp.read() or b"{}")
 me=None;nc=0
 while 1:
  st=None
  for path in ("/game",""):
   try:
    o=rq(path)
    if isinstance(o,dict): st=o;break
   except Exception: pass
  if not st or st.get("over"): break
  B,sd=PB(st.get("fen") or st.get("board") or "")
  if not any(B): time.sleep(0.3);continue
  for k in ("turn","to_move"):
   if k in st: sd=CL(st[k])
  if me is None:
   for k in ("you","color","your_color"):
    if k in st: me=CL(st[k])
  if me is not None and sd!=me: time.sleep(0.3);continue
  mv=best(B,sd,nc)
  if not mv: break
  tx="".join(NM(s) for s in mv[0]);nc=0 if mv[1] else nc+1
  ok=0
  for path in ("/move",""):
   try: rq(path,{"move":tx});ok=1;break
   except Exception: pass
  if not ok: break
if __name__=="__main__": main()