"""Reproduce the applications-of-limits illustrations."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

out = Path(__file__).resolve().parents[1] / '_static/figures'
blue, gold = '#0033a0', '#9a5900'
fig, (ax, bx) = plt.subplots(1, 2, figsize=(8.4, 3.5), layout='constrained')
t = np.linspace(0.35, 1.65, 400)
ax.plot(t, t**3, color=blue, label='Energy')
for h, style, color in [(-0.5, '--', gold), (0.5, '-.', '#536878')]:
    slope = 3 + 3*h + h*h
    ax.plot(t, 1+slope*(t-1), ls=style, color=color, label=f'Secant: h={h:+.1f} s')
    ax.scatter([1+h], [(1+h)**3], color=color, zorder=4)
ax.plot(t, 1+3*(t-1), ':', color='black', label='Limiting tangent')
ax.scatter([1], [1], color=blue, zorder=5)
ax.set(xlabel='Time (s)', ylabel='Energy (J)', xlim=(.35,1.65), ylim=(-.5,4.6))
ax.legend(fontsize=8, loc='upper left')
for h in (np.linspace(-.65,-.001,300), np.linspace(.001,.65,300)):
    bx.plot(h, 3+3*h+h*h, color=blue)
bx.axhline(3, color='black', ls=':', label='Limiting power')
bx.scatter([0], [3], facecolor='white', edgecolor=blue, zorder=5)
bx.set(xlabel='Time increment h (s)', ylabel='Average power (W)', xlim=(-.65,.65))
bx.legend(fontsize=8, loc='upper left')
fig.savefig(out / 'limits-energy-rate.png', dpi=180)
plt.close(fig)

fig, (ax, bx) = plt.subplots(1, 2, figsize=(8.4, 3.5), layout='constrained')
beta = np.linspace(0, .95, 500)
s = np.sqrt(1-beta**2)
ax.plot(beta, beta/s, color=blue, label='Relativistic')
ax.plot(beta, beta, '--', color=gold, label='Classical')
ax.set(xlabel=r'$\beta=v/c$', ylabel=r'Normalized momentum $p/(mc)$', xlim=(0,.95))
ax.legend(fontsize=8)
bx.plot(beta, 100*(1/s-1), color=blue, label='Relative to classical')
bx.plot(beta, 100*(1-s), '--', color=gold, label='Relative to exact')
bx.set(xlabel=r'$\beta=v/c$', ylabel='Relative error (%)', xlim=(0,.95))
bx.legend(fontsize=8)
fig.savefig(out / 'limits-relativistic-regime.png', dpi=180)
plt.close(fig)

fig, axes = plt.subplots(1, 3, figsize=(10, 3.5), layout='constrained')
for ax, right in zip(axes[:2], (False, True)):
    x = np.arange(6)*.5
    ax.bar(x, 2+x+(.5 if right else 0), width=.5, align='edge', color=gold if right else blue, alpha=.25, edgecolor='black')
    ax.plot([0,3],[2,5],color='black',lw=1.8)
    ax.set(xlabel='Position (m)', ylabel='Density (kg/m)', xlim=(0,3), ylim=(0,5.5), title='Right: 11.25 kg' if right else 'Left: 9.75 kg')
n = np.arange(1,101)
ax = axes[2]
ax.plot(n,10.5-4.5/n,color=blue,label='Lower')
ax.plot(n,10.5+4.5/n,color=gold,ls='--',label='Upper')
ax.axhline(10.5,color='black',ls=':',label='Limit')
ax.set(xlabel='Subdivisions n',ylabel='Mass (kg)',xlim=(1,100))
ax.legend(fontsize=8)
fig.savefig(out / 'limits-mass-sums.png',dpi=180)
plt.close(fig)
