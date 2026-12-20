"""Original Section 1.1 figures; run from any directory."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
OUT=Path(__file__).resolve().parents[1]/'_static/figures'
B,T,G='#0033a0','#006966','#aa5200'
plt.rcParams.update({'font.size':12,'axes.spines.top':False,'axes.spines.right':False})
def panel(xlabel,ylabel):
    f,a=plt.subplots(figsize=(5.6,3.8),layout='constrained'); a.set(xlabel=xlabel,ylabel=ylabel); a.grid(alpha=.22); return f,a
def save(f,name):
    f.savefig(OUT/f'limits-{name}.png',dpi=180,facecolor='white'); plt.close(f)
def hole(a,x,y):
    a.plot(x,y,'o',ms=8,mfc='white',mec=B,mew=2,zorder=5)
f,a=panel('Time (s)','Position (m)'); t=np.linspace(1.8,4.2,300); a.plot(t,2*t*t,color=B,label='Position'); a.plot(t,18+14*(t-3),color=G,label='Secant, h = 1 s'); a.plot(t,18+12*(t-3),color=T,ls='--',label='Limiting tangent'); a.scatter([3,4],[18,32],color=B,zorder=5); a.legend(fontsize=9); save(f,'secant')
f,a=panel('x','g(x)'); x=np.linspace(0,4,200); a.plot(x,x+2,color=B); hole(a,2,4); a.scatter([2],[1],color=G,zorder=5); a.annotate('Limit = 4',(2,4),(0.4,4.8),arrowprops={'arrowstyle':'->'}); a.annotate('g(2) = 1',(2,1),(2.4,1.5),arrowprops={'arrowstyle':'->'}); save(f,'hole')
f,a=panel('Time (s)','Force (N)'); a.plot([0,2],[3,3],color=B); a.plot([2,4],[-1,-1],color=T); hole(a,2,3); a.scatter([2],[-1],color=T,zorder=5); a.axvline(2,ls=':',color='gray'); a.set_ylim(-2,4); save(f,'jump')
f,a=panel('x','f(x)'); x=np.linspace(.025,1,1000); a.plot(x,1/x**2,color=B); a.plot(-x,1/x**2,color=B); a.axvline(0,ls='--',color=G,label='Excluded input'); a.set_ylim(0,50); a.legend(fontsize=9); save(f,'unbounded')
f,axes=plt.subplots(2,1,figsize=(5.6,5.8),layout='constrained',sharex=True); x=1/np.linspace(5,180,6000)
for a,damped in zip(axes,[False,True]):
    for z in [-x,x]: a.plot(z,(z if damped else 1)*np.sin(1/z),color=B,lw=1)
    a.set_ylabel(r'$x\sin(1/x)$' if damped else r'$\sin(1/x)$'); a.grid(alpha=.2); a.axvline(0,color='gray',ls=':')
    if damped:
        z=np.linspace(-.2,.2,200); a.plot(z,abs(z),color=G,ls='--'); a.plot(z,-abs(z),color=G,ls='--')
axes[-1].set_xlabel('x'); save(f,'oscillation')
