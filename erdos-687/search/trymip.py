from extend import *
import random
k=int(sys.argv[1])
r=random.Random(int(sys.argv[2]))
src=sys.argv[3]
pp=read('origin/'+src+str(k)+'.txt')
D=interval(pp)[1]
def test(pp,l,rgt,t):
 rr,lo=solve(pp,l,rgt,t,1.2)
 if rr:
  a,b=interval(rr)
  if b-a>D:
   out=Path('better')/('mip%d_%d_t%d_%s.txt'%(k,b-a,t,sys.argv[2]))
   out.write_text(f'{k} {b-a} {t} {l} {rgt}\n'+''.join(f'{p} {(res-a)%p}\n' for p,res in rr))
   print('ok',out,flush=True)
   return read(out),b-a
 return pp,D
for i in range(120):
 t=int(r.uniform(0.46,0.75)*k)
 q=2*r.randint(1,5)
 l=r.choice([0,q])
 if i%3==0:q=2;l=2*(i%2)
 pp,D=test(pp,-l,D+q-l,t)
 if i%15==0: print(i,D,flush=True)
