"""Reproduce the unit-circle area comparison for Section 1.3."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Wedge

OUT = Path(__file__).resolve().parents[1] / '_static/figures'
OUT.mkdir(parents=True, exist_ok=True)
theta = np.pi / 5
O, A = (0, 0), (1, 0)
B, C = (np.cos(theta), np.sin(theta)), (1, np.tan(theta))
fig, ax = plt.subplots(figsize=(5.6, 4.2), layout='constrained')
ax.add_patch(Polygon([O, A, C], facecolor='#f4dfbb', edgecolor='#aa5200', lw=1.6, label='Outer triangle'))
ax.add_patch(Wedge(O, 1, 0, np.degrees(theta), facecolor='#cbdcf5', edgecolor='#0033a0', lw=1.6, label='Circular sector'))
ax.add_patch(Polygon([O, A, B], facecolor='#a9d8d0', edgecolor='#006966', lw=1.6, label='Inner triangle'))
t = np.linspace(0, np.pi/2, 300)
ax.plot(np.cos(t), np.sin(t), color='#0033a0', lw=1.4)
ax.plot([0, C[0]], [0, C[1]], color='#333333', lw=1.3)
ax.plot([1, 1], [0, 0.92], color='#aa5200', lw=1.4)
ax.plot([0, 1.13], [0, 0], color='#333333', lw=1.2)
ax.plot([0, 0], [0, 1.05], color='#777777', lw=0.9)
ax.plot([.94,.94,1],[0,.06,.06], color='#333333', lw=1)
t = np.linspace(0, theta, 80)
ax.plot(.23*np.cos(t), .23*np.sin(t), color='#333333')
ax.text(.28,.085,r'$\theta$', fontsize=13)
for name, point, offset in [('O',O,(-13,-14)),('A',A,(4,-15)),('B',B,(-20,0)),('C',C,(7,4))]:
    ax.plot(*point,'o',color='#222222',ms=4)
    ax.annotate(name,point,xytext=offset,textcoords='offset points',fontsize=12)
ax.text(.5,-.08,'1',ha='center',fontsize=12)
ax.set(xlim=(-.12,1.28),ylim=(-.13,1.08),aspect='equal')
ax.axis('off')
ax.legend(loc='upper center', bbox_to_anchor=(.5, 1.13), ncol=3, fontsize=8, frameon=False)
fig.savefig(OUT/'limits-sine-geometry.png',dpi=180,facecolor='white')
plt.close(fig)

# Oscillations sampled separately on either side of the excluded origin.
fig, ax = plt.subplots(figsize=(6, 3.5), layout='constrained')
x = np.linspace(-1, 1, 1001)
ax.plot(x, abs(x), '--', color='#9a5900', label=r'$|x|$')
ax.plot(x, -abs(x), ':', color='#9a5900', label=r'$-|x|$')
for side in (-1, 1):
    u = side * np.geomspace(.002, 1, 12000)
    ax.plot(u, u*np.sin(1/u), color='#0033a0', lw=1, label=r'$x\sin(1/x)$' if side == 1 else None)
ax.set(xlabel='$x$', ylabel='Function value', xlim=(-1,1), ylim=(-1.05,1.05))
ax.grid(alpha=.2); ax.legend(loc='upper center', fontsize=9)
fig.savefig(OUT/'limits-squeeze.png', dpi=180, facecolor='white'); plt.close(fig)

fig, ax = plt.subplots(figsize=(6, 3.5), layout='constrained')
t = np.linspace(.01,.8,400)
for exact, approx, label, style in [(np.sin(t),t,'Sine','-'),(np.tan(t),t,'Tangent','--'),(np.cos(t),np.ones_like(t),'Constant cosine','-.'),(np.cos(t),1-t*t/2,'Quadratic cosine',':')]:
    ax.semilogy(t,100*abs(exact-approx)/abs(exact),style,label=label,lw=2)
ax.axhline(1,color='#555555',lw=1,label='1% tolerance')
ax.set(xlabel='Angle (rad)',ylabel='Relative error (%)'); ax.grid(alpha=.2); ax.legend(fontsize=8)
fig.savefig(OUT/'limits-small-angle-error.png',dpi=180,facecolor='white'); plt.close(fig)
