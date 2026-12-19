from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parents[1] / '_static' / 'figures'
OUT.mkdir(parents=True, exist_ok=True)
x = np.linspace(-1.5, 1.5, 400)
fig, ax = plt.subplots(figsize=(6.4, 3.4), layout='constrained')
for n, style in [(1, '-'), (2, '--'), (3, ':')]:
    ax.plot(x, x**n, style, linewidth=2, label=fr'$x^{n}$ (multiplicity {n})')
ax.axhline(0, color='0.45', lw=.8)
ax.axvline(0, color='0.45', lw=.8)
ax.set(xlabel='$x$', ylabel='$P(x)$', ylim=(-2, 2))
ax.legend(loc='upper left', fontsize=9)
fig.savefig(OUT / 'polynomial-root-multiplicity.png', dpi=180, facecolor='white')
plt.close(fig)
fig, ax = plt.subplots(figsize=(6.4, 3.4), layout='constrained')
for i, xx in enumerate([np.linspace(-6,.94,500), np.linspace(1.06,7,500)]):
    ax.plot(xx, xx+1+2/(xx-1), color='#245ca6', lw=2, label='$R(x)$' if i==0 else None)
xx = np.linspace(-6,7,400)
ax.plot(xx, xx+1, '--', color='#9a6500', label='$y=x+1$')
ax.axvline(1, color='0.35', linestyle=':', label='$x=1$')
ax.set(xlabel='$x$', ylabel='$y$', xlim=(-6,7), ylim=(-9,11))
ax.legend(loc='upper left', fontsize=9)
fig.savefig(OUT / 'rational-oblique-asymptote.png', dpi=180, facecolor='white')
plt.close(fig)
