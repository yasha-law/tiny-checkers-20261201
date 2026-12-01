import json,os,sys,urllib.request as U,urllib.error as E
R=[i//4 for i in range(32)];F=[(i%4)*2+i//4%2 for i in range(32)]
N=[]
for i in range(32):
 r,f=R[i],F[i];a=[]
 for d,e in((1,-1),(1,1),(-1,-1),(-1,1)):
  p,q,s,t=r+d,f+e,r+2*d,f+2*e
  a.append((p*4+q//2 if 0<=p<8 and 0<=q<8 else -1,s*4+t//2 if 0<=s<8 and 0<=t<8 else -1))
 N.append(a)
P=[0,0,0,0,0,1,1,0,0,1,2,2,1,0,0,0,0,0,1,2,2,1,0,0,0,1,2,2,1,0,0,0]
I=100000;B=22000;M=9000;K=0;Q=False;T={};V={};L={}
class D(Exception):pass
def J(b,x,p,o):
 c=b[x];r=R[x];v=0
 for m,z in N[x]:
  if m<0 or z<0:continue
  q=b[m]
  if q==0 or(q<3)==(c<3) or b[z]:continue
  if c==1 and R[z]<r or c==3 and R[z]>r:continue
  v=1;n=b[:];n[x]=0;n[m]=0;u=c
  if c==1 and R[z]==7:u=2
  elif c==3 and R[z]==0:u=4
  n[z]=u
  if u!=c:o.append(p+(z,))
  else:J(n,z,p+(z,),o)
 if not v and len(p)>1:o.append(p)
def C(b,s):
 o=[];k=s=='b'
 for x,p in enumerate(b):
  if p and(p<3)==k:J(b,x,(x,),o)
 return o
def G(b,s):
 c=C(b,s)
 if c:return c
 o=[];k=s=='b'
 for x,p in enumerate(b):
  if p==0 or(p<3)!=k:continue
  r=R[x]
  for m,z in N[x]:
   if m<0 or b[m]:continue
   if p==1 and R[m]<r or p==3 and R[m]>r:continue
   o.append((x,m))
 return o
def A(b,v):
 n=b[:];p=n[v[0]];n[v[0]]=0
 for a,c in zip(v,v[1:]):
  if abs(R[a]-R[c])==2:n[((R[a]+R[c])//2)*4+((F[a]+F[c])//2)//2]=0
 if p==1 and R[v[-1]]==7:p=2
 elif p==3 and R[v[-1]]==0:p=4
 n[v[-1]]=p;return n
def Vv(b,s):
 t=0
 for i,p in enumerate(b):
  if p==0:continue
  if p==1:v=100+9*R[i]+P[i]+(6 if R[i]==0 else 0)+(12 if R[i]==6 else 0);t+=v
  elif p==2:t+=300+P[i]
  elif p==3:v=100+9*(7-R[i])+P[i]+(6 if R[i]==7 else 0)+(12 if R[i]==1 else 0);t-=v
  else:t-=300+P[i]
 return t if s=='b' else -t
def S(b,s,a,z,q):
 global K
 K+=1
 if K>B:raise D
 t=Vv(b,s)
 if t>=z:return z
 if t>a:a=t
 o='w' if s=='b' else 'b';m=C(b,s)
 if not m:
  if not G(b,s):return -M
  return a
 if q<=0:return a
 m.sort(key=len,reverse=True)
 for v in m:
  x=-S(A(b,v),o,-z,-a,q-1)
  if x>=z:return z
  if x>a:a=x
 return a
def H(b,s,d,a,z):
 global K
 K+=1
 if K>B:raise D
 k=(bytes(b),s,d);e=T.get(k)
 if e:
  v,f=e
  if f==0:return v
  if f==1 and v>=z:return v
  if f==2 and v<=a:return v
 m=G(b,s)
 if not m:return -(M+d)
 if d==0:return Vv(b,s) if Q else S(b,s,a,z,6)
 o='w' if s=='b' else 'b';a0=a;w=V.get((bytes(b),s));l=L.get(d,[])
 m.sort(key=lambda v:(0,0) if v==w else(1,0) if v in l else(2,-len(v)))
 y=None;v=-I
 for x in m:
  u=-H(A(b,x),o,d-1,-z,-a)
  if u>v:v=u;y=x
  if u>a:a=u
  if a>=z:break
 if v<=a0:f=2
 elif v>=z:f=1; 
 else:f=0
 if f==1 and len(y)==2:
  g=L.setdefault(d,[])
  if y not in g:g.insert(0,y);del g[2:]
 T[k]=(v,f)
 if y:V[(bytes(b),s)]=y
 return v
def Y(p,l):
 global K,Q
 a=p.split();d={'.':0,'b':1,'B':2,'w':3,'W':4};b=[d[c] for c in a[0]];s=a[1]
 m=[tuple((int(t[j+1])-1)*4+(ord(t[j])-97)//2 for j in range(0,len(t),2)) for t in l]
 if len(m)==1:return l[0]
 o='w' if s=='b' else 'b';e=min(m,key=lambda v:Vv(A(b,v),o));c={}
 for n in range(1,40):
  K=0;Q=n==1;m.sort(key=lambda v:c.get(v,0),reverse=True);v=[];u=True
  try:
   for x in m:v.append((-H(A(b,x),o,n-1,-I,I),x))
  except D:u=False
  if not u:break
  for x,w in v:c[w]=x
  e=max(v)[1]
 Q=False;return ''.join(chr(F[x]+97)+str(R[x]+1) for x in e)
W=os.environ.get('MAKEFUN_ENV_URL')
def O(p,d):
 if not W:sys.exit('MAKEFUN_ENV_URL is not set')
 q=U.Request(W+p,data=json.dumps(d).encode(),headers={'content-type':'application/json'})
 for _ in range(3):
  try:
   with U.urlopen(q) as r:return json.load(r)
  except E.HTTPError as e:sys.exit(f'{p}: HTTP {e.code}')
  except Exception:continue
 sys.exit(f'{p}: no response')
def main():
 while True:
  g=O('/game',{})
  if g['status']=='done':break
  T.clear();V.clear();L.clear()
  while g['status']=='your_move':g=O('/move',{'game':g['game'],'move':Y(g['position'],g['legal_moves'])})
  print('game',g['game'],g['outcome'],g['reason'],file=sys.stderr)
if __name__=='__main__':main()
