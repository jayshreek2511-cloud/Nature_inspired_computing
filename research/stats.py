import os,numpy as np,pandas as pd
from pathlib import Path
from scipy.stats import rankdata
os.chdir(Path(__file__).parent)
b=pd.read_csv('baseline.csv')
assert len(b)==240
old=pd.read_csv('../results/comparison_details.csv') if Path('../results/comparison_details.csv').exists() else None
if old is not None and len(old)==60 and (old.Benchmark=='Rosenbrock').all():print('archive',np.allclose(old.Fitness,b.query("function=='Rosenbrock'").sort_values(['algorithm','seed'],ascending=[False,True]).final))
s=[]
for name,x in b.groupby('function',sort=False):
 a=x.pivot(index='seed',columns='algorithm',values='final')
 delta=a.GWO-a.WOA
 v=delta[delta!=0]
 ranks=(rankdata(abs(v))*2).astype(int)
 dist=np.array([1],dtype=np.int64)
 for r in ranks:dist=np.pad(dist,(r,0))+np.pad(dist,(0,r))
 plus=sum(ranks[v>0]);minus=sum(ranks[v<0]);T=min(plus,minus)
 p=min(1,2*sum(dist[:T+1])/2**len(v))
 s.append([name,len(v),sum(v>0),sum(v<0),T/2,p,(plus-minus)/max(1,plus+minus),np.median(delta)])
t=pd.DataFrame(s,columns='function nonzero Wwins Gwins T p effect medianDiff'.split()).sort_values('p')
t['Holm']=(t.p*np.arange(4,0,-1)).cummax().clip(upper=1)
print(t.to_string(index=False));t.to_csv('tests.csv',index=False)
df=pd.concat([b,pd.read_csv('sensitivity.csv')])
g=df.groupby(['case','function','algorithm'],sort=False)
a=g.agg(runs=('seed','size'),low=('final','min'),high=('final','max'),avg=('final','mean'),med=('final','median'),sd=('final','std'),iqr=('final',lambda x:x.quantile(.75)-x.quantile(.25)),time=('seconds','mean'),mid=('seconds','median'),hits=('success','sum'),calls=('calls','mean'),archive=('best','mean'))
a['rate']=a.hits/a.runs
print(a.loc['Base'].to_string());print(a.med.unstack(0).to_string())
a.to_csv('summary.csv')
h=pd.read_csv('baseline_history.csv')
for key,x in h.groupby(['function','algorithm']):
 y=x.iloc[:,4:].to_numpy()
 print(key,(np.diff(y)>0).any(axis=1).sum(),np.minimum.accumulate(y,axis=1).mean(0)[[0,100,250,500]])
