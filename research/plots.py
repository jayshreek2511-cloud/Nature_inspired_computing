import os,sys
from pathlib import Path
os.chdir(Path(__file__).parent);sys.path.insert(0,'project')
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt,numpy as np,pandas as pd
from benchmark_functions import BENCHMARKS as B
mpl.rcParams.update({'font.size':11,'axes.spines.right':False,'axes.spines.top':False})
a=pd.read_csv('summary.csv').set_index(['case','function','algorithm'])
h=pd.read_csv('baseline_history.csv')
b=pd.read_csv('baseline.csv')
colors=['#1169bc','#e66b09']; alg=['WOA','GWO']
def save(name):
 plt.tight_layout();plt.savefig(name+'.png',dpi=330,bbox_inches='tight');plt.close()
def scale(ax,y):
 ax.grid(axis='y',alpha=.25)
 if min(y)==0:ax.set_yscale('symlog',linthresh=1e-15);ax.set_yticks([0,1e-12,1e-8,1e-4,1,100]);ax.set_yticklabels(['0','1e−12','1e−8','1e−4','1','100'])
 elif max(y)>min(y)*30:ax.set_yscale('log')
for name in B:
 fig,(l,r)=plt.subplots(1,2,figsize=(8,3.6),gridspec_kw={'width_ratios':[1.75,1]})
 vals=[];allh=[]
 for i,k in enumerate(alg):
  x=h[(h.function==name)&(h.algorithm==k)].iloc[:,4:].values
  x=np.minimum.accumulate(x,axis=1)
  allh.extend(x.flatten())
  l.plot(x.mean(0),color=colors[i],label=k,lw=2)
  l.fill_between(range(501),*np.quantile(x,[.25,.75],axis=0),color=colors[i],alpha=.22)
  y=b[(b.function==name)&(b.algorithm==k)].final
  vals.extend(y)
  r.boxplot(y,positions=[i],patch_artist=True,widths=.48,boxprops=dict(facecolor=colors[i],alpha=.65),medianprops=dict(color='black'),showfliers=False)
  r.scatter(i+np.linspace(-.14,.14,30),y,s=12,c=colors[i],alpha=.8)
 scale(l,allh);scale(r,vals)
 l.set(xlabel='Iteration',ylabel='Best objective so far',title=name+' • mean and middle 50%');l.legend()
 r.set(xticks=[0,1],xticklabels=alg,title='Returned fitness',xlim=(-.5,1.5))
 save(name)
for label,cases,ticks in [('shift',['Base','Shift'],['Original','Shifted']),('dimension',['D10','Base','D50'],['10','30','50']),('population',['N20','Base','N50'],['20','30','50']),('quality',['avg','med'],['Mean','Median'])]:
 fig,axes=plt.subplots(2,2,figsize=(8,4.8))
 for ax,n in zip(axes.flat,B):
  vals=[]
  for i,k in enumerate(alg):
   y=[a.loc['Base',n,k][c] if label=='quality' else a.loc[c,n,k].med for c in cases]
   vals.extend(y)
   ax.plot(ticks,y,'o-' if not i else 's--',color=colors[i],label=k)
  ax.margins(x=.22);ax.set_title(n);scale(ax,vals)
 axes[0,0].legend(fontsize=9,loc='center')
 fig.supylabel('Final fitness' if label=='quality' else 'Median final fitness',fontsize=11)
 if label in ['dimension','population']:fig.supxlabel(label.capitalize(),fontsize=11)
 save(label)
fig,axes=plt.subplots(2,1,figsize=(8,5))
for ax,m,title in zip(axes,['time','rate'],['Mean runtime (seconds)','Success (%)']):
 for i,k in enumerate(alg):
  ax.bar(np.arange(4)+.36*(i-.5),[a.loc['Base',n,k][m]*(100 if m=='rate' else 1) for n in B],.36,color=colors[i],label=k)
 ax.set_xticks(range(4),B);ax.set_ylabel(title);ax.grid(axis='y',alpha=.2)
axes[0].legend(ncol=2,loc='upper center',bbox_to_anchor=(.5,1.3))
save('cost')
fig,axes=plt.subplots(2,2,figsize=(7.6,5.3))
for ax,n,(lo,hi) in zip(axes.flat,B,[(-5,5),(-3,3),(-2,2),(-5,5)]):
 u=np.linspace(lo,hi,126)
 z=np.array([[B[n]['function']([x,y]) for x in u] for y in u])
 c=ax.contourf(u,u,np.log10(1+z),18,cmap='viridis')
 fig.colorbar(c,ax=ax,format='%.1f').ax.tick_params(labelsize=8)
 ax.plot(*B[n]['optimal_position'](2),'r*',ms=10)
 ax.set(title=n,xlabel='x₁',ylabel='x₂')
save('land')
