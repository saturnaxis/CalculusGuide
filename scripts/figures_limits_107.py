"""Reproduce the formal-limit illustrations."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
out=Path(__file__).resolve().parents[1]/'_static/figures'
blue='#0033a0'; gold='#9a5900'
fig,ax=plt.subplots(figsize=(5.6,3.5),layout='constrained')
x=np.linspace(1,3,301); ax.plot(x,3*x+1,color=blue,label='$f(x)=3x+1$')
ax.axhspan(5.5,8.5,color=blue,alpha=.12,label='Output band')
ax.axvspan(1.5,2.5,color=gold,alpha=.15,label='Input neighborhood')
for y in (5.5,8.5): ax.axhline(y,color=blue,ls='--',lw=1)
for x in (1.5,2.5): ax.axvline(x,color=gold,ls='--',lw=1)
ax.scatter([2],[7],facecolor='white',edgecolor=blue,zorder=5)
ax.set(xlabel='$x$',ylabel='$f(x)$',title=r'$\epsilon=1.5,\quad\delta=0.5$',xlim=(1,3),ylim=(3.7,10.3)); ax.legend(loc='upper left',fontsize=8)
fig.savefig(out/'limits-epsilon-delta.png',dpi=180); plt.close(fig)
fig,ax=plt.subplots(figsize=(5.6,3.2),layout='constrained')
for s in (-1,1):
    x=s*np.linspace(.02,2,500); ax.plot(x,1/x**2,color=blue)
ax.axhline(4,color=blue,ls='--',label='$M=4$'); ax.axvspan(-.5,.5,color=gold,alpha=.15,label=r'$\delta=0.5$')
ax.axvline(0,color='gray',ls=':'); ax.set(xlabel='$x-a$',ylabel='$f(x)$',ylim=(0,12),xlim=(-2,2)); ax.legend()
fig.savefig(out/'limits-divergence-threshold.png',dpi=180); plt.close(fig)
