"""Independent checks for representative 0.0.05 formulas/examples."""
import cmath
import math
import unittest
from fractions import Fraction

class AdditionalFoundations(unittest.TestCase):
    def test_coordinate_round_trip(self):
        for x,y,z in [(1,1,2**.5),(-3,-4,12),(0,0,-7),(3,-4,0)]:
            r=math.sqrt(x*x+y*y+z*z)
            theta=math.acos(z/r)
            phi=math.atan2(y,x) if x or y else 0
            for actual,expected in zip((r*math.sin(theta)*math.cos(phi),r*math.sin(theta)*math.sin(phi),r*math.cos(theta)),(x,y,z)):
                self.assertAlmostEqual(actual,expected)
        self.assertEqual(math.dist((1,2,-1),(4,6,11)),13)
    def test_vector_examples(self):
        a,b=(1,2,3),(4,-1,2)
        cross=(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
        self.assertEqual(cross,(7,10,-9))
        self.assertEqual(sum(c*d for c,d in zip(a,cross)),0)
        self.assertEqual(sum(c*d for c,d in zip(b,cross)),0)
        self.assertEqual(sum(c*d for c,d in zip((5,-2,0),(2,3,0))),4)
        self.assertEqual(sum(c*d for c,d in zip((Fraction(4,5),Fraction(-2,5),0),(1,2,0))),0)
    def test_complex_examples(self):
        self.assertEqual((4+3j)/(2-1j),1+2j)
        self.assertEqual((2+3j)*(4-5j),23+2j)
        for k in range(3):
            z=2*cmath.exp(2j*math.pi*k/3)
            self.assertAlmostEqual(abs(z**3-8),0)
        for t in (0,.4,1,math.pi):
            self.assertAlmostEqual(((3-4j)*cmath.exp(1j*t)).real,3*math.cos(t)+4*math.sin(t))
    def test_finite_sums(self):
        for n in range(50):
            self.assertEqual(sum(k*k for k in range(1,n+1)),n*(n+1)*(2*n+1)//6)
            self.assertEqual(sum(k**3 for k in range(1,n+1)),(n*(n+1)//2)**2)
        self.assertEqual(sum(Fraction(1,3)**k for k in range(8)),Fraction(3280,2187))
        self.assertEqual(sum(Fraction(1,k*(k+1)) for k in range(1,11)),Fraction(10,11))
        self.assertEqual(math.comb(7,2),21)
