from extend import *
import os,random
from inspect_one import read as getdata, verify
k,seed,count=map(int,sys.argv[1:4])
r=random.Random(seed)
def latest():
 paths=list(Path('better').glob('*'+str(k)+'_*.txt'))+list(Path('origin').glob('[wx]'+str(k)+'.txt'))
 paths=[f for f in paths if int(f.read_text().split()[0])==k]
 file=max(paths,key=lambda f:getdata(f)[1])
 return read(file), getdata(file)[1]
pp,D=latest()
for i in range(count):
 t=round(k*r.uniform(.48 if k<=200 else .67,.75 if k<=200 else .88))
 if r.randrange(5)==0: t=round(k*r.uniform(.36,.6))
 if i%7==0:pp,D=latest()
 # shift window beyond both ends including sliding
 a=2*r.choice([1,1,1,2,2,3,4,6,8,10,15,20,30,50,80])
 if k>=500:a*=3
 if r.randrange(2)==0: a=2
 left=2*r.choice([0,0,0,0,0,1,-1,-3,-7,-10,-15,-20,-40,-60,-100])
 right=a-left
 if r.randrange(2):left,right=right,left
 rr,cost=solve(pp,-left,D+right,t,r.choice([1.1,1.6,2.1,3.1]))
 if rr:
  x,y=interval(rr)
  if y-x>D:
   D=y-x
   pp=[(p,(res-x)%p) for p,res in rr]
   assert verify(k,D,[a for p,a in pp],False)
   file=Path(f'better/lns{k}_{D}_{seed}_{i}.txt')
   f2=file.with_suffix('.temp')
   f2.write_text(f'{k} {D} {t} {left} {right}\n'+''.join(f'{p} {res}\n' for p,res in pp))
   f2.replace(file)
   print(file,flush=True)
 if i%30==0: print('at',i,D,flush=True)
