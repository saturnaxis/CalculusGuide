"""Independent arithmetic and limiting-model checks for Section 1.7."""
import unittest
from fractions import Fraction as F
from math import sqrt

class ApplicationsMath(unittest.TestCase):
    def test_embedded(self):
        self.assertEqual(2*F(3,10)*2,F(6,5))
        u=F(6,10000); exact=(1+u)**2-1
        self.assertEqual(exact,F('0.00120036'))
        self.assertAlmostEqual(float(100*(exact-2*u)/exact),.029991,places=6)
        self.assertAlmostEqual(1/sqrt(.99),1.005037815,places=8)
        self.assertAlmostEqual(100*(1/sqrt(.99)-1),.5037815,places=6)
        self.assertAlmostEqual(100*(1-sqrt(.99)),.5012563,places=6)
        self.assertEqual(self.bounds(2,1,3,6),(F(39,4),F(45,4)))
        self.assertEqual(F(100*900,100+900),90)
        self.assertEqual(F(100-90,100),F(1,10))
    @staticmethod
    def bounds(a,k,L,n):
        dx=F(L,n)
        return tuple(dx*sum(a+k*j*dx for j in range(offset,n+offset)) for offset in (0,1))
    def test_worked(self):
        self.assertEqual(3*2*2**2,24)
        u=F(1,1000); exact=(1+u)**3-1
        self.assertEqual(exact,F('0.003003001'))
        self.assertAlmostEqual(float(100*(exact-3*u)/exact),.0999334,places=6)
        b=sqrt(1-.99**2)
        self.assertAlmostEqual(1-sqrt(1-b*b),.01)
        self.assertEqual(self.bounds(1,2,2,8),(F(11,2),F(13,2)))
        self.assertEqual(self.bounds(1,2,2,40)[1]-6,F(1,10))
        self.assertGreater(self.bounds(1,2,2,39)[1]-6,F(1,10))
    def test_independent(self):
        self.assertEqual(1+2*F(1,2)*3,4)
        self.assertEqual(2*3*2,12)
        alpha=F(2,100000); h=F(1,100); self.assertEqual(((1+alpha*h)-1)/h,alpha)
        u=alpha*100; exact=(1+u)**2-1
        self.assertEqual(exact,F('0.004004'))
        self.assertAlmostEqual(float(100*(exact-2*u)/exact),.0999001,places=6)
        self.assertAlmostEqual(1/sqrt(1-.6**2),1.25)
        self.assertAlmostEqual(1-sqrt(1-.6**2),.2)
        self.assertGreater(.999999/sqrt(1-.999999**2),700)
        for n in range(1,101): self.assertEqual(self.bounds(3,0,2,n),(6,6))
        self.assertEqual(self.bounds(2,1,4,4),(14,18))
        self.assertEqual(F(60,1),60)
        self.assertEqual(F(60,2),30)
    def test_endpoint_convergence(self):
        for a,k,L in [(2,1,3),(1,2,2),(2,1,4)]:
            mass=a*L+F(k*L**2,2)
            for n in range(1,101):
                lo,hi=self.bounds(a,k,L,n)
                self.assertEqual((lo+hi)/2,mass)
                self.assertEqual(hi-lo,F(k*L**2,n))
