import sys,os
T={};N=[0];L=30000
def R(p):return divmod(p,8)
def C(b,s,p,q,o):
 v=b[p];k=abs(v)==2;x,y=R(p);d=((-1,-1),(-1,1),(1,-1),(1,1))if k else((-s,-1),(-s,1));f=0
 for a,e in d:
  u,v=x+a,y+e;w,z=x+2*a,y+2*e
  if 0<=w<8 and 0<=z<8 and b[u*8+v]*s<0 and b[w*8+z]==0:
   f=1;n=b[:];n[u*8+v]=0;n[p]=0;t=v;g=0
   if abs(v)==1 and((s==1 and w==0)or(s==-1 and w==7)):t=s*2;g=1
   n[w*8+z]=t;t=q+[w*8+z]
   if g:o.append(tuple(t))
   else:
    l=len(o);C(n,s,w*8+z,t,o)
    if len(o)==l:o.append(tuple(t))
 return f
def G(b,s):
 c=[]
 for p in range(64):
  if b[p]*s>0:C(b,s,p,[p],c)
 if c:c.sort(key=lambda m:-len(m));return c
 m=[]
 for p in range(64):
  if b[p]*s<=0:continue
  k=abs(b[p])==2;x,y=R(p);d=((-1,-1),(-1,1),(1,-1),(1,1))if k else((-s,-1),(-s,1))
  for a,e in d:
   u,v=x+a,y+e
   if 0<=u<8 and 0<=v<8 and b[u*8+v]==0:m.append((p,u*8+v))
 return m
def A(b,m,s):
 n=b[:];p=m[0];v=n[p];n[p]=0
 for a,b_ in zip(m,m[1:]):
  x,y=R(a);u,v2=R(b_)
  if abs(u-x)==2:n[(x+u)//2*8+(y+v2)//2]=0
 l=m[-1];x,_=R(l);t=v
 if abs(v)==1 and((s==1 and x==0)or(s==-1 and x==7)):t=s*2
 n[l]=t;return n
def E(b):
 s=0
 for p in range(64):
  v=b[p]
  if not v:continue
  r,c=R(p);d=6 if 2<=r<=5 and 2<=c<=5 else 0
  if v==1:s+=100+(7-r)*7+d+(4 if r==7 else 0)
  elif v==2:s+=300+d
  elif v==-1:s-=100+r*7+d+(4 if r==0 else 0)
  else:s-=300+d
 return s
def S(b,d,a,be,s):
 N[0]+=1
 if N[0]>L:raise StopIteration
 k=(tuple(b),s,d)
 if k in T:return T[k]
 if d==0:
  v=E(b)*s;T[k]=v;return v
 m=G(b,s)
 if not m:
  v=-10000-d;T[k]=v;return v
 w=-100000
 for x in m:
  v=-S(A(b,x,s),d-1,-be,-a,-s)
  if v>w:w=v
  if w>a:a=w
  if a>=be:break
 T[k]=w;return w
def B(b,s):
 m=G(b,s)
 if not m:return None
 if len(m)==1:return m[0]
 z=m[0];N[0]=0;T.clear()
 for d in(2,4,6,8):
  c=None;v=-100000;a=-100000;e=100000
  try:
   for x in m:
    q=-S(A(b,x,s),d-1,-e,-a,-s)
    if q>v:v=q;c=x
    if q>a:a=q
  except StopIteration:break
  if c:
   z=c;m.remove(z);m.insert(0,z)
 return z
def I():
 b=[0]*64
 for r in range(3):
  for c in range(8):
   if(r+c)%2:b[r*8+c]=-1
 for r in range(5,8):
  for c in range(8):
   if(r+c)%2:b[r*8+c]=1
 return b
def M(m):
 f="abcdefgh";s=""
 for p in m:
  r,c=R(p);s+=f[c]+str(8-r)
 return s
def P(s):
 f="abcdefgh";o=[]
 for i in range(0,len(s),2):o.append((8-int(s[i+1]))*8+f.index(s[i]))
 return tuple(o)
def D(b,s):
 # stdin/stdout + env best-effort: if MAKEFUN_ENV_URL set, try HTTP JSON loop
 u=os.environ.get("MAKEFUN_ENV_URL")
 if not u:return
 try:
  import urllib.request,json
  while True:
   try:
    d=json.loads(urllib.request.urlopen(u,timeout=5).read())
   except Exception:break
   # try common keys; if no board, break (protocol unverified - see README)
   bd=d.get("board") or d.get("position") or d.get("fen")
   if not bd:break
   # board as 64-char string w/W/b/B/. expected; else break
   if isinstance(bd,str) and len(bd)==64:
    mp={".":0,"w":1,"W":2,"b":-1,"B":-2};bb=[mp.get(ch,0) for ch in bd];sd=d.get("side",d.get("to_move",1))
    if sd in("black","b",-1):sd=-1
    else:sd=1
    mv=B(bb,sd)
    if not mv:break
    ms=M(mv)
    try:urllib.request.urlopen(urllib.request.Request(u,data=json.dumps({"move":ms}).encode(),headers={"Content-Type":"application/json"}),timeout=5)
    except Exception:break
   else:break
 except Exception:pass
if __name__=="__main__":
 D(I(),1)
 b=I();s=1
 if len(sys.argv)>1:
  a=sys.argv[1]
  if len(a)==64:
   mp={".":0,"w":1,"W":2,"b":-1,"B":-2};b=[mp.get(ch,0) for ch in a];s=int(sys.argv[2]) if len(sys.argv)>2 else 1
  else:
   q=P(a);w=1 if b[q[0]]>0 else -1;b=A(b,q,w);s=-w
 m=B(b,s)
 print(M(m) if m else "resign")
