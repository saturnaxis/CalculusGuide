"""Generate original number-line diagrams for the Foundations chapter."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
out = Path(__file__).resolve().parents[1] / '_static/figures'
B, K = '#0033a0', '#20304b'
plt.rcParams.update({'font.size': 14, 'text.color': K})

def base():
    fig, ax = plt.subplots(figsize=(6.5, 2.0))
    ax.set(xlim=(-3, 3), ylim=(-.65, 1.35))
    ax.axis('off')
    return fig, ax

def axis(ax, y):
    ax.annotate('', (2.8,y), (-2.8,y), arrowprops=dict(arrowstyle='<->',color=K,lw=1.2))

def segment(ax,y,left_closed,right_closed):
    ax.plot([-1.5,1.5],[y,y],color=B,lw=3)
    for x,closed in [(-1.5,left_closed),(1.5,right_closed)]:
        ax.scatter(x,y,s=65,facecolor=B if closed else 'white',edgecolor=B,lw=2,zorder=3)

def save(fig,name):
    fig.savefig(out/name,dpi=200,bbox_inches='tight',pad_inches=.12,facecolor='white')
    plt.close(fig)

fig,ax=base()
for y,lc,rc,label in [(0.85,False,True,r'$(a,b]$'),(-.05,True,False,r'$[a,b)$')]:
    axis(ax,y); segment(ax,y,lc,rc)
    for x,t in [(-1.5,'$a$'),(1.5,'$b$')]: ax.text(x,y-.23,t,ha='center',va='top')
    ax.text(0,y+.13,label,ha='center',va='bottom',color=B)
save(fig,'number-line-intervals.png')
fig,ax=base(); axis(ax,0); segment(ax,0,True,True)
for x,t in [(-1.5,'$a-r$'),(0,'$a$'),(1.5,'$a+r$')]:
    ax.plot([x,x],[-.07,.07],color=K,lw=1); ax.text(x,-.2,t,ha='center',va='top')
for l,h in [(-1.5,0),(0,1.5)]:
    ax.annotate('',(h,.48),(l,.48),arrowprops=dict(arrowstyle='<->',color=K,lw=1.4))
    ax.text((l+h)/2,.56,'$r$',ha='center')
ax.text(0,1.02,r'$|x-a|\leq r$',ha='center',color=B)
save(fig,'absolute-value-distance.png')
