"""Original graph for the Foundations polynomial/rational reference."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out=Path(__file__).resolve().parents[2]/"_static/figures/polynomial-rational.png"
blue="#0033A0"
gold="#a46500"
fig,axes=plt.subplots(1,2,figsize=(10.5,4.4),layout="constrained")
for ax in axes:
    ax.axhline(0,color="#46516b",lw=0.8)
    ax.axvline(0,color="#46516b",lw=0.8)
    ax.grid(alpha=0.18)
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$")
ax=axes[0]
x=np.linspace(-4,2.6,700)
ax.plot(x,(x-1)**2*(x+3),color=blue,lw=2.4)
ax.scatter([-3,1],[0,0],s=42,color=gold,zorder=5)
ax.set(xlim=(-4,2.6),ylim=(-12,13),title=r"$P(x)=(x-1)^2(x+3)$")
ax.annotate("crosses",(-3,0),(-3.65,6),arrowprops={"arrowstyle":"->"},fontsize=10)
ax.annotate("touches",(1,0),(0.1,-8),arrowprops={"arrowstyle":"->"},fontsize=10)
ax=axes[1]
for lo,hi in [(-5,0.995),(1.005,1.995),(2.005,5)]:
    x=np.linspace(lo,hi,650)
    ax.plot(x,1+3/(x-1),color=blue,lw=2.4)
ax.axvline(1,color="#69758c",ls="--",lw=1.3,label="asymptotes")
ax.axhline(1,color="#69758c",ls="--",lw=1.3)
ax.scatter([2],[4],s=80,facecolors="white",edgecolors=gold,lw=2,zorder=6)
ax.annotate("hole (2, 4)",(2,4),(2.6,6.5),arrowprops={"arrowstyle":"->"},fontsize=10)
ax.set(xlim=(-5,5),ylim=(-8,8),title=r"$R(x)=\dfrac{x^2-4}{(x-2)(x-1)}$")
ax.legend(loc="lower left",frameon=False)
fig.savefig(out,dpi=180,facecolor="white")
