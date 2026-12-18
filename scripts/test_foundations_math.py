"""Independent stdlib numerical checks of representative 0.0.04 formulas and examples."""
import math as m
import unittest
from itertools import product

class FoundationsMathTests(unittest.TestCase):
    def near(self,a,b):
        self.assertTrue(m.isclose(a,b,rel_tol=1e-10,abs_tol=1e-10),f"{a} != {b}")

    def test_identities(self):
        s,c,t=m.sin,m.cos,m.tan
        for a,b in product([-2.37,-1.18,-.62,.31,.81,1.48,2.61],repeat=2):
            self.near(s(a+b),s(a)*c(b)+c(a)*s(b))
            self.near(s(a-b),s(a)*c(b)-c(a)*s(b))
            self.near(c(a+b),c(a)*c(b)-s(a)*s(b))
            self.near(c(a-b),c(a)*c(b)+s(a)*s(b))
            if abs(c(a+b))>1e-9:
                self.near(t(a+b),(t(a)+t(b))/(1-t(a)*t(b)))
            if abs(c(a-b))>1e-9:
                self.near(t(a-b),(t(a)-t(b))/(1+t(a)*t(b)))
            if abs(s(a+b))>1e-9:
                self.near(1/t(a+b),(1/(t(a)*t(b))-1)/(1/t(a)+1/t(b)))
            if abs(s(a-b))>1e-9:
                self.near(1/t(a-b),(1/(t(a)*t(b))+1)/(1/t(b)-1/t(a)))
            self.near(2*s(a)*s(b),c(a-b)-c(a+b))
            self.near(2*c(a)*c(b),c(a-b)+c(a+b))
            self.near(2*s(a)*c(b),s(a+b)+s(a-b))
            self.near(2*c(a)*s(b),s(a+b)-s(a-b))
            self.near(s(a)+s(b),2*s((a+b)/2)*c((a-b)/2))
            self.near(s(a)-s(b),2*c((a+b)/2)*s((a-b)/2))
            self.near(c(a)+c(b),2*c((a+b)/2)*c((a-b)/2))
            self.near(c(a)-c(b),-2*s((a+b)/2)*s((a-b)/2))
            self.near(s(a)**4,(3-4*c(2*a)+c(4*a))/8)
            self.near(c(a)**4,(3+4*c(2*a)+c(4*a))/8)
            self.near(s(a)**3,(3*s(a)-s(3*a))/4)
            self.near(c(a)**3,(3*c(a)+c(3*a))/4)
            self.near(c(a/2)**2,(1+c(a))/2)
            self.near(s(a/2)**2,(1-c(a))/2)
            u=t(a/2)
            self.near(s(a),2*u/(1+u*u))
            self.near(c(a),(1-u*u)/(1+u*u))

    def test_exponential_and_trig_values(self):
        self.near(3**(2*((1+m.log(7)/m.log(3))/2)-1),7)
        self.near(m.log(3-1)+m.log(3+2),m.log(10))
        self.near(12*m.exp(-(.8*m.log(4))/.8),3)
        self.near(2**(-15/6),2**(-5/2))
        self.near(m.exp(-8/(8/m.log(5))),1/5)
        self.near(10*m.log10(.01),-20)
        self.near(m.sin(5*m.pi/8),m.sqrt(2+m.sqrt(2))/2)
        self.near(m.tan(75*m.pi/180),2+m.sqrt(3))
        self.near(m.cos(15*m.pi/180),(m.sqrt(6)+m.sqrt(2))/4)
        for t in [0,.5,1,1.5]: self.near(m.cos(2*m.pi*t+m.pi/2),0)

    def test_physics_examples(self):
        for a in [m.pi/6,m.pi/3]:
            time=2*18*m.sin(a)/9.81
            self.near(18*m.cos(a)*time,18**2*m.sqrt(3)/(2*9.81))
        self.near(m.hypot(-3,4),5)
        self.near(m.sqrt(40**2+65**2-2*40*65*m.cos(m.pi/3)),m.sqrt(3225))
        d=m.atan2(4,3)
        for a in [-2,-.2,0,.2,2]:
            self.near(3*m.cos(a)+4*m.sin(a),5*m.cos(a-d))
        # Whole-period average sampled uniformly, excluding duplicated endpoint.
        vals=[3+4*m.cos(2*m.pi*i/720) for i in range(720)]
        self.near(sum(v*v for v in vals)/len(vals),17)
        self.near(10**2/(2*5),10)
        exact=2*m.tan(m.pi/36); approx=2*m.pi/36
        self.assertAlmostEqual(abs(exact-approx),.00044,delta=.00001)
        self.near(m.atan2(-1,2)+m.pi/2,m.atan2(2,1))

    def test_geometry(self):
        self.near(m.hypot(6,-8),10)
        self.near(abs(3*2+4*3-10)/m.hypot(3,4),1.6)
        self.near(4*(1-0.6),1.6);self.near(4*(1+0.6),6.4)
        for theta in [.37,1.6,2.8]:
            a,b=3,2;c=m.sqrt(a*a-b*b); x,y=a*m.cos(theta),b*m.sin(theta)
            self.near(m.hypot(x-c,y)+m.hypot(x+c,y),2*a)
        for y in [-4,-2,.5,3]:
            a,b=3,4;c=m.hypot(a,b);x=a*m.sqrt(1+y*y/(b*b))
            self.near(abs(m.hypot(x-c,y)-m.hypot(x+c,y)),2*a)
        p=.25;x=.4;y=x*x/(4*p);self.near(m.hypot(x,y-p),abs(y+p))
        self.near(.6**2/(4*.15),.6)
        for theta in [.4,1.8,3]:
            x=-1+2*m.cos(theta);y=2+3*m.sin(theta)
            self.near(9*x*x+4*y*y+18*x-16*y-11,0)

if __name__=="__main__":unittest.main()
