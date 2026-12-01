import json,os,urllib.request as u
M=100000;N=0;TT={};KI=[[0,0]for _ in range(200)];BD=11000;KV=200
DR=(1,1,-1,-1);DF=(-1,1,-1,1);ST=[-1]*128;JU=[-1]*128;BI=[1<<i for i in range(32)]
CR=(0xF0000000,15);MP=[];KP=[];SN=[]
for q in range(32):
 r=q//4;f=q%4*2+r%2
 for d in range(4):
  a=r+DR[d];c=f+DF[d]
  if 0<=a<8 and 0<=c<8:ST[q*4+d]=a*4+c//2
  a+=DR[d];c+=DF[d]
  if 0<=a<8 and 0<=c<8:JU[q*4+d]=a*4+c//2
 MP.append([0,0,2,4,7,11,16,0][r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0))
 KP.append(3*(min(f,7-f)+min(r,7-r))-6)
 SN.append(chr(97+f)+str(r+1))
def G(b,w,k,s):
 u=b if s==0 else w;t=w if s==0 else b;o=b|w;z=[]
 def J(q,g,o,t,a,p):
  y=0;f=0 if g else 2*s;l=3 if g else f+1
  for d in range(f,l+1):
   n=JU[q*4+d]
   if n<0 or o&BI[n]:continue
   m=ST[q*4+d]
   if not t&BI[m]:continue
   y=1;v=a|BI[m]
   if not g and CR[s]&BI[n]:z.append((p+(n,),v,1))
   else:J(n,g,o&~BI[m],t&~BI[m],v,p+(n,))
  if not y and a:z.append((p,a,0))
 m=u
 while m:
  x=m&-m;q=x.bit_length()-1;m^=x;J(q,k&BI[q],o&~BI[q],t,0,(q,))
 if z:return list({(v[0][-1],v[1]):v for v in z}.values()),1
 m=u
 while m:
  x=m&-m;q=x.bit_length()-1;m^=x;g=k&BI[q];f=0 if g else 2*s;l=3 if g else f+1
  for d in range(f,l+1):
   n=ST[q*4+d]
   if n>=0 and not o&BI[n]:z.append(((q,n),0,1 if not g and CR[s]&BI[n] else 0))
 return z,0
def A(b,w,k,s,v):
 p,a,c=v;f=p[0];t=p[-1];was=k&BI[f]
 if s==0:b=b&~BI[f]|BI[t];w&=~a
 else:w=w&~BI[f]|BI[t];b&=~a
 k=k&~a&~BI[f]
 if was or c:k|=BI[t]
 return b,w,k
def E(b,w,k,s):
 m=0;p=0;y=0;o=b|w
 for v,z in((b,1),(w,-1)):
  while v:
   x=v&-v;q=x.bit_length()-1;v^=x
   j=q if z>0 else 31-q;t=KP[j];u=MP[j]
   if k&BI[q]:m+=z*KV;p+=z*t;D=(0,1,2,3)
   else:m+=z*100;p+=z*u;D=(0,1)if z>0 else(2,3)
   for d in D:y+=z*((n:=ST[q*4+d])>=0 and not o>>n&1)
 n=o.bit_count();r=m+p+3*y+int(m*(24-n)/96)
 return r if s==0 else -r
X=Exception
def S(b,w,k,s,q,g,d,a,be,y):
 global N;N+=1
 if N>BD:raise X
 if q>=40:return 0
 v,c=G(b,w,k,s)
 if not v:return -M+y
 if g>=400:return 0
 if d<=0 and not c:return E(b,w,k,s)
 if d<0:d=0
 h=b|(w<<32)|(k<<64)|(s<<96)|(q<<97);t=TT.get(h);u=t[3] if t else None
 if t and t[0]>=d:
  r,f=t[1],t[2]
  if f==0 or f==1 and r>=be or f==2 and r<=a:return r
 def o(mv):
  p,cc,cr=mv
  if mv==u:return 1<<40
  if cc:return 1000000+cc.bit_count()*1000+(cc&k).bit_count()*500+(100 if cr else 0)
  if cr:return 500000
  L=KI[y]
  if mv==L[0]:return 400000
  if mv==L[1]:return 300000
  return 0
 v.sort(key=o,reverse=True)
 B=-M-1;A0=a
 for i,mv in enumerate(v):
  nb,nw,nk=A(b,w,k,s,mv);z=lambda al,bt:-S(nb,nw,nk,s^1,0 if mv[1] else q+1,g+1,d-1,al,bt,y+1)
  r=z(-be,-a) if i==0 else z(-a-1,-a)
  if i and a<r<be:r=z(-be,-a)
  if r>B:B=r;W=mv
  if r>a:a=r
  if a>=be:
   if not mv[1] and not mv[2]:
    L=KI[y]
    if mv!=L[0]:L[1]=L[0];L[0]=mv
   break
 f=(B>=be)+2*(B<=A0)
 TT[h]=(d,B,f,W)
 return B
def R(b,w,k,s,q,g):
 global N,BD
 if len(TT)>250000:TT.clear()
 n=(b|w).bit_count();BD=14000 if n<9 else 16000 if n<17 else 9000;BD//=1+(g>140)
 v,_=G(b,w,k,s)
 if len(v)==1:return v[0]
 v.sort(key=lambda mv:(mv[1].bit_count(),mv[2]),reverse=True)
 B=v[0];N=0
 for d in range(1,31):
  try:
   a=-M-1;z=[]
   for mv in v:
    nb,nw,nk=A(b,w,k,s,mv)
    r=-S(nb,nw,nk,s^1,0 if mv[1] else q+1,g+1,d-1,-M-1,-a,1)
    z.append((r,mv))
    if r>a:a=r
   z.sort(key=lambda x:-x[0]);v=[mv for _,mv in z];B=v[0]
   if z[0][0]>=M-200:break
  except X:break
 return B
def C(t,g):
 s,side,q=t.split();b=w=k=0
 for i,ch in enumerate(s):
  if ch=='b':b|=BI[i]
  elif ch=='B':b|=BI[i];k|=BI[i]
  elif ch=='w':w|=BI[i]
  elif ch=='W':w|=BI[i];k|=BI[i]
 mv=R(b,w,k,0 if side=='b' else 1,int(q),g)
 return ''.join(SN[x] for x in mv[0])
U=os.getenv("MAKEFUN_ENV_URL") or exit("no env")
def post(p,bo):
 r=u.Request(U+p,json.dumps(bo).encode())
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception as e:exit(e)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":C(g["position"],g["plies"])})
