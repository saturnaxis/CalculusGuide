"""Regenerate eight original Foundations diagrams with Python, NumPy and Matplotlib."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Circle
out=Path(__file__).resolve().parents[1]/'_static/figures'
B,T,G,K='#0033a0','#006966','#aa5200','#20304b'
plt.rcParams.update({'font.size':14,'text.color':K,'axes.edgecolor':K,'mathtext.fontset':'dejavusans'})
def start(x,y,w=6,h=3.3):
 global fig,a
 fig,a=plt.subplots(figsize=(w,h))
 a.set(xlim=x,ylim=y,aspect='equal')
 a.axis('off')
def save(name):
 fig.savefig(out/(name+'.png'),dpi=200,bbox_inches='tight',pad_inches=.12,facecolor='white')
 plt.close(fig)
def line(x,y,c=B,ls='-',lw=2.3):
 a.plot(x,y,color=c,ls=ls,lw=lw)
def label(x,y,s,c=K,**kw):
 a.text(x,y,s,color=c,ha='center',va='center',**kw)
def arrow(x,y,u,v,c=B):
 a.annotate('',xy=(u,v),xytext=(x,y),arrowprops=dict(arrowstyle='-|>',color=c,lw=2.4,shrinkA=0,shrinkB=0))
def arc(r,lo,hi,c=G):
 a.add_patch(Arc((0,0),2*r,2*r,theta1=lo,theta2=hi,color=c,lw=2.4))
start((0,10),(0,3.7),7,2.65)
for y,ops,vals,c in [(2.65,['$g$','$f$'],['5','16','4'],B),(.8,['$f$','$g$'],['5',r'$\sqrt{5}$','−4'],T)]:
 for i,t in enumerate(vals):
  x=1+i*4
  label(x,y,t,c,bbox=dict(boxstyle='round,pad=0.35',fc='#f4f7fb',ec=c))
  if i<2:
   arrow(x+.7,y,x+3.3,y,c)
   label(x+2,y+.38,ops[i],c)
save('composition-paths')
start((-.3,4.8),(-.3,4.8),5,4)
arrow(0,0,4.5,0,K);arrow(0,0,0,4.5,K)
label(4.65,0,'$x$');label(0,4.7,'$y$')
line([0,4.2],[0,4.2],K,'--',1)
t=np.linspace(0,2.05,120)
line(t,t*t);line(t*t,t,T);line([2,4],[4,2],G,':')
a.scatter([2,4],[4,2],color=[B,T],zorder=5)
label(1,4.12,'$(2,4)$',B);label(4,1.45,'$(4,2)$',T)
label(.66,2.63,'$y=x^2$',B);label(2.68,.74,r'$y=\sqrt{x}$',T);label(3.94,3.38,'$y=x$',K,rotation=45)
save('inverse-reflection')
start((-.2,3.7),(-.42,2.96))
u,v=3*np.cos(1),3*np.sin(1)
line([0,3],[0,0]);line([0,u],[0,v]);line([u,3],[v,0],T,'--');arc(3,0,57.29578);arc(.64,0,57.29578,K)
label(1.21,.46,'1 rad');label(1.5,-.24,'$r$');label(.53,1.5,'$r$');label(2.99,1.83,'$s=r$',G);label(2.01,1.05,'chord',T,rotation=-61)
save('one-radian')
for reflected in [False,True]:
 start((-1.4,1.4),(-1.25,1.25),5,4.1)
 a.add_patch(Circle((0,0),1,fill=False,ec='#73849e',lw=1.2))
 arrow(-1.2,0,1.22,0,K);arrow(0,-1.12,0,1.16,K)
 label(1.32,0,'$x$');label(-.1,1.14,'$y$')
 line([0,.8],[0,.6]);arc(.32,0,36.87)
 label(.43,.14,r'$\theta$',G)
 if reflected:
  line([0,.8],[0,-.6],T);line([.8,.8],[-.6,.6],G,'--',1.5)
  label(.91,.97,'$(x,y)$',B);label(.92,-.97,'$(x,-y)$',T);label(.45,-.15,r'$-\theta$',T)
 else:
  line([0,.8,.8],[0,0,.6],T);line([.72,.72,.8],[0,.08,.08],T,'-',1)
  label(.4,-.16,r'$\cos\theta$',T);label(1.12,.33,r'$\sin\theta$',T)
  label(.76,1.08,r'$(\cos\theta,\sin\theta)$',B);label(.29,.43,'1',B)
 save('angle-reflection' if reflected else 'unit-projections')
start((-.3,4.7),(-.6,3.3))
line([0,4,4,0],[0,0,3,0]);line([3.7,3.7,4],[0,.3,.3],K,'-',1)
arc(1,0,36.87)
a.add_patch(Arc((4,3),1.55,1.55,theta1=216.87,theta2=270,color=T,lw=2))
label(1.26,.33,r'$\theta$',G);label(3.51,1.91,r'$\phi$',T)
label(2,-.3,'$a$');label(4.3,1.5,'$b$');label(1.74,1.71,'$c$')
save('complements')
start((-.4,5.4),(-.4,3.4))
line([0,4,5,0],[0,0,3,0]);line([4,5],[0,0],K,':',1);line([5,5],[0,3],T,'--')
label(2,-.24,'$c$');label(2.25,1.72,'$b$');label(4.2,1.48,'$a$');label(5.28,1.52,'$h$',T);arc(1.25,0,30.96);label(1.59,.39,'$A$',G)
save('outside-altitude')
start((-.4,3.4),(-2.13,2.13),5,4)
for sign in [-1,1]:
 arrow(0,0,1,sign*np.sqrt(3),B)
 arrow(1,sign*np.sqrt(3),2,0,T)
 label(.25,sign*1.23,'$A$',B)
line([1,1],[-1.73,1.73],K,':',1)
arrow(0,0,2,0,G);arc(.45,0,60);label(.67,.31,'60°',G)
label(2.56,0,'sum',G);label(2.04,1.21,'$A$',T);label(2.04,-1.21,'$A$',T)
save('phase-sum')
