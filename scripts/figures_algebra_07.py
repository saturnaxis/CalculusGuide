"""Generate area models for factoring and completing the square."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
out = Path(__file__).resolve().parents[1] / '_static/figures'

def model(a,b,c,d,name,title,missing=False):
    fig,ax=plt.subplots(figsize=(4.6,4.2))
    for x,y,w,h,label,color in [(0,0,a,c,'$x^2$','#dbe8ff'),(a,0,b,c,'$'+str(b)+'x$','#ffe6a0'),(0,c,a,d,'$'+str(d)+'x$','#ffe6a0'),(a,c,b,d,'$'+str(b*d)+'$','#ffffff' if missing else '#b8d4fa')]:
        ax.add_patch(Rectangle((x,y),w,h,facecolor=color,edgecolor='#20304b',linestyle='--' if missing and x==a and y==c else '-',linewidth=1.5))
        ax.text(x+w/2,y+h/2,label,ha='center',va='center',fontsize=15)
    for x,t in [(a/2,'$x$'),(a+b/2,f'${b}$')]: ax.text(x,-.3,t,ha='center',va='top',fontsize=13)
    for y,t in [(c/2,'$x$'),(c+d/2,f'${d}$')]: ax.text(-.3,y,t,ha='right',va='center',fontsize=13)
    ax.set(xlim=(-.8,a+b+.3),ylim=(-.8,c+d+.3),aspect='equal'); ax.axis('off'); ax.set_title(title,fontsize=14)
    fig.savefig(out/name,dpi=200,bbox_inches='tight',facecolor='white'); plt.close(fig)

model(4,2,4,3,'algebra-factoring-area.png',r'$(x+2)(x+3)=x^2+5x+6$')
model(4,2,4,2,'algebra-completing-square.png',r'$x^2+4x+4=(x+2)^2$',True)
