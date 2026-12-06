import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
S=[];J=[];NM=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);NM.append(F[f]+str(r+1))
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,f+df;S.append(a*4+(b>>1) if 0<=a<8 and 0<=b<8 else -1)
  a,b=r+2*dr,f+2*df;J.append(a*4+(b>>1) if 0<=a<8 and 0<=b<8 else -1)
PM=(4,2,2,4,2,5,5,2,4,7,7,4,6,9,9,6,8,12,12,8,12,16,16,12,18,24,24,18,0,0,0,0)
PK=(0,2,2,0,2,5,5,2,4,7,7,4,6,9,9,6,6,9,9,6,4,7,7,4,2,5,5,2,0,2,2,0)
TT={};H={};N=0;LIM=18000
class AB(Exception):pass
def jp(b,i,p,pa,ca,out,ds):
 for d in ds:
  m=S[i*4+d];l=J[i*4+d]
  if m<0 or l<0:continue
  t=b[m]
  if t and (t<3)!=(p<3) and b[l]==0:
   b[m]=0;b[i]=0;b[l]=p
   if p%2 and ((p<3 and l>=28) or (p>2 and l<4)):out.append((pa+(l,),ca+(m,)))
   else:
    n=len(out);jp(b,l,p,pa+(l,),ca+(m,),out,ds)
    if len(out)==n:out.append((pa+(l,),ca+(m,)))
   b[m]=t;b[i]=p;b[l]=0
def gen(b,w):
 c=[]
 for i,p in enumerate(b):
  if not p or (p<3)!=(w==0):continue
  jp(b,i,p,(i,),(),c,range(4) if p%2==0 else range(2) if w==0 else range(2,4))
 if c:return c
 q=[]
 for i,p in enumerate(b):
  if not p or (p<3)!=(w==0):continue
  for d in range(4) if p%2==0 else range(2) if w==0 else range(2,4):
   m=S[i*4+d]
   if m>=0 and b[m]==0:q.append(((i,m),()))
 return q
def ap(b,mv):
 pa,ca=mv;p=b[pa[0]];sv=[]
 for x in ca:sv.append(b[x]);b[x]=0
 b[pa[0]]=0;b[pa[-1]]=p
 if p%2 and ((p<3 and pa[-1]>=28) or (p>2 and pa[-1]<4)):b[pa[-1]]=p+1
 return p,sv
def un(b,mv,p,sv):
 pa,ca=mv;b[pa[-1]]=0;b[pa[0]]=p
 for x,v in zip(ca,sv):b[x]=v
def ev(b):
 s=0;m=0;n=0
 for i,p in enumerate(b):
  if p==1:s+=100+PM[i];m+=100;n+=1
  elif p==2:s+=300+PK[i];m+=300;n+=1
  elif p==3:s-=100+PM[31-i];m-=100;n+=1
  elif p==4:s-=300+PK[31-i];m-=300;n+=1
 return s+m*(24-n)//96
def ordr(b,w,mv,bm):
 o=[]
 for m in mv:
  v=0
  for x in m[1]:v+=100 if b[x]%2 else 300
  o.append((999999 if m==bm else (v*16+len(m[1])*64 if m[1] else H.get((w,m[0][0],m[0][-1]),0)),m))
 o.sort(key=lambda t:-t[0]);return o
def sr(b,w,d,a,be,pl):
 global N;N+=1
 if N>LIM:raise AB
 k=(bytes(b),w);e=TT.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1:a=max(a,e[2])
  else:be=min(be,e[2])
  if a>=be:return e[2]
 mv=e[4] if e else gen(b,w)
 if not mv:return -99999+pl
 if d<=0 and not mv[0][1]:
  s=ev(b);return s if w==0 else -s
 bm=e[3] if e else None;a0=a;bs=-999999
 for _,m in ordr(b,w,mv,bm):
  p,sv=ap(b,m)
  try:v=-sr(b,1-w,d-1,-be,-a,pl+1)
  except AB:un(b,m,p,sv);raise
  un(b,m,p,sv)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=be:
   if not m[1]:
    kk=(w,m[0][0],m[0][-1]);H[kk]=min(H.get(kk,0)+d*d,1000)
   break
 if len(TT)>80000:TT.clear()
 TT[k]=(d,0 if bs>a0 and bs<be else 1 if bs>=be else 2,bs,bm,mv)
 return bs
def root(b,w,d,mv):
 bs=-999999;bm=mv[0]
 for _,m in ordr(b,w,mv,None):
  p,sv=ap(b,m)
  try:v=-sr(b,1-w,d-1,-999999,999999,1)
  except AB:un(b,m,p,sv);raise
  un(b,m,p,sv)
  if v>bs:bs=v;bm=m
 return bm
def st(mv):return "".join(NM[x] for x in mv[0])
def parse(pos):
 t=pos.split();b=[0]*32
 for i,c in enumerate(t[0]):b[i]=".bBwW".index(c)
 return b,0 if t[1]=="b" else 1
def choose(b,w,legal):
 global N
 mv=gen(b,w)
 if len(mv)==1:return st(mv[0])
 N=0;bm=mv[0]
 for d in range(1,14):
  try:bm=root(b,w,d,mv)
  except AB:break
 s=st(bm)
 if s in legal:return s
 for m in mv:
  if st(m) in legal:return st(m)
 return legal[0]
def post(p,body):
 r=urllib.request.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as x:return json.load(x)
 except urllib.error.HTTPError as e:sys.exit(f"{p}: HTTP {e.code}")
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   b,w=parse(g["position"])
   g=post("/move",{"game":g["game"],"move":choose(b,w,g["legal_moves"])})
