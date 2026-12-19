"""Reproduce the final Foundations explanatory diagrams."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
out=Path(__file__).resolve().parents[1]/'_static/figures'
B,T,G,K='#0033a0','#006966','#aa5200','#20304b'
plt.rcParams.update({'font.size':12,'text.color':K})
def save(f,name):
    f.savefig(out/(name+'.png'),dpi=200,bbox_inches='tight',pad_inches=.15,facecolor='white'); plt.close(f)
f,a=plt.subplots(figsize=(5,5)); a.axhline(0,color=K); a.axvline(0,color=K); a.set(xlim=(-1.5,1.5),ylim=(-1.5,1.5),aspect='equal'); a.set_xticks([]); a.set_yticks([])
for x,y,label,angle in [(1,1,'I',r'$\pi/4$'),(-1,1,'II',r'$3\pi/4$'),(-1,-1,'III',r'$5\pi/4$'),(1,-1,'IV',r'$7\pi/4$')]:
    a.annotate('',(x,y),(0,0),arrowprops=dict(arrowstyle='->',color=B,lw=2)); a.text(x*1.12,y*1.12,label+'\n'+angle,ha='center',va='center',color=B)
a.text(1.4,.08,'x'); a.text(.08,1.4,'y'); save(f,'quadrant-directions')
f,a=plt.subplots(figsize=(6,2.4)); a.axis('off'); a.set(xlim=(-.5,6.5),ylim=(-.8,1.5))
for i,s in enumerate(['1',r'$-1/2$',r'$+1/2$',r'$-1/3$',r'$+1/3$',r'$-1/4$']): a.text(i,.55,s,ha='center',color=B if i in (0,5) else K)
for i in (1,3): a.annotate('',(i+1,.4),(i,.4),arrowprops=dict(arrowstyle='<->',connectionstyle='arc3,rad=.5',color=G,lw=2)); a.text(i+.5,-.15,'cancel',ha='center',color=G)
a.text(2.5,1.2,r'$\sum_{k=1}^{3}(1/k-1/(k+1))$',ha='center'); a.text(2.5,-.6,r'$1-1/4=3/4$',ha='center',color=B); save(f,'telescoping-cancellation')
f,a=plt.subplots(figsize=(5,3.5)); x=np.linspace(0,.06); a.plot(x,200*x,color=B,label='Model'); a.scatter([.02,.05,.03],[4,10,6.5],color=T,label='Illustrative measurements'); a.plot([.03,.03],[6,6.5],color=G,lw=3,label='Residual'); a.set(xlabel='Extension (m)',ylabel='Force (N)'); a.legend(fontsize=9); a.grid(alpha=.2); save(f,'model-residual')
f,a=plt.subplots(figsize=(5,3.5)); x=np.linspace(-1.2,1.2,300); a.plot(x,np.sin(x),color=B,label=r'$\sin\theta$'); a.plot(x,x,'--',color=T,label=r'$\theta$'); a.fill_between(x,np.sin(x),x,color=G,alpha=.2,label='Absolute difference'); a.set(xlabel=r'Angle $\theta$ (rad)',ylabel='Function value'); a.legend(fontsize=9); a.grid(alpha=.2); save(f,'small-angle-error')
