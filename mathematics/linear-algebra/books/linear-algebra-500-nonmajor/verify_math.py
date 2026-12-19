"""Exact regressions for named anchor examples; supplement, not replace, proof review."""
from collections import Counter
from itertools import combinations, product, permutations
from math import comb
import sympy as S
from build_book import bank
rows={r[0]:r for r in bank()}
count=Counter()

def hit(k, v):
    assert k in rows and bool(v), (k, count[k])
    count[k]+=1

def eq(k, x, y):
    z=x-y
    if isinstance(z,S.MatrixBase):
        hit(k, all(S.expand(a)==0 or S.simplify(a)==0 for a in z))
    else:
        hit(k, S.expand(z)==0 or S.simplify(z)==0)

def data():
    R=S.Rational
    t,a,b,c,x,y,z,s,d=S.symbols('t a b c x y z s d',real=True)
    M=S.Matrix
    I=S.eye
    for n in range(3,8):
        for u in range(-4,5):
            A=M(n,n,lambda i,j: (2+u if i in (0,n-1) else 2) if i==j else (-1 if abs(i-j)==1 else 0))
            eq('1-TK001',A.det(),(1+u)*((n-1)*u+n+1))
    eq('1-TK002',M([[v**p for v in (-2,-1,1,t)] for p in (0,1,3,4)]).det(),6*(-1-2*t)*(t+2)*(t+1)*(t-1))
    for n in (4,6,8):
        for a0,b0 in product((1,2,3),repeat=2):
            A=M(n,n,lambda i,j:a0 if j==(i+1)%n else b0 if j==(i-1)%n else 0)
            eq('1-XZ001',A.det(),-(a0**(n//2)-(-1)**(n//2)*b0**(n//2))**2)
    for p,q in product(range(1,8),repeat=2):
        seq=[i*q+j for j in range(q) for i in range(p)]
        eq('1-XZ002',sum(a0>b0 for i,a0 in enumerate(seq) for b0 in seq[i+1:]),comb(p,2)*comb(q,2))
    A=3*I(3)-S.ones(3);eq('1-PD001',sum(A.adjugate()),27)
    for n in range(1,6):
        for r,s0 in product(range(1,n+1),repeat=2):
            if r+s0>n:
                eq('1-PD002',min(sum(i<r and j<s0 for i,j in enumerate(p)) for p in permutations(range(n))),r+s0-n)
    for knots in ((0,1),(0,1,4),(1,2,3,6),(0,0,2,7),(0,2,3,4,9,10)):
        n=len(knots)
        eq('1-JS001',M(n,n,lambda i,j:abs(knots[i]-knots[j])).det(),(-1)**(n-1)*2**(n-2)*(knots[-1]-knots[0])*S.prod(knots[j+1]-knots[j] for j in range(n-1)))
    equ=a*a+b*b+c*c;s0=a+b+c
    eq('1-JS002',M([[a,b,c],[c,a,b],[b,c,a]]).det(),s0*(3*equ-s0*s0)/2)
    for flat in product((0,1),repeat=9):
        B=M(3,3,flat)
        hit('1-ZM002',abs(B.det()) in (0,1,2))
    if '1-JS003' in rows:
        c1=M([1,1,1]).cross(M([0,1,-1]));c2=M([1,1,1]).cross(M([2,-1,-1]))
        eq('1-JS003',c1.dot(c2),0)
        for k,l in product((-1,1),repeat=2):
            w=3/S.sqrt(2)*(k*c1/6+l*c2/18)
            eq('1-JS003',w.dot(w),1)
            eq('1-JS003',w.dot(c1),3*k/S.sqrt(2))
            eq('1-JS003',w.dot(c2),3*l/S.sqrt(2))
    A=M([[1,1,t],[0,-1,1],[0,0,1]])
    eq('2-TK001',A**2,I(3)+(2*t+1)*M(3,3,[0,0,1,0,0,0,0,0,0]))
    U=M([1,2,-1]);V=M([2,-1,3])
    for j in (R(-1,3),R(1,9),R(1,3),0,R(1,10)):
        P=I(3)+j*U*V.T
        if j==R(1,3):
            eq('2-TK002',P.det(),0);continue
        f=P.inv()
        eq('2-TK002',f,I(3)-j*U*V.T/(1-3*j))
        hit('2-TK002',all(R(1,2)<f[i,i]<R(3,2) for i in range(3))==(-R(1,3)<j<R(1,9)))
    for mat in (M([[0,2],[-2,0]]),M([[0,1,-2],[-1,0,4],[2,-4,0]])):
        eye=I(mat.rows);q=(eye-mat)*(eye+mat).inv()
        eq('2-XZ001',q.T*q,eye);eq('2-XZ001',(eye-q)*(eye+q).inv(),mat)
    q=R(1,9)*M([1,-1,0])*M([[1,1,-2]])+S.ones(3)/3
    eq('2-XZ002',q*q,S.ones(3)/3);hit('2-XZ002',min(q)>0 and q!=S.ones(3)/3)
    u=lambda t:M([[1,t],[0,1]])
    eq('2-JS001',u(a)*u(b).T*u(c),M([[1+a*b,a+c+a*b*c],[b,1+b*c]]))
    A=M([[1,1,0],[0,t,1],[1,1+t,t]])
    B=M([[1,0],[1,1],[2,1]])
    eq('3-TK001',A.det(),t*(t-1))
    for j in (0,1,2):
        hit('3-TK001',(A.subs(t,j).rank()==A.subs(t,j).row_join(B).rank() and A.subs(t,j).rank()<3)==(j==1))
    E=M([[1,0,0],[0,1,0],[0,0,1]])
    E[1,:]=E[1,:]-3*E[0,:];E[2,:]=E[2,:]-2*E[1,:];E[1,:]=E[1,:]-E[0,:]
    eq('3-TK002',E.inv()[:,1],M([0,1,2]))
    h,k=S.symbols('h k')
    v=M([-1+h+k,3-2*h-k,h,k])
    eq('3-XZ001',M([[1,1,1,0],[0,1,2,1],[1,0,-1,-1]])*v,M([2,3,-1]))
    m=M([[1,0,1,a],[0,1,1,b],[1,1,2,c],[x,y,z,d]])
    eq('3-JS001',m.det(),-(c-a-b)*(z-x-y))
    for j in range(-1,8):
        lo=max(0,j-3);hi=min(4,j)
        feasible=lambda u: max(0,u-3)<=min(2+u,3-j+u) and 0<=u<=4 and 0<=j-u
        hit('3-JS002',any(feasible(R(i,4)) for i in range(17))==(0<=j<=6))
        if 0<=j<=6:
            for u0 in (R(lo),R(lo+hi,2),R(hi)):
                for v0 in (max(0,u0-3),min(2+u0,3-j+u0)):
                    A=M([[u0,4-u0,0],[j-u0,v0,3-j+u0-v0],[0,2+u0-v0,3-u0+v0]])
                    hit('3-JS002',min(A)>=0)
                    eq('3-JS002',A*S.ones(3,1),M([4,3,5]))
                    eq('3-JS002',S.ones(1,3)*A,M([[j,6,6-j]]))
    target=M([1,0,2,0])
    for n in (1,2,3):
        works=[]
        for nodes in combinations((-2,-1,0,1,2),n):
            Q=M([[j**ell for j in nodes] for ell in range(4)])
            if Q.rank()==Q.row_join(target).rank():
                works.append(Q.gauss_jordan_solve(target)[0])
        eq('4-TK001',len(works),2 if n==3 else 0)
        eq('4-TK001',sum(int(bool(min(u)>=0)) for u in works),1 if n==3 else 0)
    A=M([[1,0,-1,0],[0,1,0,-1],[1,1,-t,0],[1,-1,0,-t]])
    eq('4-JS002',A.det(),t*t-2)
    for b0 in (S.sqrt(2),-S.sqrt(2)):
        v=M([1/S.sqrt(2),S.sign(b0)/2,S.sign(b0)/2])
        A=M([[3,b0,b0],[b0,2,1],[b0,1,2]])
        eq('5-TK001',A*v,5*v);eq('5-TK001',v.dot(v),1)
    q0=2*x*x+2*x*y+y*y;q1=3*x*x+6*x*y+y*y
    eq('5-JS001',q1+3*q0,(3*x+2*y)**2)
    eq('5-JS001',2*q0-q1,(x-y)**2)
    for v in (-1,0,1,2):
        F=M([[1,-1,1,-1],[1,1,1,1],[0,1,2*a,3*a*a],[0,1,2*v,3*v*v]])
        eq('6-TK001',F.det(),4*(v-a)*(3*a*v+1))
    B=M([[1,0],[1,1]]); C=M([[1,1],[0,1]])
    T=C*M([[1,1],[0,1]])*B.inv()
    eq('6-XZ002',T*T,-I(2))
    E=(x*x+x*y+2*y*y+y*z+z*z)/3
    eq('6-JS002',E.subs({x:2*a-y,z:2*b-y}).expand(),(2*y*y-2*(a+b)*y+4*a*a+4*b*b)/3)

    if '1-PD003' in rows:
        for v in (M([1,0,0]),M([1,2,1]),M([-2,0,3])):
            for u in (M([1,4,3]),M([3,1,2]),M([-2,3,1])):
                A=M([[0,1,-1],[-1,0,3],[1,-3,0]])
                eq('1-PD003',(A+u*v.T).det(),(A+v*u.T).det())
    if '2-JS003' in rows:
        for j in (-2,-1,0,1,3):
            T=M([[0,j],[-1,0]])
            X=M([[1,3],[4,-2]])
            P,Q=2*T*X,2*X*T
            eq('2-JS003',T*P,Q*T)
            if j:
                eq('2-JS003',-T*P/(2*j),X)
            else:
                eq('2-JS003',M([[-P[1,0]/2,-P[1,1]/2],[4,-Q[1,0]/2]]),X)
    if '4-XZ003' in rows:
        for b0,c0 in product((-2,0,1,4),repeat=2):
            U=M([[1,0],[1,0],[0,1],[0,1]])
            V=M([[1,0],[0,1],[b0,0],[0,c0]])
            eq('4-XZ003',4-U.row_join(V).rank(),int(b0==c0))
    if '4-ZM003' in rows:
        for A in (M([[1,1,0],[1,0,1],[0,1,1]]),M([[1,1],[1,0]]),M([[0,1,0],[0,0,1],[1,0,0]])):
            for k in range(1,A.rows):
                hit('4-ZM003',any(A.extract(range(k),j).det()*A.extract(range(k,A.rows),[i for i in range(A.rows) if i not in j]).det()!=0 for j in combinations(range(A.rows),k)))
    if '5-XZ003' in rows:
        eq('5-XZ003',M([[-1+3*a*a,3*a*c],[3*a*c,3+3*c*c]]).det().subs(c*c,1-a*a),12*a*a-6)

def keys():
    expected={'1':'ABA','2':'CDC','3':'ACB','4':'BDD','5':'ADA','6':'BCB'}
    for c,ks in expected.items():
        for i,k in enumerate(ks,1):
            ident=f'{c}-XZ{i:03d}'
            if ident in rows:
                hit(ident,rows[ident][6]==k)


def round2_baseline_revisions():
    t,s,a,b=S.symbols("t s a b",real=True)
    A=S.Matrix([[t,1],[0,t]])
    B=S.Matrix([[0,0],[s,0]])
    eq('1-XZ003',A.row_join(B).col_join(B.row_join(A)).det(),t**4-s**2)
    p=(b**2-1)*(2*a*b+1-3*a*a)
    eq('6-TK001',S.diff(p,b),2*(b-a)*(3*a*b+1))

def round2_new():
    from itertools import product,combinations,permutations
    M=S.Matrix; I=S.eye; Q=S.Rational
    t,a,b,c,x,y,z,u,v,r,s=S.symbols('r2t r2a r2b r2c r2x r2y r2z r2u r2v r2r r2s',real=True)
    # Ch1: proofs use multilinearity, exact minors or explicit counterexamples.
    F=M([[0,a,b,c],[-a,0,x,y],[-b,-x,0,z],[-c,-y,-z,0]])
    eq('1-TK004',F.det(),(a*z-b*y+c*x)**2)
    for m in range(2,7):
        for w in (-1,0,2):
            S0=list(range(1,m))+[w]
            K=M(m,m,lambda i,j:S0[min(i,j)]); K[-1,-1]+=t
            d=[S0[0]]+[S0[i]-S0[i-1] for i in range(1,m)]
            eq('1-JS004',K.det(),S.prod(d[:-1])*(d[-1]+t))
    # Ch2: verify costs by enumerating parenthesizations, not by using printed formulas.
    def costs(dim):
        if len(dim)==2:return [0]
        return [x+y+dim[0]*dim[k]*dim[-1] for k in range(1,len(dim)-1)
                for x in costs(dim[:k+1]) for y in costs(dim[k:])]
    for k in range(1,30):
        q=costs([4,9,k,9,4])
        hit('2-TK006',(min(q)==88*k and q.count(88*k)==1)==(k<=8))
    G=M([[1,1,0],[0,1,1]])
    O=G*S.diag(x,y,z)*G.T
    eq('2-XZ006',O,M([[x+y,y],[y,y+z]]))
    eq('2-XZ006',O.det(),x*y+x*z+y*z)
    for k in (Q(1,2),1,2):
        J=M([[0,k],[-1/S.sympify(k),0]])
        eq('2-PD007',J*J,-I(2))
        hit('2-PD007',(J.T*J==I(2))==(k==1))
    P=M([[0,0,Q(1,3)],[2,0,0],[0,3,0]])
    V=(I(3)-P).inv()
    hit('2-JS006',V[1,0]==2*V[0,0] and V[2,1]==3*V[1,1] and V[2,2]==-1)
    for w in (-1,0,1,2,3):
        A=M([[1,w],[0,1]])
        N=A.copy();N[1,0]+=t
        eq('2-ZM005',N.det()-A.det(),t*A.det()*A.inv()[0,1])
    # Ch3: exact augmented-rank cross-checks and two distinct repairs.
    A=M([[a-b,1,0],[a-b,a*b,0],[1,1,1]])
    eq('3-TK004',A.det(),(a-b)*(a*b-1))
    Q0=S.sqrt(5)
    for i,j in [(1+Q0,1+Q0),(1-Q0,1-Q0),((-3+Q0)/2,(-3-Q0)/2),((-3-Q0)/2,(-3+Q0)/2)]:
        C=A.subs({a:i,b:j}).applyfunc(S.simplify)
        V=M([1,i+j+4,0]).applyfunc(S.simplify)
        hit('3-TK004',C.rank()==C.row_join(V).rank()==2)
    for j in range(-3,4):
        C=M([[1,1,0,0],[0,0,1,1],[j,0,1,0],[1,0,j,0]])
        rhs=M([1,2,j+1,2*j])
        ok=C.rank()==C.row_join(rhs).rank()
        hit('3-XZ004',ok==(j!=-1))
        eq('3-XZ004',C.rank(),3 if abs(j)==1 else 4)
        if ok:
            D=C.col_join(M([[1,0,1,0]])); d=rhs.col_join(M([2]))
            hit('3-XZ004',(D.rank()==D.row_join(d).rank())==(j==1))
    for n in range(2,6):
        for d in product((-1,0,1),repeat=n):
            k=d.count(0)
            if k: eq('3-TK007',(S.ones(n)+S.diag(*d)).rank(),n-k+1)
    for j,k in product(range(-2,4),range(-3,4)):
        A=M([[1,-2,1,0,0],[0,1,-2,1,0],[0,0,1,-2,1],[1,0,0,0,1],[0,1,0,j,0]])
        B=M([1,1,1,2,k]); ok=A.rank()==A.row_join(B).rank()
        hit('3-JS006',ok==(j!=1 or k==-1))
        if ok:
            q=Q(k+2-j,j-1) if j!=1 else S.Integer(1)
            eq('3-JS006',A*M([-2-2*q+i*q+S.binomial(i,2) for i in range(5)]),B)
    for k in (0,1,2,3,4):
        X=M([2*k,12-3*k,k])
        eq('3-JS007',M([[1,1,1],[1,2,4],[3,1,2]])*X,M([12,24,12+5*k]))
    UA=M([[1,2],[2,-1]]); VB=M([[3,0],[1,2]])
    eq('3-ZM004',(UA*VB.T).det(),UA.det()*VB.det())
    # Ch4: retained coordinates, orbital span, finite-interval deletion and sharp bound.
    P=M([[1]*6,[1,1,2,2,3,3]]);N=M.hstack(*P.nullspace())
    eq('4-TK004',sum(N[[j for j in range(6) if j not in T],:].rank()==4 for T in combinations(range(6),2)),12)
    e1,e2,e3=[I(3)[:,k] for k in range(3)]
    A=[e1,e2,e1+e2,e1-e2,e3,e1+e3,e1-e3,e3,e1]
    def rank(cols): return M.hstack(*cols).rank() if cols else 0
    eq('4-XZ006',max(k for k in range(1,10) for i in range(10-k) if rank(A[:i]+A[i+k:])==3),5)
    for a0,b0 in ((1,-1),(0,1),(-2,1)):
        orb=M.hstack(*[M(y) for y in set(permutations((a0,a0,b0,b0)))])
        eq('4-XZ007',orb.rank(),3 if a0+b0==0 else 4)
    for j in range(1,7):
        hit('4-ZM005',M.hstack(I(j),-S.ones(j,1)).nullspace()==[S.ones(j+1,1)])
    # Ch5: two-dimensional Gram representation, resonance of a matrix equation.
    V=M([[-3,5],[8,3]])/7; G=M([[1,Q(1,2)],[Q(1,2),1]])
    eq('5-TK007',V*V,I(2));eq('5-TK007',V.T*G*V,G)
    eq('5-TK007',V*M([1,2]),M([1,2]));eq('5-TK007',V*M([5,-4]),M([-5,4]))
    A=S.diag(1,-1); B=M([[0,1],[1,0]])
    units=[M(2,2,[int(j==i) for j in range(4)]) for i in range(4)]
    for k in range(-3,4):
        L=M.hstack(*[(A*E-E*B+k*E).reshape(4,1) for E in units])
        eq('5-JS007',4-L.rank(),2 if k==0 else 1 if abs(k)==2 else 0)
    G=M([[2,1],[1,2]])
    for B in [S.zeros(2,3),M([[1,2,3],[2,4,6]]),M([[1,0,2],[0,1,3]])]:
        C=G.row_join(B).col_join(B.T.row_join(S.zeros(3)))
        P=I(5);P[:2,2:]=-G.inv()*B
        eq('5-ZM004',P.T*C*P,S.diag(G,-B.T*G.inv()*B))
    # Ch6: sampling coefficients, blind-frequency counts, involution fit.
    N=M([[0,1,1],[0,0,1],[0,0,0]]);ell=M([[a,b,c]])
    for i,j in ((0,2),(1,2),(2,5),(4,2),(2,2)):
        eq('6-TK006',M.vstack(ell,ell*(I(3)+N)**i,ell*(I(3)+N)**j).det(),a**3*i*j*(j-i)/2)
    for n in range(1,28):
        eq('6-TK007',sum(k%4==2 for k in range(1,n+1)),(n+2)//4)
    P=M([[0,1],[1,0],[0,0]])
    f=M([3-c,c-3,1]);g=M([(c+3)/3,(c+3)/3,-1])
    for x0 in (f,g):
        eq('6-JS007',P.row_join(x0)**2,I(3))
        eq('6-JS007',M([[1,2,3]])*x0,M([c]))
    eq('6-JS007',f.dot(f)-g.dot(g),8*(2*c-3)*(c-6)/9)
    for chapter in range(1,7):
        for i,key in enumerate('ABCD',4):
            ident=f'{chapter}-XZ{i:03}'
            hit(ident,rows[ident][6]==key)


if __name__=='__main__':
    data();keys();round2_baseline_revisions();round2_new()
    print(f'{sum(count.values())} 个独立符号/整数复算与选项断言，涉及 {len(count)} 个题号。未列题目以逐题审校表为准。')
