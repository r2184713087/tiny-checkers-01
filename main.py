import json,os,sys,urllib.request as q
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
D=((1,-1),(1,1),(-1,-1),(-1,1))
NB=[]
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2
 NB.append([r2*4+(f2-r2%2)//2 if 0<=r2<8 and 0<=f2<8 else -1 for r2,f2 in ((r+dr,f+df) for dr,df in D)])
CP=[[(NB[i][d],NB[NB[i][d]][d]) for d in range(4)] for i in range(32)]
BUD=16000
N=[0];TT={};H={}
class A(Exception):pass
def ap(b,w,k,s,p,c):
 a=p[0];z=p[-1]
 if s==0:
  b^=(1<<a)|(1<<z)
  for t in c:w^=1<<t
 else:
  w^=(1<<a)|(1<<z)
  for t in c:b^=1<<t
 for t in c:k&=~(1<<t)
 if (k>>a)&1:k^=(1<<a)|(1<<z)
 elif (s==0 and z//4==7) or (s==1 and z//4==0):k|=1<<z
 return b,w,k
def gen(b,w,k,s):
 o=b if s==0 else w
 caps=[];steps=[]
 m=o
 while m:
  x=m&-m;i=x.bit_length()-1;m^=x
  kg=(k>>i)&1
  ds=(0,1,2,3) if kg else (0,1) if s==0 else (2,3)
  st=[(i,b,w,k,(i,),())]
  while st:
   j,bb,ww,kk,p,cc=st.pop()
   ex=False
   for d in ds:
    ov,la=CP[j][d]
    if ov>=0 and la>=0 and ((ww if s==0 else bb)>>ov)&1 and not ((bb|ww)>>la)&1:
     ex=True
     nb,nw,nk=ap(bb,ww,kk,s,(j,la),(ov,))
     if (not kg) and ((s==0 and la//4==7) or (s==1 and la//4==0)):caps.append((p+(la,),cc+(ov,)))
     else:st.append((la,nb,nw,nk,p+(la,),cc+(ov,)))
   if not ex and cc:caps.append((p,cc))
  for d in ds:
   t=NB[i][d]
   if t>=0 and not ((b|w)>>t)&1:steps.append(((i,t),()))
 return caps or steps
def ev(b,w,k):
 s=0
 for B,g in ((b,1),(w,-1)):
  m=B
  while m:
   x=m&-m;i=x.bit_length()-1;m^=x
   j=i if g>0 else 31-i
   r=j//4;f=(j%4)*2+r%2
   s+=g*((200+5-(abs(2*r-7)+abs(2*f-7))//2) if (k>>i)&1 else (100+4*r+(3 if 2<=f<=5 else 0)+(4 if r==0 else 0)))
 return s
def sr(b,w,k,s,d,a,be,pl):
 N[0]+=1
 if N[0]>BUD:raise A
 ky=(b,w,k,s,d)
 e=TT.get(ky)
 if e:
  _,v,fl,bm=e
  if fl==0:return v
  if fl==1:a=max(a,v)
  else:be=min(be,v)
  if a>=be:return v
 mv=gen(b,w,k,s)
 if not mv:return -99990+pl
 if d<=0:
  cp=[m for m in mv if m[1]]
  if not cp:return ev(b,w,k) if s==0 else -ev(b,w,k)
  mv=cp
 ao=a;best=-99999;bm=None
 if len(mv)>1:
  mv.sort(key=lambda m:(-len(m[1]),-H.get(m[0][0]*32+m[0][-1],0)))
  if e and e[3] in mv:
   mv.remove(e[3]);mv.insert(0,e[3])
 for m in mv:
  nb,nw,nk=ap(b,w,k,s,m[0],m[1])
  v=-sr(nb,nw,nk,1-s,d-1,-be,-a,pl+1)
  if v>best:best=v;bm=m
  if best>a:a=best
  if a>=be:
   u=m[0][0]*32+m[0][-1];H[u]=H.get(u,0)+d*d
   break
 TT[ky]=(d,best,2 if best<=ao else 1 if best>=be else 0,bm)
 return best
def root(b,w,k,s):
 mv=gen(b,w,k,s)
 if len(mv)==1:return mv[0]
 if len(mv)>1:mv.sort(key=lambda m:(-len(m[1]),-H.get(m[0][0]*32+m[0][-1],0)))
 best=mv[0];N[0]=0
 for d in (2,4,6,8,10,12,14):
  try:
   a=-99999;be=99999;cur=None;cs=-99999
   for m in mv:
    nb,nw,nk=ap(b,w,k,s,m[0],m[1])
    v=-sr(nb,nw,nk,1-s,d-1,-be,-a,1)
    if v>cs:cs=v;cur=m
    if v>a:a=v
   best=cur
   mv.remove(cur);mv.insert(0,cur)
  except A:break
 return best
def post(p,y):
 r=q.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with q.urlopen(r) as z:return json.load(z)
 except Exception:return None
def parse(pos):
 t=pos.split();b=w=k=0
 for i,ch in enumerate(t[0]):
  if ch=='b':b|=1<<i
  elif ch=='B':b|=1<<i;k|=1<<i
  elif ch=='w':w|=1<<i
  elif ch=='W':w|=1<<i;k|=1<<i
 return b,w,k,0 if t[1]=='b' else 1
z=0
while True:
 g=post("/game",{})
 if not g or g.get("status")=="done":break
 while g.get("status")=="your_move":
  b,w,k,s=parse(g["position"])
  ms="".join(F[(i%4)*2+i//4%2]+str(i//4+1) for i in root(b,w,k,s)[0])
  r=post("/move",{"game":g["game"],"move":ms})
  if r is None:r=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
  if r is None:r=post("/resign",{"game":g["game"]})
  if r is None:
   z+=1
   if z>2:sys.exit("env down")
   break
  z=0;g=r
 print("game",g.get("game"),g.get("outcome"),g.get("reason"),file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
