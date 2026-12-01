import json,os,sys,urllib.request as u,urllib.error as e
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
def P(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except e.HTTPError as y:sys.exit(f"{p}: HTTP {y.code} {y.read().decode(errors='replace')}")
F="abcdefgh"
R=(1,1,-1,-1);D=(-1,1,-1,1)
S=[-1]*128;J=[-1]*128
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2
 for d in range(4):
  a,b=r+R[d],f+D[d]
  if 0<=a<8 and 0<=b<8 and (a+b)%2==0:S[i*4+d]=a*4+b//2
  a,b=r+2*R[d],f+2*D[d]
  if 0<=a<8 and 0<=b<8 and (a+b)%2==0:J[i*4+d]=a*4+b//2
N=[F[(i%4)*2+(i//4)%2]+str(i//4+1) for i in range(32)]
V=[]
for p in (-2,-1,0,1,2):
 w=[]
 for i in range(32):
  r,f=i//4,(i%4)*2+(i//4)%2
  if p==0:w.append(0)
  elif abs(p)==2:
   v=300+(3 if 2<=f<=5 and 2<=r<=5 else 0);w.append(v if p>0 else -v)
  else:
   j=i if p>0 else 31-i;r2,f2=j//4,(j%4)*2+(j//4)%2
   v=100+6*r2+(4 if 2<=f2<=5 and 2<=r2<=5 else 0)+(3 if r2==0 and f2 in(0,2,6) else 0);w.append(v if p>0 else -v)
 V.append(tuple(w))
V=tuple(V)
BUD=20000
def E(b):
 s=0
 for i,p in enumerate(b):
  if p:s+=V[p+2][i]
 return s
def C(b,i,s,q,o):
 p=b[i];d=(0,1) if abs(p)==1 and s==1 else (2,3) if abs(p)==1 else (0,1,2,3);j=False
 for x in d:
  m=S[i*4+x];l=J[i*4+x]
  if m>=0 and l>=0 and b[m]*s<0 and b[l]==0:
   j=True;n=b[:];n[l]=n[i];n[i]=0;n[m]=0
   if abs(p)==1 and ((s==1 and l>=28) or (s==-1 and l<4)):n[l]=s*2;o.append((10+len(q),n,q+(l,)))
   else:C(n,l,s,q+(l,),o)
 if not j and len(q)>1:o.append((9+len(q),b,q))
def G(b,s):
 c=[];t=[]
 for i,p in enumerate(b):
  if p*s<=0:continue
  C(b[:],i,s,(i,),c)
  d=(0,1) if abs(p)==1 and s==1 else (2,3) if abs(p)==1 else (0,1,2,3)
  for x in d:
   k=S[i*4+x]
   if k>=0 and b[k]==0:
    n=b[:];n[k]=n[i];n[i]=0;v=0
    if abs(p)==1 and ((s==1 and k>=28) or (s==-1 and k<4)):n[k]=s*2;v=2
    t.append((v,n,(i,k)))
 if c:c.sort(reverse=True);return c
 t.sort(reverse=True);return t
def A(b,s,d,a,z):
 global ND;ND+=1
 if ND>BUD:raise TimeoutError
 if d<=0:return Q(b,s,a,z)
 k=(tuple(b),s,d);y=TT.get(k)
 if y:
  v,f,_=y
  if f==0:return v
  if f==1 and v>a:a=v
  if f==2 and v<z:z=v
  if a>=z:return v
 m=G(b,s)
 if not m:return -10000-d
 w=None
 for dd in (d-1,d+1,d):
  y2=TT.get((tuple(b),s,dd))
  if y2 and y2[2]:
   w=y2[2];break
 if w:
  for k2,x in enumerate(m):
   if x[2]==w:m.insert(0,m.pop(k2));break
 o=-10**9;bp=None;a0=a
 for _,n,q in m:
  v=-A(n,-s,d-1,-z,-a)
  if v>o:o=v;bp=q
  if o>a:a=o
  if a>=z:break
 f=0
 if o<=a0:f=2
 elif o>=z:f=1
 TT[k]=(o,f,bp);return o
def Q(b,s,a,z):
 global ND;ND+=1
 if ND>BUD:raise TimeoutError
 c=[]
 for i,p in enumerate(b):
  if p*s>0:C(b[:],i,s,(i,),c)
 if not c:return E(b)*s
 c.sort(reverse=True)
 o=-10**9
 for _,n,q in c:
  v=-Q(n,-s,-z,-a)
  if v>o:o=v
  if v>a:a=v
  if a>=z:break
 return o
def root(b,s):
 m=G(b,s)
 if len(m)==1:return "".join(N[x] for x in m[0][2])
 global TT,ND;TT={};ND=0;bp=None
 for d in range(1,13):
  try:
   r=[];a=-10**9
   for _,n,q in m:
    v=-A(n,-s,d-1,-10**9,-a);r.append((v,q))
    if v>a:a=v
   r.sort(reverse=True);bp=r[0][1]
  except TimeoutError:break
 if bp is None:bp=m[0][2]
 return "".join(N[x] for x in bp)
def board(p):
 return [{".":0,"b":1,"B":2,"w":-1,"W":-2}[c] for c in p.split()[0]]
TT={};ND=0
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":root(board(g["position"]),1 if g["position"].split()[1]=="b" else -1)})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
