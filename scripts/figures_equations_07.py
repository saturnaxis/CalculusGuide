"""Generate original sign-chart and simultaneous-equation illustrations."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
out = Path(__file__).resolve().parents[1] / '_static/figures'
B, K = '#0033a0', '#20304b'
def save(fig, name):
    fig.savefig(out/name, dpi=200, bbox_inches='tight', facecolor='white')
    plt.close(fig)
fig, ax = plt.subplots(figsize=(6.5,1.8))
ax.set(xlim=(-4,5), ylim=(-.7,1)); ax.axis('off')
ax.annotate('', (4.8,0), (-3.8,0), arrowprops=dict(arrowstyle='<->',color=K))
for lo,hi in [(-3.7,-1),(2,4.7)]:
    ax.plot([lo,hi],[0,0],color=B,lw=3)
for x,closed,label in [(-1,False,'undefined'),(2,True,'zero')]:
    ax.scatter(x,0,s=65,facecolor=B if closed else 'white',edgecolor=B,lw=2,zorder=3)
    ax.text(x,-.18,f'{x}\n{label}',ha='center',va='top',color=K)
for x,s in [(-2.4,'+'),(.5,'−'),(3.5,'+')]: ax.text(x,.25,s,ha='center',fontsize=17,color=K)
ax.text(.5,.75,r'$(x-2)/(x+1)\geq 0$',ha='center',fontsize=14,color=K)
save(fig,'equations-sign-chart.png')
fig,ax=plt.subplots(figsize=(5,3.5)); x=np.linspace(0,6,200)
ax.plot(x,(16-3*x)/2,color=B,label=r'$3x+2y=16$'); ax.plot(x,x-2,color='#a36500',ls='--',label=r'$x-y=2$')
ax.scatter(4,2,color=K,zorder=4); ax.annotate('$(4,2)$',(4,2),xytext=(4.35,3),arrowprops=dict(arrowstyle='->',color=K))
ax.set(xlim=(0,6),ylim=(-2,8),xlabel='$x$',ylabel='$y$'); ax.grid(alpha=.2); ax.legend(loc='upper right'); fig.tight_layout()
save(fig,'equations-line-intersection.png')
