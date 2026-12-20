"""Reproduce Section 1.5 illustrations."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
out=Path(__file__).resolve().parents[1]/'_static/figures'
blue='#0033a0'; gold='#9a5900'
def save(fig,name):
    fig.savefig(out/f'limits-{name}.png',dpi=180,facecolor='white'); plt.close(fig)
def dot(ax,x,y,closed=True):
    ax.plot(x,y,'o',mec=blue,mfc=blue if closed else 'white',ms=6,zorder=5)
fig,axs=plt.subplots(2,2,figsize=(6,4.8),layout='constrained')
for ax,title in zip(axs.flat,['Removable','Jump','Infinite','Oscillatory']):
    for s in [-1,1]:
        x=s*np.geomspace(.003,2,2000)
        y={'Removable':x+1,'Jump':x/2+(s+1)/2,'Infinite':1/x**2,'Oscillatory':np.sin(1/x)}[title]
        ax.plot(x,y,color=blue,lw=1.3)
    ax.set(title=title,xlim=(-2,2),xlabel='x',ylabel='f(x)'); ax.axvline(0,color=gold,ls='--',lw=.8)
    if title=='Removable': dot(ax,0,1,False); dot(ax,0,2)
    if title=='Jump': dot(ax,0,0,False); dot(ax,0,1)
    if title=='Infinite': ax.set_ylim(0,8)
    if title=='Oscillatory': ax.set_ylim(-1.2,1.2)
save(fig,'discontinuities')
fig,axs=plt.subplots(1,2,figsize=(6,3),layout='constrained')
for ax,c in zip(axs,[0,1]):
    ax.plot([-2,0],[0,2],color=blue); ax.plot([0,2],[2+c,4+c],color=blue); dot(ax,0,2,False); dot(ax,0,2+c); ax.set(title=f'Offset c = {c}',xlabel='x',ylabel='f(x)',ylim=(-.3,5.5)); ax.axvline(0,color=gold,ls='--',lw=.8)
save(fig,'piecewise-continuity')
fig,ax=plt.subplots(figsize=(5.6,3.3),layout='constrained'); x=np.linspace(1,2,300); ax.plot(x,x**3-2,color=blue); ax.axhline(0,color='gray',lw=.8); ax.axvspan(1.25,1.5,color=gold,alpha=.15,label='Bracket after two halvings'); ax.scatter([1.25,1.5],[1.25**3-2,1.5**3-2],color=gold); ax.set(xlabel='x',ylabel='f(x)',title='Bisection of $x^3-2$'); ax.legend(); save(fig,'bisection')
