import json,os,sys,urllib.request,urllib.error

U=os.environ.get("MAKEFUN_ENV_URL")
if not U:sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh";R=[i//4 for i in range(32)];C=[(i%4)*2+R[i]%2 for i in range(32)]
S={(R[i],C[i]):i for i in range(32)}
INF=1000000;LIM=10000
T={};H={};K={};nodes=0
class Stop(Exception):pass

def dirs(p):
 if p.isupper():return ((1,1),(1,-1),(-1,1),(-1,-1))
 d=1 if p=="b" else -1
 return ((d,1),(d,-1))

def gen(b,s):
 out=[]
 def jump(x,i,p,path):
  found=0
  for dr,dc in dirs(p):
   j=S.get((R[i]+dr,C[i]+dc),-1);k=S.get((R[i]+2*dr,C[i]+2*dc),-1)
   if j>=0 and k>=0 and x[k]=="." and x[j]!="." and x[j].lower()!=s:
    found=1;y=x[:];y[i]=y[j]=".";q=p
    if p=="b" and R[k]==7 or p=="w" and R[k]==0:q=p.upper()
    y[k]=q
    if q!=p:out.append(tuple(path+[k]))
    else:jump(y,k,q,path+[k])
  if not found and len(path)>1:out.append(tuple(path))
 for i,p in enumerate(b):
  if p!="." and p.lower()==s:jump(b,i,p,[i])
 if out:return out
 for i,p in enumerate(b):
  if p!="." and p.lower()==s:
   for dr,dc in dirs(p):
    k=S.get((R[i]+dr,C[i]+dc),-1)
    if k>=0 and b[k]==".":out.append((i,k))
 return out

def play(b,m):
 x=b[:];p=x[m[0]];x[m[0]]="."
 for i,j in zip(m,m[1:]):
  if abs(R[j]-R[i])==2:x[S[(R[i]+R[j])//2,(C[i]+C[j])//2]]="."
 if p=="b" and R[m[-1]]==7 or p=="w" and R[m[-1]]==0:p=p.upper()
 x[m[-1]]=p
 return x

def mob(b,s):
 n=0
 for i,p in enumerate(b):
  if p!="." and p.lower()==s:
   for dr,dc in dirs(p):
    k=S.get((R[i]+dr,C[i]+dc),-1)
    if k>=0 and b[k]==".":n+=1
 return n

def ev(b,s):
 v=0
 for i,p in enumerate(b):
  if p!=".":
   q=p.lower();z=315+(6-abs(2*R[i]-7)-abs(2*C[i]-7))*3 if p.isupper() else 100+(R[i] if q=="b" else 7-R[i])*10
   v+=z if q=="b" else -z
 v+=3*(mob(b,"b")-mob(b,"w"))
 return v if s=="b" else -v

def order(ms,b,s,tm,ply):
 ks=K.get(ply,())
 def score(m):
  z=100000 if m==tm else 0
  for i,j in zip(m,m[1:]):
   if abs(R[j]-R[i])==2:
    x=S[(R[i]+R[j])//2,(C[i]+C[j])//2];p=b[x]
    z+=500+(300 if p.isupper() else 100)
  p=b[m[0]]
  if p=="b" and R[m[-1]]==7 or p=="w" and R[m[-1]]==0:z+=250
  if m in ks:z+=1000-ks.index(m)*10
  return z+H.get((s,m),0)
 return sorted(ms,key=score,reverse=True)

def ab(b,s,d,a,z,ply,q):
 global nodes
 if q>=40:return 0
 if nodes>=LIM:raise Stop
 nodes+=1
 key="".join(b)+s+str(q);orig=a;te=T.get(key);tm=None
 if te:
  td,tv,fl,tm=te
  if td>=d:
   if fl==0:return tv
   if fl==1 and tv<=a:return tv
   if fl==2 and tv>=z:return tv
 ms=gen(b,s)
 if not ms:return -100000+ply
 cap=abs(R[ms[0][1]]-R[ms[0][0]])==2
 if d<=0 and not cap:return ev(b,s)
 best=-INF;bm=ms[0];nd=d-1 if d>0 else 0
 for m in order(ms,b,s,tm,ply):
  nq=0 if abs(R[m[1]]-R[m[0]])==2 else q+1
  v=0 if nq>=40 else -ab(play(b,m),"w" if s=="b" else "b",nd,-z,-a,ply+1,nq)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=z:
   if not cap:
    ks=list(K.get(ply,()))
    if m not in ks:ks.insert(0,m)
    K[ply]=tuple(ks[:2]);H[(s,m)]=min(20000,H.get((s,m),0)+d*d+1)
   break
 if len(T)>50000:T.clear()
 T[key]=(d,best,1 if best<=orig else 2 if best>=z else 0,bm)
 return best

def choose(pos,legal):
 global nodes
 a=pos.split();b=list(a[0]);s=a[1];q=int(a[2])
 ms=[tuple(S[(int(m[i+1])-1,F.index(m[i]))] for i in range(0,len(m),2)) for m in legal]
 if len(ms)<2:return ms[0]
 nodes=0;best=ms[0];key="".join(b)+s+str(q);te=T.get(key);tm=te[3] if te else None
 for d in range(1,80):
  try:
   bm=best;bv=-INF;alpha=-INF
   for m in order(ms,b,s,tm,0):
    nq=0 if abs(R[m[1]]-R[m[0]])==2 else q+1
    v=0 if nq>=40 else -ab(play(b,m),"w" if s=="b" else "b",d-1,-INF,-alpha,1,nq)
    if v>bv:bv=v;bm=m
    if v>alpha:alpha=v
   best=bm;tm=best;T[key]=(d,bv,0,best)
  except Stop:break
 return best

def name(m):return "".join(F[C[i]]+str(R[i]+1) for i in m)
def post(p,b):
 r=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as x:return json.load(x)
 except urllib.error.HTTPError as e:sys.exit("%s: HTTP %s %s"%(p,e.code,e.read().decode(errors="replace")))

while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":name(choose(g["position"],g["legal_moves"]))})
 print("game %s: %s by %s"%(g["game"],g["outcome"],g["reason"]),file=sys.stderr)
print("done: %s won, %s drawn, %s lost"%(g.get("wins"),g.get("draws"),g.get("losses")),file=sys.stderr)
