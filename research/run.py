import os,sys,time,csv,platform
from pathlib import Path
os.chdir(Path(__file__).parent)
sys.path.insert(0,'project')
import numpy as np
from woa import WOA
from gwo import GWO
from benchmark_functions import BENCHMARKS as B
from concurrent.futures import ProcessPoolExecutor
def pair(job):
 case,name,s=job
 d={'D10':10,'D50':50}.get(case,30)
 n={'N20':20,'N50':50}.get(case,30)
 b=B[name]; l,u=b['lb'],b['ub']
 offset=(u-l)*.2*np.where(np.arange(d)%2,1,-1) if case=='Shift' else np.zeros(d)
 target=b['optimal_position'](d)+offset
 assert min(target)>l and max(target)<u and abs(b['function'](target-offset))<1e-10
 def objective(x):
  nonlocal count
  count+=1
  return b['function'](x-offset if case=='Shift' else x)
 out=[];initial=None
 for j,cls in enumerate([WOA,GWO][::1 if s%2==0 else -1]):
  count=0
  model=cls(objective,d,l,u,n,500,seed=s)
  start=time.perf_counter()
  pos,y,h=model.optimize()
  elapsed=time.perf_counter()-start
  X=np.asarray(model.position_history)
  if initial is None: initial=X[0]
  assert np.array_equal(initial,X[0]) and count==501*n and len(h)==501 and np.all(np.isfinite(h)) and X.min()>=l and X.max()<=u
  assert y==h[-1] and y==b['function'](pos-offset)
  if cls==WOA:assert np.all(np.diff(h)<=0)
  out.append(([case,name,d,n,s,cls.__name__,j+1,count,y,min(h),elapsed,int(abs(y)<=1e-6)],h))
 return out
if __name__=='__main__':
 print(platform.platform(),platform.processor(),platform.python_version(),np.__version__,os.cpu_count(),flush=True)
 for group,cases,workers in [('baseline',['Base'],1),('sensitivity',['Shift','D10','D50','N20','N50'],8)]:
  with open(group+'.csv','w',newline='') as f,open(group+'_history.csv','w',newline='') as g,ProcessPoolExecutor(workers) as pool:
   a=csv.writer(f);z=csv.writer(g)
   a.writerow('case function D N seed algorithm order calls final best seconds success'.split())
   z.writerow(['case','function','seed','algorithm',*range(501)])
   for rows in pool.map(pair,[(c,b,s) for c in cases for b in B for s in range(42,72)]):
    for r,h in rows:a.writerow(r);z.writerow([r[0],r[1],r[4],r[5],*h])
    f.flush();g.flush()
