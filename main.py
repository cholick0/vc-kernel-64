import os
B=[1<<i for i in range(40)]
def solve(n,adj):
 full=(1<<n)-1
 total=0
 deg=[a.bit_count() for a in adj]
 stack=[i for i in range(n) if deg[i]<=1]
 alive=full
 while stack:
  v=stack.pop()
  if not alive>>v&1 or deg[v]>1:continue
  total+=1
  rem=(adj[v]&alive)|B[v]
  r=rem
  while r:
   b=r&-r;u=b.bit_length()-1;r^=b
   nn=adj[u]&alive&~rem
   while nn:
    bb=nn&-nn;w=bb.bit_length()-1;nn^=bb
    deg[w]-=1
    if deg[w]<=1:stack.append(w)
  alive&=~rem
 rest=alive
 # complement adjacency only pays off if the kernel left a core to search
 cadj=[full^adj[i]^B[i] for i in range(n)] if rest else adj
 while rest:
  lsb=rest&-rest;comp=lsb;fr=lsb
  while fr:
   nb=0;f=fr
   while f:
    b=f&-f;nb|=adj[b.bit_length()-1];f^=b
   fr=nb&rest&~comp;comp|=fr
  rest^=comp
  cand=comp;best=[0];m=comp
  while m:
   b=m&-m;v=b.bit_length()-1;m^=b
   if cand>>v&1:best[0]+=1;cand&=~(adj[v]|b)
  def expand(depth,P,cadj=cadj,best=best):
   verts=[];colors=[];va=verts.append;ca=colors.append
   color=0;p=P
   while p:
    color+=1;avail=p
    while avail:
     l=avail&-avail;v=l.bit_length()-1
     va(v);ca(color);p&=~l;avail&=~(l|cadj[v])
   for i in range(len(verts)-1,-1,-1):
    if depth+colors[i]<=best[0]:return
    v=verts[i];newP=P&cadj[v]
    if newP:expand(depth+1,newP)
    elif depth+1>best[0]:best[0]=depth+1
    P&=~B[v]
  expand(0,comp)
  total+=best[0]
 return n-total
def main():
 d=os.environ.get('MAKEFUN_INPUT_DIR','/input')
 o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
 name=[f for f in os.listdir(d) if f.endswith('.in')][0]
 nums=list(map(int,open(os.path.join(d,name),'rb').read().split()))
 p=1;ans=[]
 for _ in range(nums[0]):
  n=nums[p];m=nums[p+1];p+=2
  adj=[0]*n
  for i in range(p,p+2*m,2):
   u=nums[i];v=nums[i+1];adj[u]|=B[v];adj[v]|=B[u]
  p+=2*m
  ans.append(str(solve(n,adj)))
 os.makedirs(o,exist_ok=True)
 open(os.path.join(o,name[:-3]+'.out'),'w').write('\n'.join(ans)+'\n')
main()
