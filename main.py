import os,json,urllib.request as u
E=os.environ;U=E['MAKEFUN_ENV_URL']
def q(f,r):return r*4+(f-(r&1))//2
def fr(i):
 r=i//4;return 2*(i%4)+(r&1),r
N=[]
for i in range(32):
 f,r=fr(i);l=[]
 for d,e in((-1,1),(1,1),(-1,-1),(1,-1)):
  g,h=f+d,r+e
  if 0<=g<8 and 0<=h<8:l.append((q(g,h),d,e))
 N.append(l)
PM=[(i//4)*6+(3 if 2<=(2*(i%4)+(i//4&1))<=5 else 0)+(6 if i<4 else 0) for i in range(32)]
PK=[6-abs(2*(i%4)+(i//4&1)-3)-abs(i//4-3) for i in range(32)]
def jc(B,s,d,p,c):
 f,r=fr(s);o=[]
 for t,a,e in N[s]:
  if e*d<0 and B[s]%2:continue
  v=B[t]
  if v and (v>2)!=(d<0):
   g,h=f+2*a,r+2*e
   if 0<=g<8 and 0<=h<8:
    l=q(g,h)
    if not B[l]:
     x=B[s];B[s]=0;B[t]=0;B[l]=x
     if x%2 and (h==7 and d>0 or h==0 and d<0):o.append((p+(l,),c+((t,v),)))
     else:
      w=jc(B,l,d,p+(l,),c+((t,v),));o+=w if w else[(p+(l,),c+((t,v),))]
     B[s]=x;B[t]=v;B[l]=0
 return o
def gen(B,d):
 c=[]
 for i in range(32):
  if B[i] and (B[i]>2)==(d<0):c+=jc(B,i,d,(i,),())
 if c:return c
 s=[]
 for i in range(32):
  v=B[i]
  if v and (v>2)==(d<0):
   for t,a,e in N[i]:
    if e*d<0 and v%2:continue
    if not B[t]:s.append(((i,t),()))
 return s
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
T={};NB=12000;NC=0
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
 ms=gen(B,d)
 if not ms:return -9999+pl
 if dp<=0:
  s=ev(B,d)
  if dp<=-8 or not ms[0][1]:return s
  a=max(a,s)
  if a>=b:return s
 else:s=-99999
 ms.sort(key=lambda m:len(m[1]),reverse=True)
 if en and en[3]:
  try:
   ms.remove(en[3]);ms.insert(0,en[3])
  except ValueError:pass
 bm=None;ao=a
 for m in ms:
  x=ap(B,m,d);v=-sr(B,-d,dp-1,-b,-a,pl+1);un(B,m,x)
  if v>s:s=v;bm=m
  if v>a:a=v
  if a>=b:break
 T[k]=(dp,s,0 if ao<s<b else 1 if s>=b else 2,bm)
 return s
def best(B,d,nc):
 global NC
 ms=gen(B,d)
 if not ms:return None
 if len(ms)==1:return ms[0],0
 if nc>=39:
  c=[m for m in ms if m[1]]
  if c:ms=c
 ms.sort(key=lambda m:len(m[1]),reverse=True)
 bm=ms[0];bs=-99999
 for dp in range(1,14):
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
 f,r=fr(i);return chr(97+f)+str(r+1)
def post(p,o):
 r=u.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 with u.urlopen(r) as f:return json.load(f)
MP={'.':0,'b':1,'B':2,'w':3,'W':4}
def main():
 while 1:
  g=post('/game',{})
  if g.get('status')=='done':break
  n=g['game']
  while g.get('status')=='your_move':
   p=g['position'].split();B=[MP[c] for c in p[0]];d=1 if p[1]=='b' else -1
   r=best(B,d,int(p[2]))
   if r is None:
    g=post('/resign',{'game':n});break
   mv,sc=r
   if sc<=-800:
    g=post('/resign',{'game':n});break
   try:g=post('/move',{'game':n,'move':''.join(nm(i) for i in mv[0])})
   except Exception:
    done=False
    for lm in g.get('legal_moves',[]):
     try:g=post('/move',{'game':n,'move':lm});done=True;break
     except Exception:pass
    if not done:
     g=post('/resign',{'game':n});break
main()
