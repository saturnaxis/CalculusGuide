"""Reproduce Section 1.4 figures."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
out=Path(__file__).resolve().parents[1]/'_static/figures'
def save(fig,name):
    fig.savefig(out/f'{name}.png',dpi=180,facecolor='white'); plt.close(fig)
fig,ax=plt.subplots(figsize=(5.6,3.5),layout='constrained')
for n,c in [(1,'#0033a0'),(2,'#006966')]:
    for side in [-1,1]:
        x=side*np.geomspace(.02,3,400); ax.plot(x,1/x**n,color=c,label=f'$1/x^{n}$' if side==1 else None)
ax.axvline(0,color='#aa5200',ls='--'); ax.axhline(0,color='gray',lw=.7); ax.set(xlim=(-3,3),ylim=(-8,8),xlabel='x',ylabel='f(x)'); ax.legend(); save(fig,'limits-poles')
fig,axs=plt.subplots(2,2,figsize=(5.6,4.4),layout='constrained')
x=np.linspace(-6,6,500)
for ax,fn,title in zip(axs.flat,[lambda x:1/x,lambda x:x**3,lambda x:np.exp(-x),np.sin],['Reciprocal','Cubic','Exponential','Oscillation']):
    for xx in ([x[x<0],x[x>0]] if title=='Reciprocal' else [x]): ax.plot(xx,fn(xx),color='#0033a0')
    ax.axhline(0,color='gray',lw=.7); ax.set(title=title,xlabel='x',ylabel='f(x)')
    if title=='Reciprocal': ax.set_ylim(-3,3)
    if title=='Exponential': ax.set_ylim(0,8)
save(fig,'limits-end-behavior')
fig,ax=plt.subplots(figsize=(5.6,3.5),layout='constrained'); r=np.geomspace(1,100,500); e=100*np.expm1(1.5*np.log1p(1/r**2)); ax.loglog(r,e,color='#0033a0'); ax.axhline(1,color='#aa5200',ls='--',label='1% tolerance'); ax.set(xlabel='Normalized distance r/a',ylabel='Relative error (%)'); ax.grid(True,which='major',alpha=.25); ax.legend(); save(fig,'limits-far-field')
