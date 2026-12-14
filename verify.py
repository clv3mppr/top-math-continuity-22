from fractions import Fraction as Q
def f(x):return 2*x**3-x-4
assert f(1)==-3 and f(2)==10
assert f(Q(3,2))==Q(5,4) and f(Q(5,4))==Q(-43,32)
assert Q(3,2)-Q(5,4)==Q(1,4)
assert 3**2-2==2*3+1
print('PASS: bisection [1.25,1.5], length .25; continuity a=2')
