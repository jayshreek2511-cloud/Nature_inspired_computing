import matplotlib.pyplot as plt
from matplotlib.patches import Polygon,FancyBboxPatch
import os
from pathlib import Path
os.chdir(Path(__file__).parent)
for w in [True,False]:
 fig,ax=plt.subplots(figsize=(8,7))
 ax.axis('off');ax.set(xlim=(0,100),ylim=(101,0))
 def box(x,y,t,width=46,d=False,end=False):
  h=6 if d else 3
  ax.add_patch(Polygon([(x-width/2,y),(x,y-h),(x+width/2,y),(x,y+h)],fill=False) if d else FancyBboxPatch((x-width/2,y-h),width,2*h,boxstyle='round,pad=0,rounding_size='+str(3 if end else 0),fill=False))
  ax.text(x,y,t,ha='center',va='center',fontsize=11)
 def arrow(*p):
  ax.plot(*zip(*p[:-1]),color='black',lw=1)
  ax.annotate('',xy=p[-1],xytext=p[-2],arrowprops=dict(arrowstyle='-|>',color='black',shrinkA=0,shrinkB=0))
 def down(y,z,x=45):arrow((x,y),(x,z))
 def label(x,y,t):ax.text(x,y,t,fontsize=10,ha='center',va='center')
 box(45,4,'Start',18,end=True);down(7,10)
 box(45,13,'Sample population and evaluate all agents',64);down(16,19)
 box(45,22,'Save best and set t = 0' if w else 'Rank three leaders and set t = 0',55)
 down(25,29);box(45,35,'t < T ?',28,True)
 arrow((59,35),(70,35));label(64,33,'No')
 box(84,35,'Return best' if w else 'Return alpha',28,end=True)
 down(41,45);label(51,43,'Yes')
 if w:
  box(45,48,'Advance t and set a. For each whale draw A, C, p',72)
  down(51,54);box(45,60,'p < 0.5 ?',28,True)
  arrow((59,60),(80,60),(80,75));label(68,58,'No')
  arrow((31,60),(24,60),(24,63));label(26,58,'Yes')
  box(24,69,'‖A‖ < 1 ?',32,True)
  arrow((8,69),(8,79),(10,79));label(4.5,74,'Yes')
  arrow((40,69),(49,69),(49,76));label(46,67,'No')
  box(21,79,'Encircle best',22);box(49,79,'Follow peer',22);box(80,78,'Spiral',22)
  for x,y in [(21,82),(49,82),(80,81)]:down(y,86,x)
  box(45,89,'Collect all proposals, clip and evaluate population',79)
  down(92,95);box(45,98,'Retain best and record history',54)
 else:
  for y,t in [(48,'Set a from t and hold the leader positions fixed'),(58,'For each wolf draw three independent A, C pairs'),(68,'Compute alpha, beta and delta proposals'),(78,'Average proposals for each wolf and clip the pack'),(88,'Advance t, evaluate all wolves and rank anew'),(98,'Record current alpha and population')]:
   box(45,y,t,74)
   if y<98:down(y+3,y+7)
 arrow((18 if w else 8,98),(1,98),(1,35),(31,35))
 plt.savefig(('whale' if w else 'wolf')+'.png',bbox_inches='tight',dpi=350)
