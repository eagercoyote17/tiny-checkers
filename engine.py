import json as J,os as O,sys as Y,urllib.request as V
U=O.environ.get("MAKEFUN_ENV_URL")
if not U:Y.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh";R=[i//4 for i in range(32)];C=[(i%4)*2+R[i]%2 for i in range(32)]
S={(R[i],C[i]):i for i in range(32)}
INF=1000000;LIM=10000
T={};H={};K={};N=0
class X(Exception):pass
def D(p):return ((1,1),(1,-1),(-1,1),(-1,-1)) if p.isupper() else (((1 if p=="b" else -1),1),((1 if p=="b" else -1),-1))
def G(b,s):
 out=[]
 def jump(x,i,p,path):
  f=0
  for dr,dc in D(p):
   j=S.get((R[i]+dr,C[i]+dc),-1);k=S.get((R[i]+2*dr,C[i]+2*dc),-1)
   if j>=0 and k>=0 and x[k]=="." and x[j]!="." and x[j].lower()!=s:
    f=1;y=x[:];y[i]=y[j]=".";q=p
    if p=="b" and R[k]==7 or p=="w" and R[k]==0:q=p.upper()
    y[k]=q
    if q!=p:out.append(tuple(path+[k]))
    else:jump(y,k,q,path+[k])
  if not f and len(path)>1:out.append(tuple(path))
 for i,p in enumerate(b):
  if p!="." and p.lower()==s:jump(b,i,p,[i])
 if out:return out
 for i,p in enumerate(b):
  if p!="." and p.lower()==s:
   for dr,dc in D(p):
    k=S.get((R[i]+dr,C[i]+dc),-1)
    if k>=0 and b[k]==".":out.append((i,k))
 return out
def P(b,m):
 x=b[:];p=x[m[0]];x[m[0]]="."
 for i,j in zip(m,m[1:]):
  if abs(R[j]-R[i])==2:x[S[(R[i]+R[j])//2,(C[i]+C[j])//2]]="."
 if p=="b" and R[m[-1]]==7 or p=="w" and R[m[-1]]==0:p=p.upper()
 x[m[-1]]=p;return x
def M(b,s):
 n=0
 for i,p in enumerate(b):
  if p!="." and p.lower()==s:
   for dr,dc in D(p):
    k=S.get((R[i]+dr,C[i]+dc),-1)
    if k>=0 and b[k]==".":n+=1
 return n
def E(b,s):
 v=0
 for i,p in enumerate(b):
  if p!=".":
   q=p.lower();z=315+(6-abs(2*R[i]-7)-abs(2*C[i]-7))*3 if p.isupper() else 100+(R[i] if q=="b" else 7-R[i])*10
   v+=z if q=="b" else -z
 v+=3*(M(b,"b")-M(b,"w"));return v if s=="b" else -v
def O(ms,b,s,tm,l):
 ks=K.get(l,())
 def f(m):
  z=100000 if m==tm else 0
  for i,j in zip(m,m[1:]):
   if abs(R[j]-R[i])==2:
    x=S[(R[i]+R[j])//2,(C[i]+C[j])//2];p=b[x]
    z+=500+(300 if p.isupper() else 100)
  p=b[m[0]]
  if p=="b" and R[m[-1]]==7 or p=="w" and R[m[-1]]==0:z+=250
  if m in ks:z+=1000-ks.index(m)*10
  return z+H.get((s,m),0)
 return sorted(ms,key=f,reverse=True)
def Z(b,s,d,a,z,l,q):
 global N
 if q>=40:return 0
 if N>=LIM:raise X
 N+=1;k="".join(b)+s+str(q);o=a;t=T.get(k);tm=None
 if t:
  td,tv,fl,tm=t
  if td>=d:
   if fl==0:return tv
   if fl==1 and tv<=a:return tv
   if fl==2 and tv>=z:return tv
 ms=G(b,s)
 if not ms:return -100000+l
 c=abs(R[ms[0][1]]-R[ms[0][0]])==2
 if d<=0 and not c:return E(b,s)
 bt=-INF;bm=ms[0];nd=d-1 if d>0 else 0
 for m in O(ms,b,s,tm,l):
  nq=0 if abs(R[m[1]]-R[m[0]])==2 else q+1
  v=0 if nq>=40 else -Z(P(b,m),"w" if s=="b" else "b",nd,-z,-a,l+1,nq)
  if v>bt:bt=v;bm=m
  if v>a:a=v
  if a>=z:
   if not c:
    ks=list(K.get(l,()))
    if m not in ks:ks.insert(0,m)
    K[l]=tuple(ks[:2]);H[(s,m)]=min(20000,H.get((s,m),0)+d*d+1)
   break
 if len(T)>50000:T.clear()
 T[k]=(d,bt,1 if bt<=o else 2 if bt>=z else 0,bm);return bt
def Q(p,l):
 global N
 a=p.split();b=list(a[0]);s=a[1];q=int(a[2])
 ms=[tuple(S[(int(m[i+1])-1,F.index(m[i]))] for i in range(0,len(m),2)) for m in l]
 if len(ms)<2:return ms[0]
 N=0;bt=ms[0];k="".join(b)+s+str(q);t=T.get(k);tm=t[3] if t else None
 for d in range(1,80):
  try:
   bm=bt;bv=-INF;aa=-INF
   for m in O(ms,b,s,tm,0):
    nq=0 if abs(R[m[1]]-R[m[0]])==2 else q+1
    v=0 if nq>=40 else -Z(P(b,m),"w" if s=="b" else "b",d-1,-INF,-aa,1,nq)
    if v>bv:bv=v;bm=m
    if v>aa:aa=v
   bt=bm;tm=bt;T[k]=(d,bv,0,bt)
  except X:break
 return bt
def n(m):return "".join(F[C[i]]+str(R[i]+1) for i in m)
def p(p,b):return J.load(V.urlopen(V.Request(U+p,data=J.dumps(b).encode(),headers={"content-type":"application/json"})))
while 1:
 g=p("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=p("/move",{"game":g["game"],"move":n(Q(g["position"],g["legal_moves"]))})
