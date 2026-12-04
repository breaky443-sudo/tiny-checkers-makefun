import json as j,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
def P(p,b):
 q=u.Request(E+p,data=j.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return j.load(r)
 except Exception as e:sys.exit(str(e))
N=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);d=[]
 for a,c in((-1,-1),(-1,1),(1,-1),(1,1)):
  x=r+a;y=f+c
  if 0<=x<8 and 0<=y<8 and (x+y)%2==0:
   A=x*4+(y//2 if x%2==0 else (y-1)//2);x+=a;y+=c
   L=x*4+(y//2 if x%2==0 else (y-1)//2) if 0<=x<8 and 0<=y<8 and (x+y)%2==0 else -1
   d.append((A,L))
  else:d.append((-1,-1))
 N.append(d)
A=(0,0,2,4,7,11,16,0)
M=tuple(A[i//4]+(3 if 1<i//4<6 and 2<=(i%4)*2+(i//4&1)<6 else 0)-(1 if(i%4)*2+(i//4&1)in(0,7)else 0)+(8 if i<4 and i%4 in(1,3)else 4 if i<4 and i%4==2 else 0) for i in range(32))
def K(i):
 r=i//4;return F[(i%4)*2+(r&1)]+str(r+1)
def R(t):
 p=t.split();b=[0]*32
 for i,c in enumerate(p[0]):b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(c,0)
 return b,1 if p[1]=="b" else -1,int(p[2])
def J(b,i,p,s,t,c):
 r=[]
 D=range(4) if abs(p)==2 else((2,3) if s==1 else(0,1))
 n=0
 for d in D:
  a,l=N[i][d]
  if a>=0 and l>=0 and b[a]*s<0 and b[l]==0:
   n=1;w=b[a];b[a]=0;b[i]=0;b[l]=p
   if abs(p)==1 and(l>=28 if s==1 else l<4):r.append((t+(l,),c+((a,w),)))
   else:r+=J(b,l,p,s,t+(l,),c+((a,w),))
   b[a]=w;b[i]=p;b[l]=0
 if not n and len(t)>1:r.append((t,c))
 return r
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:c+=J(b,i,p,s,(i,),())
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   D=range(4) if abs(p)==2 else((2,3) if s==1 else(0,1))
   for d in D:
    a,_=N[i][d]
    if a>=0 and b[a]==0:m.append(((i,a),()))
 return m
def A(b,m):
 t,c=m;p=b[t[0]];b[t[0]]=0
 for a,_ in c:b[a]=0
 w=p
 if abs(p)==1:
  if p==1 and t[-1]>=28:w=2
  elif p==-1 and t[-1]<4:w=-2
 b[t[-1]]=w;return p
def Z(b,m,p):
 t,c=m;b[t[0]]=p;b[t[-1]]=0
 for a,q in c:b[a]=q
def V(b,s):
 t=0;a=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;q=i if p>0 else 31-i
   if abs(p)==1:v=100+M[q];a+=100 if p*s>0 else -100
   else:
    r=i//4;f=(i%4)*2+(r&1);c=min(f,7-f)+min(r,7-r);v=130+3*c-6;a+=130 if p*s>0 else -130
   t+=v if p*s>0 else -v
 return t+int(a*(24-n)/96)
T={};C=[0];B=20000;L=[0]*128
class D(Exception):pass
def Q(b,s,a,z,n,y):
 C[0]+=1
 if C[0]>B:raise D
 if n>=40:return 0
 t=V(b,s)
 if t>=z:return z
 a=max(a,t)
 m=G(b,s)
 if not m:return -100000+y
 if not m[0][1]:return a
 for x in m:
  p=A(b,x);v=-Q(b,-s,-z,-a,0,y+1);Z(b,x,p)
  if v>=z:return z
  a=max(a,v)
 return a
def S(b,s,d,a,z,y,n):
 C[0]+=1
 if C[0]>B:raise D
 if n>=40:return 0
 k=0;e=0
 if d>=2:
  k=(bytes([x+2 for x in b]),s,n);e=T.get(k)
  if e and e[0]>=d:
   if e[1]==0:return e[2]
   if e[1]==1 and e[2]>=z:return e[2]
   if e[1]==2 and e[2]<=a:return e[2]
 m=G(b,s)
 if not m:return -100000+y
 if d<=0:return Q(b,s,a,z,n,y)
 w=e[3] if e else 0
 m.sort(key=lambda x:(x!=w,-sum((0,100,130)[abs(q)] for _,q in x[1]) if x[1] else -(x==L[y]),x[0]))
 o=-100001;w=None;a0=a
 for x in m:
  p=A(b,x);v=-S(b,-s,d-1,-z,-a,y+1,0 if x[1] else n+1);Z(b,x,p)
  if v>o:o=v;w=x
  a=max(a,v)
  if a>=z:L[y]=x;break
 if d>=2 and k:T[k]=(d,2 if o<=a0 else 1 if o>=z else 0,o,w)
 return o
def H(b,s,n):
 b=b[:];m=G(b,s)
 if len(m)==1:return "".join(K(i) for i in m[0][0])
 m.sort(key=lambda x:(-sum((0,100,130)[abs(q)] for _,q in x[1]),x[0]))
 C[0]=0;o=m[0];d=1
 try:
  while 1:
   v=-100001;a=-100000;g=None
   for x in m:
    p=A(b,x);r=-S(b,-s,d-1,-100000,-a,1,0 if x[1] else n+1);Z(b,x,p)
    if r>v:v=r;g=x
    a=max(a,r)
   o=g;m.remove(o);m.insert(0,o);d+=1
 except D:pass
 return "".join(K(i) for i in o[0])
if __name__=="__main__":
 while 1:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   b,s,n=R(g["position"]);m=H(b,s,n)
   if m not in g["legal_moves"]:m=g["legal_moves"][0]
   g=P("/move",{"game":g["game"],"move":m})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
