"""Generate original analytical geometry diagrams for Foundations."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
out=Path(__file__).resolve().parents[1]/'_static/figures'
B,T,G,K='#0033a0','#006966','#aa5200','#20304b'
plt.rcParams.update({'font.size':12,'text.color':K})
def plane(a,x='x',y='y'):
    a.set(xlim=(-.7,4.8),ylim=(-.65,4.4),aspect='equal'); a.axis('off')
    arrow(a,(0,0),(4.5,0),K); arrow(a,(0,0),(0,4.1),K)
    a.text(4.55,0,x); a.text(0,4.15,y)
def arrow(a,p,q,c=B):
    a.annotate('',q,p,arrowprops=dict(arrowstyle='-|>',color=c,lw=2))
def line(a,p,q,c=T,ls='--'):
    a.plot(*zip(p,q),color=c,ls=ls,lw=1.6)
def arc(a,r,lo,hi):
    a.add_patch(Arc((0,0),2*r,2*r,theta1=lo,theta2=hi,color=G,lw=2))
def save(f,n):
    f.savefig(out/(n+'.png'),dpi=200,bbox_inches='tight',pad_inches=.15,facecolor='white'); plt.close(f)
f,a=plt.subplots(figsize=(5,4)); plane(a); arrow(a,(0,0),(3,2)); line(a,(3,0),(3,2)); line(a,(0,2),(3,2)); arc(a,.8,0,33.69); a.text(1,.22,r'$\phi$',color=G); a.text(1.4,1.2,r'$\rho$',color=B); a.text(3.1,2.1,'$(x,y)$'); a.text(3,-.35,'$x$'); a.text(-.45,2,'$y$'); save(f,'polar-coordinates')
f=plt.figure(figsize=(10,4))
for j,title in enumerate(['Cartesian','Cylindrical','Spherical'],1):
    a=f.add_subplot(1,3,j,projection='3d'); a.set_title(title); a.set(xlim=(0,4),ylim=(0,4),zlim=(0,4)); a.set_box_aspect((1,1,1)); a.set_axis_off(); a.view_init(23,-60)
    for q,l in [((4,0,0),'x'),((0,4,0),'y'),((0,0,4),'z')]:
        a.quiver(0,0,0,*q,color=K,arrow_length_ratio=.08); a.text(*q,l)
    p=(2,2,3); a.scatter(*p,color=B); a.text(2,2,3.3,'P'); a.plot([2,2],[2,2],[0,3],color=T,ls='--'); a.plot([0,2],[0,2],[0,0],color=T)
    if j==1:
        a.plot([2,2,0],[0,2,2],[0,0,0],color=T,ls='--'); a.text(1,0,0,'x'); a.text(0,1,0,'y'); a.text(2,2,1.5,'z')
    else:
        t=np.linspace(0,np.pi/4,50); a.plot(.9*np.cos(t),.9*np.sin(t),0*t,color=G); a.text(1,.55,0,r'$\phi$'); a.text(.9,1,0,r'$\rho$')
        if j==2: a.text(2,2,1.5,'z')
        else:
            a.plot([0,2],[0,2],[0,3],color=B,lw=2); a.text(.8,.8,1.6,'r'); t=np.linspace(0,np.arccos(3/np.sqrt(17)),50); a.plot(1.2*np.sin(t)/np.sqrt(2),1.2*np.sin(t)/np.sqrt(2),1.2*np.cos(t),color=G); a.text(.25,.25,1.45,r'$\theta$')
save(f,'spatial-coordinates')
f,a=plt.subplots(figsize=(5,4)); plane(a); arrow(a,(0,0),(3,2)); arrow(a,(0,0),(3,0),T); arrow(a,(0,0),(0,2),T); line(a,(3,0),(3,2)); line(a,(0,2),(3,2)); arc(a,.8,0,33.69); a.text(1,.2,r'$\alpha$',color=G); a.text(1.5,-.35,r'$A_x$',color=T); a.text(-.55,1,r'$A_y$',color=T); a.text(2,1.65,r'$\mathbf{A}$',color=B); save(f,'vector-components')
f,a=plt.subplots(figsize=(5,4)); plane(a); arrow(a,(0,0),(4,0),K); arrow(a,(0,0),(2.5,3)); arrow(a,(0,0),(2.5,0),T); line(a,(2.5,0),(2.5,3)); arc(a,.8,0,np.degrees(np.arctan(3/2.5))); a.text(.9,.4,r'$\gamma$',color=G); a.text(3.9,.3,r'$\mathbf{B}$'); a.text(2.5,3.2,r'$\mathbf{A}$',color=B); a.text(1.3,-.4,r'$\mathrm{proj}_{\mathbf{B}}\mathbf{A}$',color=T); save(f,'vector-projection')
f=plt.figure(figsize=(5,4)); a=f.add_subplot(projection='3d'); a.set(xlim=(0,3),ylim=(0,3),zlim=(0,3)); a.set_axis_off(); a.set_box_aspect((1,1,1)); a.view_init(25,-60)
for q,l,c in [((2,0,0),r'$\mathbf{A}$',B),((0,2,0),r'$\mathbf{B}$',T),((0,0,2.5),r'$\mathbf{A}\times\mathbf{B}$',G)]:
    a.quiver(0,0,0,*q,color=c,arrow_length_ratio=.12,lw=2); a.text(*q,l,color=c)
a.plot([2,2,0],[0,2,2],[0,0,0],color=K,ls='--'); save(f,'vector-cross-product')
f,a=plt.subplots(figsize=(5,4)); plane(a,'Re','Im'); arrow(a,(0,0),(3,2)); line(a,(3,0),(3,2)); arc(a,.8,0,33.69); a.text(1,.22,r'$\phi$',color=G); a.text(1.5,1.25,'r',color=B); a.text(3.1,2.1,'$z=a+ib$'); a.text(3,-.35,'a'); a.text(-.4,2,'b'); save(f,'complex-polar')
f,a=plt.subplots(figsize=(5,4)); plane(a,'Re','Im'); arrow(a,(0,0),(3,1)); arrow(a,(0,0),(-1,3),T); a.set_xlim(-2,4.8); arc(a,1.3,18.435,108.435); a.text(.6,1.5,r'$\pi/2$',color=G); a.text(3,1.2,'$z$'); a.text(-1,3.25,'$iz$',color=T); save(f,'complex-rotation')
