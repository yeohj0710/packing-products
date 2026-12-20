"""Recheck concrete improvements without the search programs. Python 3.10+.
Reads the two original data sets directly from the archived bundles.
"""
from fractions import Fraction as F
from itertools import combinations
from math import prod, isqrt
import json
from zipfile import ZipFile
from pathlib import Path
assert __debug__
if not __debug__:raise SystemExit("Run without -O")
root=Path(__file__).resolve().parents[1] / 'archive'
def data(bundle, name):
 with ZipFile(root/(bundle+'.zip')) as z:return json.loads(z.read(name))
ref={7:F(1,2048),12:F(9,2**26),13:F(1,2**25),19:F(2**12,5**19*3**6),21:F(1,3**9*2**33),22:F(2,5**22),28:F(5**12,3**28*2**52),30:F(2**9,5**30*3**9)}
def check(n,tiles):
 assert len(tiles)==n
 assert all(0<s and min(x,y)>=0 and max(x,y)+s<=1 for x,y,s in tiles)
 for (x,y,s),(u,v,t) in combinations(tiles,2):
  assert max(u-x-s,v-y-s,x-u-t,y-v-t)>=0
 p=prod(s for x,y,s in tiles)
 assert p>ref[n]
 print('square',n,'gain %.8f%%'%((p/ref[n]-1)*100))
check(7,[(F(x,7),F(y,7),F(s,7)) for x,y,s in [(0,0,3),(0,3,3),(3,0,3),(3,3,2),(3,5,2),(5,3,2),(5,5,2)]])
# Rational point close to the algebraic maximizer, enough to establish 9.16%.
a=F(282870727045,10**12);b=F(1,2)-a;c=(1-a)/2
check(12,[(x,y,s) for x,s in [(0,a),(a,a),(2*a,b),(2*a+b,b)] for y in [0,1-s]]+[(1-a,b+i*a,a) for i in range(2)]+[(i*c,(1-c)/2,c) for i in range(2)])
assert a**6*b**4*c**2/ref[12]>F('1.09162592')
# Independently bound the gain at the exact radical by rational endpoints.
q=10**30;r=isqrt(13*q*q)
lo,hi=F(7*q-r-1,12*q),F(7*q-r,12*q)
def bound(x,y):return x**6*(F(1,2)-y)**4*((1-y)/2)**2/ref[12]
assert F('1.0916259233')<bound(lo,hi)<bound(hi,lo)<F('1.0916259234')
for n,d in data('lock','data.json').items():
 z=d['sample'];check(int(n),[tuple(F(t,z['unit']) for t in row[:3]) for row in z['squares']])
# Work with integer pairs A+B sqrt(3). Certify signs by integer square-root
# enclosure of sqrt(3)*|B|. Equality is possible only when A=B=0.
def sign(z):
 a,b=z
 if not b:return (a>0)-(a<0)
 k=isqrt(3*b*b)
 return 1 if a+(k if b>0 else -k-1)>=0 else -1
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def add(x,y):return x[0]+y[0],x[1]+y[1]
def mul(x,y):return x[0]*y[0]+3*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def dot(a,b):return add(mul(a[0],b[0]),mul(a[1],b[1]))
def edges(T):return [tuple(map(sub,u,v)) for u,v in combinations(T,2)]
def apart(A,B):
 for dx,dy in edges(A)+edges(B):
  axis=(dy,sub((0,0),dx))
  signs={sign(sub(dot(a,axis),dot(b,axis))) for a in A for b in B}
  if not {-1,1}<=signs:return True
 return False
base={5:F('0.0542'),6:F('0.0211'),12:F('0.0000128')}
pairs=0
cases=data('tri','triangles.json')['cases']
assert [t['n'] for t in cases]==list(range(5,31))
for t in cases:
 n,D,T=t['n'],t['D'],t['vertices']
 assert D>0 and n==len(T)
 p=(1,0)
 for A in T:
  assert len(A)==3 and all(sign(v)>=0 and sign(sub((D,0),v))>=0 for pt in A for v in pt)
  s,={dot(e,e) for e in edges(A)}
  assert sign(s)>0
  p=mul(p,s)
 for A,B in combinations(T,2):
  assert apart(A,B)
  pairs+=1
 def cmp(v):return sign(sub(mul(p,(v.denominator**2,0)),(D**(2*n)*v.numerator**2,0)))
 l,u=F(t['lower']),F(t['upper'])
 assert 0<l<u and cmp(l)>=0 and cmp(u)<0
 if n in base:
  assert cmp(base[n])>0
  print('triangle',n,'gain >= %.6f%%'%((l/base[n]-1)*100))
print('PASS: 26 triangle layouts,',pairs,'pairs and 8 square layouts')
