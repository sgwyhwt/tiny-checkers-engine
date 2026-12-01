import os,json,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
def q(f,r):return r*4+(f-(r&1))//2
N=[];J=[]
for i in range(32):
 r=i//4;f=2*(i%4)+(r&1);n=[];j=[]
 for a,e in((-1,1),(1,1),(-1,-1),(1,-1)):
  g=f+a;h=r+e
  if 0<=g<8 and 0<=h<8:
   t=q(g,h);n.append((t,e))
   g2=f+2*a;h2=r+2*e
   if 0<=g2<8 and 0<=h2<8:j.append((t,q(g2,h2),e))
 N.append(n);J.append(j)
PM=[(i//4)*6+(3 if 2<=2*(i%4)+(i//4&1)<=5 else 0)+(6 if i<4 else 0) for i in range(32)]
PK=[6-abs(2*(i%4)+(i//4&1)-3)-abs(i//4-3) for i in range(32)]
def jc(B,s,d,p,c):
 o=[]
 for t,l,e in J[s]:
  if e*d<0 and B[s]%2:continue
  v=B[t]
  if v and (v>2)!=(d<0) and not B[l]:
   x=B[s];B[s]=0;B[t]=0;B[l]=x
   if x%2 and (l//4==7 and d>0 or l//4==0 and d<0):o.append((p+(l,),c+((t,v),)))
   else:
    w=jc(B,l,d,p+(l,),c+((t,v),));o+=w if w else[(p+(l,),c+((t,v),))]
   B[s]=x;B[t]=v;B[l]=0
 return o
def gen(B,d):
 c=[];s=[]
 for i in range(32):
  v=B[i]
  if v and (v>2)==(d<0):
   m=v%2
   for t,l,e in J[i]:
    if e*d<0 and m:continue
    w=B[t]
    if w and (w>2)!=(d<0) and not B[l]:c+=jc(B,i,d,(i,),());break
   else:
    for t,e in N[i]:
     if e*d<0 and m:continue
     if not B[t]:s.append(((i,t),()))
 return c or s
def gc(B,d):
 c=[];h=0
 for i in range(32):
  v=B[i]
  if v and (v>2)==(d<0):
   m=v%2
   for t,l,e in J[i]:
    if e*d<0 and m:continue
    w=B[t]
    if w and (w>2)!=(d<0) and not B[l]:c+=jc(B,i,d,(i,),());break
   else:
    for t,e in N[i]:
     if e*d<0 and m:continue
     if not B[t]:h=1;break
 return c,h
def ev(B,d):
 t=0
 for i,v in enumerate(B):
  if v==1:t+=100+PM[i]
  elif v==2:t+=170+PK[i]
  elif v==3:t-=100+PM[31-i]
  elif v==4:t-=170+PK[31-i]
 return t*d
def ap(B,m,d):
 p=m[0];x=B[p[0]];B[p[0]]=0
 for c,v in m[1]:B[c]=0
 e=p[-1];r=e//4
 B[e]=x+1 if x%2 and(r==7 and d>0 or r==0 and d<0)else x
 return x
def un(B,m,x):
 p=m[0];B[p[-1]]=0;B[p[0]]=x
 for c,v in m[1]:B[c]=v
T={};NC=0;H=[0]*1024
class X(Exception):pass
def sr(B,d,dp,a,b,pl):
 global NC
 NC+=1
 if NC>NB:raise X
 k=(bytes(B),d);en=T.get(k)
 if en and en[0]>=dp:
  s=en[1]
  if en[2]==0:return s
  if en[2]==1 and s>=b:return s
  if en[2]==2 and s<=a:return s
 if dp<=0:
  ms,h=gc(B,d)
  if not ms:return ev(B,d) if h else -9999+pl
  s=ev(B,d)
  if dp<=-8:return s
  a=max(a,s)
  if a>=b:return s
 else:
  ms=gen(B,d)
  if not ms:return -9999+pl
  s=-99999
 ms.sort(key=lambda m:len(m[1])*99999+H[m[0][0]*32+m[0][-1]],reverse=True)
 if en and en[3] in ms:ms.remove(en[3]);ms.insert(0,en[3])
 bm=None;ao=a
 for m in ms:
  x=ap(B,m,d)
  if m is ms[0]:v=-sr(B,-d,dp-1,-b,-a,pl+1);w=1
  else:
   v=-sr(B,-d,dp-1,-a-1,-a,pl+1);w=a<v<b
   if w:v=-sr(B,-d,dp-1,-b,-a,pl+1)
  un(B,m,x)
  if(w or v>=b)and v>s:s=v;bm=m
  if v>a:a=v
  if a>=b:
   if not m[1]:H[m[0][0]*32+m[0][-1]]+=dp*dp
   break
 T[k]=(dp,s,0 if ao<s<b else 1 if s>=b else 2,bm)
 return s
def best(B,d,nc):
 global NC,NB
 ms=gen(B,d)
 if not ms:return None
 if len(ms)==1:return ms[0],0
 pc=32-B.count(0)
 NB=6250 if pc>16 else 11250 if pc>10 else 20000
 ms.sort(key=lambda m:len(m[1])*99999+H[m[0][0]*32+m[0][-1]],reverse=True)
 bm=ms[0];bs=-99999
 for dp in range(1,13):
  NC=0
  try:
   a=-99999;cm=ms[0];cs=-99999
   for m in ms:
    x=ap(B,m,d);v=-sr(B,-d,dp-1,-99999,-a,1);un(B,m,x)
    if v>cs:cs=v;cm=m
    if v>a:a=v
   bm,bs=cm,cs;ms.remove(bm);ms.insert(0,bm)
  except X:break
 return bm,bs
def nm(i):
 r=i//4;return chr(97+2*(i%4)+(r&1))+str(r+1)
def post(p,o):
 r=u.Request(U+p,data=json.dumps(o).encode())
 with u.urlopen(r) as f:return json.load(f)
def main():
 while 1:
  g=post('/game',{})
  if g.get('status')=='done':break
  n=g['game']
  while g.get('status')=='your_move':
   p=g['position'].split();B=['.bBwW'.index(c) for c in p[0]];d=1 if p[1]=='b' else -1
   r=best(B,d,int(p[2]))
   if r is None:
    g=post('/resign',{'game':n});break
   mv,sc=r
   if sc<=-800:
    g=post('/resign',{'game':n});break
   try:g=post('/move',{'game':n,'move':''.join(nm(i) for i in mv[0])})
   except Exception:
    try:g=post('/move',{'game':n,'move':''.join(nm(i) for i in mv[0])})
    except Exception:g=post('/resign',{'game':n});break
main()
