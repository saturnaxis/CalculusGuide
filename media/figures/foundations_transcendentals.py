"""Original precalculus figures for the Foundations reference."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

OUT = Path(__file__).resolve().parents[2] / "_static/figures"
OUT.mkdir(parents=True, exist_ok=True)
BLUE, GOLD, TEAL, GRAY = "#0033A0", "#a46500", "#006966", "#6c778c"
plt.rcParams.update({"font.size": 12, "axes.titlesize": 15, "axes.labelsize": 13,
                    "legend.fontsize": 11, "xtick.labelsize": 11, "ytick.labelsize": 11})

def axes_style(ax, equal=False):
    ax.axhline(0, color=GRAY, lw=.85, zorder=0)
    ax.axvline(0, color=GRAY, lw=.85, zorder=0)
    ax.grid(alpha=.16)
    if equal:
        ax.set_aspect("equal", adjustable="box")
        ax.set_xlabel("$x$")
        ax.set_ylabel("$y$")

def save(fig, filename):
    fig.savefig(OUT / filename, dpi=180, facecolor="white")
    plt.close(fig)

# Exponential and logarithmic graphs. The inverse panel uses equal scales.
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.8, 4.8), layout="constrained")
for item in (ax, bx):
    axes_style(item)
    item.set_xlabel("$x$")
    item.set_ylabel("$y$")
x = np.linspace(-3, 3, 501)
ax.plot(x, np.exp(x), c=BLUE, lw=2.4, label=r"$e^x$")
ax.plot(x, np.exp(-x), c=GOLD, ls="--", lw=2.4, label=r"$e^{-x}$")
ax.scatter([0], [1], c=TEAL, zorder=5)
ax.annotate("(0, 1)", (0,1), (.25,1.7), fontsize=11)
ax.set(xlim=(-3,3), ylim=(-.5,5), title="Growth and decay")
ax.legend(loc="upper center")
x = np.linspace(-3, np.log(5), 501)
u = np.geomspace(np.exp(-3), 5, 501)
bx.plot(x, np.exp(x), c=BLUE, lw=2.4, label=r"$e^x$")
bx.plot(u, np.log(u), c=GOLD, ls="--", lw=2.4, label=r"$\ln x$")
bx.plot([-3,5], [-3,5], c=GRAY, ls=":", lw=1.5, label="$y=x$")
bx.scatter([0,1], [1,0], c=TEAL, zorder=5)
bx.set(xlim=(-3,5), ylim=(-3,5), title="Inverse functions")
bx.set_aspect("equal", adjustable="box")
bx.legend(loc="upper left", framealpha=.93)
save(fig, "exp-log.png")

# Six trigonometric functions. Plot branches separately at poles.
fig, panels = plt.subplots(3, 2, figsize=(10.5, 10.4), layout="constrained")
P = np.pi
ticks = [-2*P,-P,0,P,2*P]
ticklabels = [r"$-2\pi$", r"$-\pi$", "$0$", r"$\pi$", r"$2\pi$"]
spec = [
    (np.sin, "sin", []), (np.cos, "cos", []),
    (np.tan, "tan", [-1.5*P,-.5*P,.5*P,1.5*P]),
    (lambda t: np.cos(t)/np.sin(t), "cot", ticks),
    (lambda t: 1/np.cos(t), "sec", [-1.5*P,-.5*P,.5*P,1.5*P]),
    (lambda t: 1/np.sin(t), "csc", ticks),
]
for ax,(f,name,poles) in zip(panels.flat,spec):
    axes_style(ax)
    ax.set_xticks(ticks, ticklabels)
    ax.set_xlim(-2*P,2*P)
    ax.set_xlabel(r"$\theta$")
    ax.set_title("$" + chr(92) + name + r"\theta$")
    ax.set_ylim((-1.25,1.25) if not poles else (-4,4))
    if poles:
        cuts = sorted(set([-2*P, *poles, 2*P]))
        for cut in poles:
            ax.axvline(cut, c=GRAY, ls="--", lw=1)
        for lo,hi in zip(cuts[:-1],cuts[1:]):
            t=np.linspace(lo+(0.002 if lo in poles else 0),hi-(0.002 if hi in poles else 0),600)
            ax.plot(t,f(t),color=BLUE,lw=2.1)
        if name in ("sec","csc"):
            ax.axhline(1, c=GRAY, ls=":", lw=1)
            ax.axhline(-1, c=GRAY, ls=":", lw=1)
    else:
        t=np.linspace(-2*P,2*P,900)
        ax.plot(t,f(t),c=BLUE,lw=2.2)
save(fig, "trig-six-functions.png")

# Distinguish rotation of a vector from rotation of axes.
fig, (ax,bx) = plt.subplots(1,2,figsize=(10.8,4.6),layout="constrained")
alpha=np.deg2rad(40)
L=2
v=np.array([L,0])
rot=L*np.array([np.cos(alpha),np.sin(alpha)])
for p in (ax,bx):
    p.set_aspect("equal")
    p.set_xlim(-1,2.75); p.set_ylim(-.8,2.4)
    p.set_xticks([]); p.set_yticks([])
    for s in p.spines.values(): s.set_visible(False)
    p.axhline(0,c=GRAY,lw=1); p.axvline(0,c=GRAY,lw=1)
    p.text(2.61,-.16,"$x$",color=GRAY)
    p.text(.1,2.21,"$y$",color=GRAY)
    p.scatter([0],[0],s=17,c=GRAY)
def arrow(ax,xy,c,ls="-"):
    ax.annotate("",xy=xy,xytext=(0,0),arrowprops={"arrowstyle":"-|>","lw":2.4,"color":c,"linestyle":ls,"shrinkA":0,"shrinkB":0})
arc=np.linspace(0,alpha,81)
ax.plot(.77*np.cos(arc),.77*np.sin(arc),c=GOLD,lw=1.8)
ax.text(.87*np.cos(alpha/2),.87*np.sin(alpha/2)+.03,r"$\alpha$",color=GOLD)
arrow(ax,v,TEAL,"--"); arrow(ax,rot,BLUE)
ax.text(1.4,-.31,"original",color=TEAL)
ax.text(rot[0]+.08,rot[1]+.10,"rotated",color=BLUE)
ax.set_title("Active: vector rotates")
# Passive: same physical vector; rotated axes depicted dashed.
xp=np.array([np.cos(alpha),np.sin(alpha)])
yp=np.array([-np.sin(alpha),np.cos(alpha)])
for direction,label in [(xp,r"$x'$"),(yp,r"$y'$")]:
    t=2.25*direction
    bx.plot([-direction[0],t[0]],[-direction[1],t[1]],color=BLUE,ls="--",lw=1.5)
    offset=(.08,.08) if label==r"$x'$" else (.08,-.1)
    bx.text(t[0]+offset[0],t[1]+offset[1],label,color=BLUE)
# ensure negative rotated vertical axis endpoint and y' label remain in view
bx.set_xlim(-1.65,2.75)
arrow(bx,v,TEAL)
bx.text(1.5,-.3,"fixed",color=TEAL)
bx.plot(.70*np.cos(arc),.70*np.sin(arc),c=GOLD,lw=1.8)
bx.text(.8*np.cos(alpha/2),.8*np.sin(alpha/2)+.04,r"$\alpha$",color=GOLD)
bx.set_title("Passive: axes rotate")
save(fig,"trig-rotations.png")

# Examples in standard position to emphasize equal coordinate scales.
fig, axs = plt.subplots(2,2,figsize=(10.4,9.1),layout="constrained")
t=np.linspace(0,2*P,601)
ax=axs[0,0]; axes_style(ax,True)
ax.plot(2*np.cos(t),2*np.sin(t),c=BLUE,lw=2.4)
ax.scatter([0],[0],c=TEAL,zorder=5)
ax.plot([0,2],[0,0],c=GOLD,lw=2)
ax.text(.75,.15,"$r$",c=GOLD)
ax.annotate("center",(0,0),(-1.45,-.7),arrowprops={"arrowstyle":"->"},fontsize=11)
ax.set(xlim=(-2.6,2.6),ylim=(-2.6,2.6),title="Circle")
ax=axs[0,1]; axes_style(ax,True)
a,b=3,2;c=np.sqrt(a*a-b*b)
ax.plot(a*np.cos(t),b*np.sin(t),c=BLUE,lw=2.4)
ax.scatter([-c,c],[0,0],c=GOLD,zorder=5)
ax.scatter([0],[0],c=TEAL,zorder=5)
ax.plot([0,a],[0,0],color=GRAY,ls="--"); ax.plot([0,0],[0,b],color=GRAY,ls="--")
ax.text(1.05,.16,"$a$",c=GRAY); ax.text(.12,1.13,"$b$",c=GRAY)
for focus,label,xytext in [(-c,"$F_1$",(-3.15,-1.15)),(c,"$F_2$",(2.25,-1.15))]:
    ax.annotate(label,(focus,0),xytext,arrowprops={"arrowstyle":"->"},color=GOLD)
ax.set(xlim=(-3.65,3.65),ylim=(-2.8,2.8),title="Ellipse")
ax=axs[1,0]; axes_style(ax,True)
x=np.linspace(-2.7,2.7,501);p=.65
ax.plot(x,x*x/(4*p),c=BLUE,lw=2.4)
ax.scatter([0],[p],c=GOLD,zorder=5)
ax.axhline(-p,c=GRAY,ls="--",label="directrix")
ax.annotate("focus",(0,p),(.35,1.15),arrowprops={"arrowstyle":"->"},color=GOLD)
ax.scatter([0],[0],c=TEAL,zorder=5)
ax.annotate("vertex",(0,0),(-1.55,-.20),arrowprops={"arrowstyle":"->"},fontsize=10)
ax.set(xlim=(-2.8,2.8),ylim=(-1.05,3.1),title="Parabola")
ax.legend(loc="upper center",framealpha=.94)
ax=axs[1,1]; axes_style(ax,True)
a,b=1.25,.9;c=np.hypot(a,b)
y=np.linspace(-2.7,2.7,501)
for sign in (-1,1): ax.plot(sign*a*np.sqrt(1+y*y/b**2),y,c=BLUE,lw=2.4)
x=np.array([-4,4])
ax.plot(x,b/a*x,c=GRAY,ls="--",lw=1)
ax.plot(x,-b/a*x,c=GRAY,ls="--",lw=1,label="asymptotes")
ax.scatter([-c,c],[0,0],c=GOLD,zorder=6)
ax.scatter([-a,a],[0,0],c=TEAL,zorder=6)
ax.annotate("$F_1$",(-c,0),(-2.65,-.65),arrowprops={"arrowstyle":"->"},color=GOLD)
ax.annotate("$F_2$",(c,0),(2.0,-.8),arrowprops={"arrowstyle":"->"},color=GOLD)
ax.set(xlim=(-4,4),ylim=(-2.8,2.8),title="Hyperbola")
ax.legend(loc="upper center",framealpha=.93)
save(fig,"conic-sections.png")
