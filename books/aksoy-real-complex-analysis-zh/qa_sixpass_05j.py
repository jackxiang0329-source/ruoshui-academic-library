"""Aksoy pass 5, p331 exercises 10--13: deterministic targeted checks."""
import cmath, random
import sympy as sp
rng=random.Random(20261025)
count=0
z,a,b,c,d=sp.symbols('z a b c d')
expr= a/c + (b*c-a*d)/(c*c)/(z+d/c) - (a*z+b)/(c*z+d)
assert sp.factor(expr)==0;count+=1
A,B,C,D,E,F,G,H=sp.symbols('A B C D E F G H')
mat1=sp.Matrix([[A,B],[C,D]]);mat2=sp.Matrix([[E,F],[G,H]])
assert sp.factor((mat1*mat2).det()-mat1.det()*mat2.det())==0;count+=1
for _ in range(600):
    vals=[complex(rng.randint(-7,7),rng.randint(-7,7)) for i in range(8)]
    a,b,c,d,e,f,g,h=vals
    if abs(c)<1e-9 or abs(a*d-b*c)<1e-9 or abs(e*h-f*g)<1e-9:continue
    z=complex(rng.uniform(-3,3),rng.uniform(-3,3))
    if abs(c*z+d)<1e-9 or abs(g*z+h)<1e-9:continue
    T=lambda x:(a*x+b)/(c*x+d)
    Gm=lambda x:(e*x+f)/(g*x+h)
    if abs(c*Gm(z)+d)<1e-9:continue
    t1=z+d/c;t2=1/t1;t3=(b*c-a*d)/(c*c)*t2;t4=t3+a/c
    assert abs(T(z)-t4)<1e-8*(1+abs(T(z)));count+=1
    M=mat1.subs({A:a,B:b,C:c,D:d})*mat2.subs({E:e,F:f,G:g,H:h})
    comp=complex((M[0,0]*z+M[0,1])/(M[1,0]*z+M[1,1]))
    assert abs(T(Gm(z))-comp)<1e-8*(1+abs(comp));count+=1
    v1=complex(rng.uniform(-2,2),rng.uniform(-2,2));v2=complex(rng.uniform(-2,2),rng.uniform(-2,2))
    if abs(v1*v2)<1e-9:continue
    alpha=complex(rng.uniform(-3,3),rng.uniform(-3,3))
    if abs(alpha)<1e-9:continue
    dot=lambda x,y:(x*y.conjugate()).real
    assert abs(dot(alpha*v1,alpha*v2)-abs(alpha)**2*dot(v1,v2))<1e-8;count+=1
    assert abs(dot(alpha*v1,1j*alpha*v2)-abs(alpha)**2*dot(v1,1j*v2))<1e-8;count+=1
assert (1j).conjugate()==-1j;count+=1
assert (1).conjugate()==1;count+=1
print(f'PASS: {count} deterministic symbolic/numeric assertions')
