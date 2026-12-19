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


def round3_choice_contents():
    from hashlib import sha256
    recertified = {
    '1-XZ001': 'c7bafeb3354378ba2afc',
    '1-XZ002': '482b52d61d7d096cf81c',
    '1-XZ003': '985fb8f386fcdb958675',
    '1-XZ004': '007a6b898bede52bd889',
    '1-XZ005': '5b32f7382b4bdcafc96b',
    '1-XZ006': 'b71be43b02045b8b4173',
    '1-XZ007': '4caede9edfa7a0080ca6',
    '1-XZ008': 'e45dfc99e5b096e9f248',
    '1-XZ009': '8286d309c7b354f725dc',
    '1-XZ010': '65522b2d8a3a49b6a03d',
    '1-XZ011': '4f5d1010d013b6273719',
    '2-XZ001': 'c5db885323852b4a73b9',
    '2-XZ002': '0b8540d82d034f65ea7f',
    '2-XZ003': '48129ec71240f9651870',
    '2-XZ004': '80bcc49e81124c1909f3',
    '2-XZ005': '861bd7b928878a591281',
    '2-XZ006': '20f1f9a9ca5fa3945be7',
    '2-XZ007': '9c5031a1ded21e36eaf3',
    '2-XZ008': 'c59672abfe48e7cf7308',
    '2-XZ009': '784b82577a1e27213777',
    '2-XZ010': 'e8820dd7efd18295ccb9',
    '2-XZ011': 'dd01c5729e340351e2c8',
    '3-XZ001': '5271e489dfc9fd43065c',
    '3-XZ002': '0117e9f26dc00513d633',
    '3-XZ003': 'ca18c0ac97c1dad6170a',
    '3-XZ004': '2e9a26a541623dda1446',
    '3-XZ005': '94fc5cc17ac51f67ec6b',
    '3-XZ006': '1317bfcf984a09745b6e',
    '3-XZ007': '8a38323ec17927ac2d5c',
    '3-XZ008': '068b21762a0c5c7955d6',
    '3-XZ009': '9bd2d7b04cefa9be64a0',
    '3-XZ010': 'e724b317e0a6f8408503',
    '3-XZ011': 'b7d6f6b1a6c8fd5b5d20',
    '4-XZ001': 'f9f01f5beed52e171f40',
    '4-XZ002': 'ef31a316b11fce229caa',
    '4-XZ003': '84f31cbe406f25a5377d',
    '4-XZ004': '9462c9600053c644cc99',
    '4-XZ005': 'a02920e726ed7f6b064b',
    '4-XZ006': 'a799d17e42b8a17f3091',
    '4-XZ007': '4a5b06b0ed4b54b09e99',
    '4-XZ008': '11047ff79b30ff58d689',
    '4-XZ009': 'f0cdfa85fb90a97d7edf',
    '4-XZ010': 'ede6eacfa02db85a4d9a',
    '4-XZ011': '1ab7338a9948250f1929',
    '5-XZ001': 'ca54e2118d4d8f210d4c',
    '5-XZ002': '9f7243e3549578d40d50',
    '5-XZ003': '97fd95f7d9a7d40dcc4a',
    '5-XZ004': '2428faed8ea1c1bbc5e5',
    '5-XZ005': '7d43bb73d56840ed988c',
    '5-XZ006': '55ff652bcf71f9243470',
    '5-XZ007': '3eadff0a0bd5bdd4f7b2',
    '5-XZ008': '6726d83e8da05fff22b3',
    '5-XZ009': 'e5aadbf418c9b91da8f4',
    '5-XZ010': '75ce61e60b3fa8820ae1',
    '5-XZ011': '68fb7ddcc0a8fe1583af',
    '6-XZ001': '3714777d368440407429',
    '6-XZ002': '1e0e373d46fab0133b71',
    '6-XZ003': '9257ef84547a79deb49f',
    '6-XZ004': '96549a9a5f5d45aefc54',
    '6-XZ005': 'ede6eacfa02db85a4d9a',
    '6-XZ006': '8c90d54d1ab8b30fcc6c',
    '6-XZ007': 'ede6eacfa02db85a4d9a',
    '6-XZ008': 'ede6eacfa02db85a4d9a',
    '6-XZ009': 'a06b545b6a944727a2f2',
    }
    for ident, digest in recertified.items():
        if ident not in rows:
            continue
        _, _, _, _, _, stem, key, _ = rows[ident]
        p = stem.index(r'\opts')+5
        opts = []
        for _ in 'ABCD':
            while stem[p].isspace():
                p += 1
            assert stem[p] == '{', ident
            a = p+1
            p += 1
            depth = 1
            while depth:
                if stem[p:p+2] in (r'\{',r'\}'):
                    p += 2
                    continue
                depth += (stem[p] == '{')-(stem[p] == '}')
                p += 1
            opts.append(stem[a:p-1])
        hit(ident, len(set(opts)) == 4)
        chosen = opts['ABCD'.index(key)]
        hit(ident, sha256(chosen.encode()).hexdigest()[:20] == digest)

def round3_revised():
    t=S.symbols('t', real=True)
    a=S.Matrix([[1,2],[0,3]]); b=S.Matrix([[0,1],[1,0]])
    c=a+t*b
    eq('2-JS007', (a.inv()-c.inv())[0,1], -S.Rational(2,3)+(2+t)/((1-t)*(3+t)))
    eq('2-JS007', (c*b-b*c)[0,0],2)
    for z in (0,-S.Rational(7,2),2,4):
        f=c.subs(t,z)
        k=z*f*b*f.inv()
        eq('2-JS007', a.inv()-f.inv(), a.inv()*f.inv()*k)
        hit('2-JS007', ((a.inv()-f.inv())[0,1]==0)==(z in (0,-S.Rational(7,2))))
    a=S.diag(1,-1); b=S.diag(-1,1); e=S.Matrix([1,0])
    hit('5-PD007', a.trace()==b.trace() and e.dot(a*e)!=e.dot(b*e))
    for c,d in ((1,0),(0,1),(S.Rational(3,5),S.Rational(4,5))):
        r=S.Matrix([[1,0,0],[0,c,-d],[0,d,c]])
        a=S.diag(1,1,-1); b=r.T*a*r; e=S.Matrix([1,0,0])
        eq('5-PD007',r.T*r,S.eye(3))
        eq('5-PD007',r*e,e)
        eq('5-PD007',e.dot(a*e),e.dot(b*e))


def round3_chapter_1():
    import sympy as s
    from itertools import permutations,combinations,product
    from math import gcd
    from collections import Counter
    M=s.Matrix
    t=s.symbols('t',real=True)
    C=Counter()
    def chk(i,v):
     assert v,i
     C[i]+=1
    S=[1,2,3,4,6,12]
    A=M(6,6,lambda i,j:gcd(S[i],S[j])); A[-1,-1]=t
    chk('1-TK008',s.expand(A.det()-8*(t-8))==0)
    Z=[]
    for d in (3,-4):
     b=2*d;a=s.Rational(12+b,d); f=lambda x:(a*x+b)/(x+d)
     chk('1-TK009', f(1)==3 and f(0)==2 and a*d-b==12);Z.append(f(3))
    chk('1-TK009',set(Z)=={4,11})
    import random
    rng=random.Random(271)
    for k in range(48):
     A=M(6,6,lambda i,j:3 if i==j else 2*rng.choice([-5,-3,-1,1,3,5]))
     chk('1-TK010',A.det()%8==5)
    A=M([[0,0,0,0],[-4,1,0,0],[3,0,1,0],[-6,0,0,1]])
    z={}
    for v in permutations([0,2,5,9]):
     A[0,:]=M([v]);z[v]=A.det()
    chk('1-TK011',sorted(set(z.values()))[-2:]==[68,76] and {v for v,a in z.items() if a==68}=={(0,5,2,9),(2,9,0,5)})
    for a,b,c,d,e,f in product((1,2),repeat=6):
     g=s.Rational(b*d*e,a*c*f)
     chk('1-XZ008',(g==1)==(a*c*f==b*d*e))
    for u,v in product([-2,-1,1,2],repeat=2):
     for z in [-4,0,5]:
      pol=M([[t,0,u],[0,t-2,v],[u,v,t-z]]).det()
      chk('1-XZ009',pol.subs(t,0)>0 and pol.subs(t,2)<0 and s.degree(pol,t)==3 and s.LC(s.Poly(pol,t))==1)
    for bits in product([0,1],repeat=6):
     A=s.zeros(4)
     for (i,j),b in zip(combinations(range(4),2),bits): A[i,j]=b; A[j,i]=1-b
     chk('1-XZ010',A.det() in [-1,0])
    for k in range(30):
     P,Q,R,S=[M([rng.randrange(-4,5) for _ in range(3)]) for j in range(4)]
     old=M.hstack(Q-P,R-P,S-P).det();new=M.hstack((2*S+P)/3-R,(3*P+Q)/4-R,(Q+R)/2-R).det()
     chk('1-XZ011',new==old/4)
    A=M([[1,0,1],[0,1,-1],[1,1,0]])
    chk('1-PD008',A.det()==0 and A.applyfunc(abs).det()==-2)
    for k in range(60):
     A=M(3,3,lambda i,j:rng.randrange(-2,3))
     if A.det()!=0:chk('1-PD009',any(all(A.extract(ix[:j],range(j)).det()!=0 for j in range(1,4)) for ix in permutations(range(3))))
    A=M([[1,1,1],[1,2,3],[4,12,19]])
    chk('1-PD010',A.det()==-1 and all(A.extract(i,j).det()>0 for i,j in product(combinations(range(3),2),repeat=2)))
    trial=list(product([-1,1],repeat=3))
    for z in trial:
     vals=[(s.diag(*z)+s.diag(*u)).det() for u in trial]
     chk('1-PD011',sum(v!=0 for v in vals)==1 and abs(vals[trial.index(z)])==8)
    for k in range(25):
     A=M(3,3,lambda i,j:rng.randrange(-4,5))
     chk('1-PD011',sum(s.prod(u)*(A+s.diag(*u)).det() for u in trial)==8)
    for k in range(80):
     A=M(3,3,lambda i,j:rng.randrange(-3,4));p,q,r,z=[A[i:i+2,j:j+2].det() for i,j in product(range(2),repeat=2)]
     chk('1-JS008',A[1,1]*A.det()==p*z-q*r)
    for i in range(11):
     for j in range(11):
      x=s.Rational(i,10);y=x+s.Rational(j,10);val=2*x**2+2*x-y**2
      chk('1-JS009',-1<=val<=3 and ((val==-1)==(x==0 and y==1)) and ((val==3)==(x==y==1)))
    for k in range(60):
     v=[(rng.randrange(-3,4),rng.randrange(-3,4)) for _ in range(3)]
     A=M([[x**2,2*x*y,y*y] for x,y in v]);d=[M([v[i],v[j]]).det() for i,j in combinations(range(3),2)]
     chk('1-JS010',A.det()==2*s.prod(d))
    H=M([[1]])
    for _ in range(4):H=H.row_join(H).col_join(H.row_join(-H))
    chk('1-JS011',H.det()==2**32 and H.minor_submatrix(2,4).det()==2**28)
    for js in product(range(3),repeat=3):
     A=s.zeros(3)
     for i,j in enumerate(js): A[i,j]=1
     chk('1-ZM008',(abs(A.det())==1)==(len(set(js))==3))
    def paths(y,Y):
     L=3+Y-y
     for ups in combinations(range(L),Y-y):
      x=0;z=y;ans={(x,z)}
      for k in range(L):
       if k in ups:z+=1
       else:x+=1
       ans.add((x,z))
      yield ans
    chk('1-ZM009',sum(not p&q for p,q in product(paths(0,2),paths(1,3)))==20)
    for n in range(2,8):
     a=M(n,n,lambda i,j:rng.randrange(-3,4));b=M(n,n,lambda i,j:a[i,j]-a[n-1-j,n-1-i])
     chk('1-ZM010',b.det()==(-1)**n*b.det())
    A=M([[1]*4,[0,1,2,4],[0,1,4,16]]);ds=[A[:,[j for j in range(4) if j!=i]].det() for i in range(4)];cs=[s.Rational(d,1)/s.root(s.prod(ds),4) for d in ds]
    chk('1-ZM011',s.simplify(s.prod(cs)-1)==0 and len({s.simplify(d*s.prod(cs)/c) for d,c in zip(ds,cs)})==1)
    return sum(C.values())


def round3_chapter_2():
    from itertools import product,combinations
    from fractions import Fraction as F
    import sympy as s
    M=s.Matrix; I=s.eye; dg=s.diag
    def check(id,val):
     assert bool(val),id
     checks[id]=checks.get(id,0)+1
    checks={}
    def test(id,*vals):
     for v in vals:check('2-'+id,v)
    N=M([[0,2,1,-2],[0,0,-1,4],[0,0,0,3],[0,0,0,0]]);U=I(4)+N
    test('TK008',U**2==M([[1,4,0,7],[0,1,-2,5],[0,0,1,6],[0,0,0,1]]),U.inv()[0,3]==19)
    sol=set()
    for signs in product((-1,1),repeat=11):
     if all(signs[i]*signs[5+j]*(-1 if i<3 else 1)*(-1 if j<4 else 1)==1 for i in range(5) for j in range(6)):sol.add(signs.count(-1))
    test('TK009',sol=={4,7})
    P=M([[1,1],[0,1]]);Q=P.T
    arrays=[M([[a,b],[b,6-a]]) for a in range(1,6) for b in range(-8,9) if a*(6-a)-b*b==1]
    test('TK010',{s.trace(A*P*Q-A*Q*P) for A in arrays}=={-4,4},len(arrays)==4)
    for d in [1,-1]:
     for i in range(1,101):
      u=s.Rational(i,12);v=u-d;p=u/d
      roots=(0<u<=s.Rational(25,4) and 0<v<=4)
      pred=(1<p<=5 if d==1 else -3<=p<0)
      test('TK011',bool(roots)==bool(pred))
      if roots:test('TK011',(v==4)==(p in (-3,5)))
    def winners(t):
     cost={k:11*k*k+720*t/F(k*k) for k in (1,2,3,4,6,12)}
     return {k for k,x in cost.items() if x==min(cost.values())}
    for i in range(1,182):
     val=F(i,180)
     test('XZ008',(winners(val)=={2})==(F(11,180)<val<F(11,20)))
    test('XZ008',winners(F(11,180))=={1,2},winners(F(11,20))=={2,3})
    A=dg(1,-1);B=P-I(2)
    for a,b,k in [(3,7,5),(-2,0,4),(2,-3,1)]:
     W=(A+a*B)*(A+b*B);test('XZ009',W**k==I(2)+k*(b-a)*A*B,W**k!=I(2))
    for a,b in product(range(-3,4),repeat=2):
     g=lambda x,y:(y+a,x+b);test('XZ010',g(*g(2,3))==(2+a+b,3+a+b))
    for t_ in range(-8,9):
     t=F(t_,4)
     actual=max(max(abs((t-1)*x+(t+1)*y),abs(2*t*x+y)) for x,y in product((-1,1),repeat=2))
     test('XZ011',(actual==2)==(-F(1,2)<=t<=F(1,2)))
    A=2*I(2)+B/2;test('PD008',A**2==4*I(2)+2*B,A**3==8*I(2)+6*B)
    A=dg(1,2);V=M([[0,1],[1,0]])
    test('PD009',A*V!=V*A,A*s.zeros(2)*V==s.zeros(2))
    A=s.ones(2)*(-1);test('PD010',A**2==2*s.ones(2),A**3==-4*s.ones(2))
    A=M([[0,2],[1,0]]);test('PD011',A.T*A==dg(1,4),A*A.T==dg(4,1))
    P=I(3);Q=I(3);P[0,1]=Q[1,2]=1
    n=0
    for loc in combinations(range(7),3):
     W=I(3)
     for i in range(7):W=W*(Q if i in loc else P)
     n+=int(W[0,2]==6)
    test('JS008',n==5)
    t,z=s.symbols('t z')
    A=M([[1,1+t],[1-t,2]])
    test('JS009',s.simplify(s.trace(A.inv())-3/(1+t*t))==0)
    A=M([[t,-1],[1,0]])
    test('JS010',A**3==M([[t**3-2*t,1-t*t],[t*t-1,-t]]),A.subs(t,1)**3==-I(2),A.subs(t,-1)**3==I(2))
    q=s.symbols('q');A=M([[1,1,0],[2,2,t],[3,3+z,5]])
    L=M([[1,0,0],[2,1,0],[3,q,1]]);U=M([[1,1,0],[0,0,t],[0,0,5-q*t]])
    test('JS011',A.det()==-z*t,L*U==A.subs(z,0))
    A=M([[1,3,4],[2,1,1],[0,-1,6]]);B=A.T
    D=dg(1,-2,3);T=lambda X:D*X*D.inv()
    test('ZM008',T(A*B)==T(A)*T(B))
    V=M([[1,u,v,w,u*v] for u,v,w in product([-1,1],repeat=3)]).T
    test('ZM009',V*V.T==8*I(5))
    for a,b in product(range(1,13),repeat=2):
     if s.gcd(a,b)!=1:continue
     cand=[(c,d) for c,d in product(range(-14,15),repeat=2) if a*d-b*c==1]
     minnorm=min(c*c+d*d for c,d in cand);best=[v for v in cand if sum(i*i for i in v)==minnorm]
     test('ZM010',(len(best)==2)==(a==b==1))
     if (a,b)==(8,5):test('ZM010',best==[(3,2)])
    for r in range(2,7):
     A=s.zeros(r);C=s.zeros(r);B=I(r)
     for i in range(r-1):A[i,i+1]=1
     C[r-1,0]=1;X=sum((A**j*C*B**j for j in range(r)),s.zeros(r))
     test('ZM011',X-A*X*B==C,(A**(r-1)*C)[0,0]==1,C**2==s.zeros(r))
    return sum(checks.values())


def round3_chapter_3():
    from fractions import Fraction as F
    from itertools import product,permutations,combinations
    from sympy import Matrix as M,eye,zeros,symbols,simplify,diag
    from collections import Counter
    C=Counter()
    def test(id,truth):
     assert truth,id
     C[id]+=1
    A=M([[2,1,0],[0,3,1],[0,0,2]])
    test('TK008',12*A.inv()==M([[6,-2,1],[0,4,-2],[0,0,6]]))
    for a,b,c in product(range(-1,2),repeat=3):
     v=[a,b,c,1,0,0]
     B=M(6,6,lambda i,j:v[i-j] if i>=j else 0)
     test('TK009',(6-B.rank()==2)==(a==b==0 and c!=0))
    x,y=F(8,5),F(-1,5)
    test('TK010',(x-1,y-1,2*x-y-4)==(F(3,5),F(-6,5),F(-3,5)))
    for n in range(2,10):
     B=M(n,n,lambda i,j:1 if j==n-1 or i==j else (-1 if i>j else 0));k=0
     for j in range(n-1):
      for i in range(j+1,n):
       r=B[i,j]/B[j,j];B[i,:]-=r*B[j,:];k+=1
     test('TK011',(B[-1,-1],k)==(2**(n-1),n*(n-1)//2))
    a,b,c,d,t=symbols('a b c d t', nonzero=True)
    S=M([[t,t*t],[t*t,2*t**3]]).inv()*M([a*t+b*t*t,c*t*t+d*t**3+t**4])
    test('XZ008',simplify(S-M([2*a-c+(2*b-d)*t-t*t,(c-a)/t+d-b+t]))==zeros(2,1))
    for bb in range(-2,3):
     for tt in [-2,-1,1,2]:
      UV=S.subs({a:3,c:3,b:bb,d:bb+2,t:tt})
      test('XZ008',UV==M([3+(bb-2)*tt-tt*tt,2+tt]))
    B=M([[0,1,2],[1,1,1],[2,1,1]])
    ok=[p for p in permutations(range(3)) if all(B.extract(p[:i],p[:i]).det()!=0 for i in (1,2,3))]
    test('XZ009',ok==[(1,0,2),(2,0,1)])
    pts=[(x,y,z) for x,y,z in product(range(-5,6),repeat=3) if abs(x+y)==2 and abs(x-y)==4 and abs(z)==3 and x+z==0]
    test('XZ010',len(pts)==2)
    test('XZ011',M([[1,0,2],[0,2,1],[1,1,1]])*M([4,1,-2])==M([0,0,3]))
    B=M([[1,0],[0,1],[1,1]])
    for j in range(3):
     b=eye(3)[:,j];test('PD008',B.row_join(b).rank()==3 and B.extract([i for i in range(3) if i!=j],[0,1]).rank()==2)
    test('PD009',M([[1,1]])*M([1,-1])==M([0]))
    u,v,w,z=symbols('u v w z');P=M([[u,w],[v,z]])
    test('PD010',P*diag(1,0)-diag(2,0)*P==M([[-u,-2*w],[v,0]]))
    for n in range(2,10):
     B=M(n,n,lambda i,j: -1 if i==j and i>0 else 1)
     test('PD011',B.det()==(-2)**(n-1) and B.applyfunc(lambda x:x*x).rank()==1)
    a,b,c,d,g=symbols('a b c d g',positive=True)
    eq=M([[a+b+g,-g],[-g,c+d+g]]);u,v=eq.inv()*M([a,c])
    test('JS008',simplify((u-v)*eq.det()-a*d+b*c)==0)
    found=[]
    for p,q in product(range(-8,9),repeat=2):
     B=M([[p,-p-q,q],[q-p,0,p-q],[-q,p+q,-p]])+4*__import__('sympy').ones(3)
     if min(B)>=0:
      test('JS009',all(sum(B[i,:])==sum(B[:,i])==12 for i in range(3)) and B.trace()==12 and B[2,0]+B[1,1]+B[0,2]==12)
      found.append(list(B))
    test('JS009',(len(found),sum(x.count(0)==1 for x in found))==(41,12))
    n=4;B=M(2**n,2**n,lambda i,j:int((i&j)==j))
    B1=B.inv();counts=[x.bit_count() for x in range(2**n)]
    test('JS010',B1*M([(1+k)**2+2**k for k in counts])==M([[2,4,3][k] if k<3 else 1 for k in counts]))
    for j in range(16):test('JS010',all(B1[i,j]==((-1)**(counts[i]-counts[j]) if i&j==j else 0) for i in range(16)))
    A=M([[1,1,2],[3,0,1]])
    for t in range(-3,9):
     D=F(t-4);b=M([4,t,0])
     expect=[None,M([1+5*D/12,1+D/12,1-D/4]),M([1+D/3,1-D/3,1])]
     for j in range(3):
      coeff=[-1]*3;coeff[j]=2;B=A.col_join(M([coeff]))
      if j==0:
       test('JS011',B.rank()==2 and (B.row_join(b).rank()==2)==(t==4))
      else:test('JS011',B.inv()*b==expect[j])
     if t!=4:test('JS011',expect[1]!=expect[2])
    for d in map(F,range(-4,5)):
     x,y,z=1-d/4,1-5*d/4,1+3*d/4
     test('JS011',2*x==y+z and A*M([x,y,z])==M([4,4]))
    for ux,uy,vx,vy in product(range(-2,3),repeat=4):
     const=len({(ux+h*(vx-ux))*(uy+h*(vy-uy)) for h in (0,1,2)})==1
     test('ZM008',const==((ux==vx and uy==vy) or ux==vx==0 or uy==vy==0))
    for n in range(1,7):
     for r in range(n):
      k=n-r;B=zeros(n+k)
      for j in range(r):B[j,j]=1
      for j in range(k):B[r+j,n+j]=B[n+j,r+j]=1
      test('ZM009',B[:n,:n].rank()==r and B[n:,n:]==zeros(k) and abs(B.det())==1)
    t=symbols('t')
    for r,d in product(range(1,5),repeat=2):
     B=zeros(r,r+1)
     for j in range(r): B[j,j]=-t**d;B[j,j+1]=1
     X=M([t**(d*j) for j in range(r+1)])
     test('ZM010',B*X==zeros(r,1) and B[:,1:].det()==1 and X[-1].as_poly(t).degree()==r*d)
    A=M([[t,1,2],[0,t,3],[t,t+1,5]])
    B=A[:2,:2];bc=-A[:2,2];D=B.det()
    X=M([M.hstack(bc,B[:,1]).det(),M.hstack(B[:,0],bc).det(),D])
    test('ZM010',simplify(A*X)==zeros(3,1) and all(X[j].as_poly(t).degree()<=2 for j in range(3)))
    B=M([[1,0,-2],[0,1,-3]]);h=M([2,3,1])
    for b,c in product(range(-2,3),repeat=2):
     u=M([b,c,0]);s=max([0]+[-x/y for x,y in zip(u,h)]);z=u+s*h
     test('ZM011',min(z)>=0 and B*z==M([b,c]))
    return sum(C.values())


def round3_chapter_4():
    from itertools import product,combinations
    import sympy as s
    from collections import Counter
    from fractions import Fraction
    M=s.Matrix; I=s.eye(3); a,b,c=[I.col(i) for i in range(3)]
    C=M.hstack
    count=0
    def ck(x):
     nonlocal count
     assert x
     count+=1
    out=set()
    for v in product(range(2),repeat=5):
     out.add(tuple(C(a,b,c,a+b,b+c)*M(v)))
    ck(len(out)==24)
    B=C(a+b,b+c,a+c)
    ck(sum(all(z.q==1 for z in B.inv()*M(w)) for w in product(range(5),repeat=3))==63)
    for u in (s.Rational(1,2),s.Rational(3,2),0,1,2):
     ts=[s.Rational(i,4) for i in range(9)]
     ck(M([[1,t,abs(t-u),abs(t-1)] for t in ts]).rank()==(3 if u in (0,1,2) else 4))
    A=s.eye(7)[:4,:];D=s.eye(7)[2:6,:];ck(A.col_join(D).rank()-A.rank()==2)
    ck(M([[0,0,0,1],[1,1,1,-1],[2,4,8,-1]]).nullspace()==[M([2,-3,1,0])])
    ck(len({tuple(s.sign(q) for q in [x,y,x+y,x-y]) for x,y in product(range(-4,5),repeat=2) if x*y*(x-y)*(x+y)})==8)
    t=s.symbols('t')
    a0=M([0,2,2,-1,-1,0]);b0=M([0,1,1,1,-1,2]);sq=lambda v:v.applyfunc(lambda z:z**2)
    ck(C(a0,b0,sq(a0),sq(b0)).rank()==4)
    ck(all(v[0]==0 and v[1]==v[2] for v in [a0,b0,sq(a0),sq(b0)]))
    for L,ok in [([[1,0],[0,1]],1),([[1,1],[1,-1]],1),([[2,1],[1,2]],1),([[1,1],[3,3]],0)]:ck(int(M(L).det()!=0)==ok)
    H=M([[1,0,1,1],[0,1,1,-1]])
    N=C(*H.nullspace())
    for ix in combinations(range(4),2):
     j=[k for k in range(4) if k not in ix];ck(bool(H[:,ix].det())==bool(N[j,:].det()))
    orth=[M([1,0]),M([-1,0]),M([0,1]),M([0,-1])]
    ck(all(u.dot(v)<=0 for u,v in combinations(orth,2)))
    ck(C(*orth)*M([1,1,-1,-1])==s.zeros(2,1))
    L=C(a,b,c,a+b+c)
    for ix in combinations(range(4),3):ck(L[:,ix].rank()==3)
    for k in range(1,7):
     eye=s.eye(k+2); indices=[0]+[z for i in range(1,k+1) for z in [i,i]]+[k+1]
     ck(sum(x==y for x,y in zip(indices,indices[1:]))==k)
     ck(all(eye[:,indices[i:i+3]].rank()==2 for i in range(len(indices)-2)))
     ck(eye[:,indices].rank()==k+2)
    for par in (0,1):
     tet=[M(t)/2 for t in product([-1,1],repeat=3) if t.count(-1)%2==par]
     ck({tuple(x+y) for x,y in combinations(tet,2)}=={tuple(u*z) for u in [1,-1] for z in [a,b,c]})
    L=[(1,0),(0,1),(1,1),(1,-1)]
    for k in combinations(range(4),3):
     E=M([L[i] for i in k]);ck((E.rank()==E.row_join(s.ones(3,1)).rank())==(k==(0,2,3)))
    for t in range(-2,3):
     w=M([[1,0],[0,t*t],[t,0],[0,t],[t*t,0],[0,1]])
     ck(w.rank()==2)
     U=M([[1,0],[0,t],[t,0],[0,1]])
     for sl in [w[:4,:],w[2:,:]]:ck(U.row_join(sl).rank()==2)
    v=lambda x,y,z:[x*x,y*y,z*z,x*y,y*z,z*x]
    S=M([v(x,y,z) for x,y,z in product(range(-1,2),repeat=3) if x==y or y==z])
    ck(S.rank()==5)
    for xyz in product(range(-1,2),repeat=3):
     x,y,z=xyz;ck(S.col_join(M([v(*xyz)])).rank()==5+int((x-y)*(y-z)!=0))
    for f in product(range(-1,2),repeat=3):
     vals=[sum(a*b for a,b in zip(f,z)) for z in product(range(2),repeat=3)]
     ck(all(q in (0,1) for q in vals)==(all(i in (0,1) for i in f) and sum(f)<=1))
    ck(abs(M([[1,1],[1,-1]]).det())==2)
    x=M([1,2]);y=M([3,-1]);p=M([[4,0,1]]);q=M([[2,1,-3]])
    ck((x*p+y*q).rank()==2);ck((x*p+x*q).rank()==1)
    F=M([[1,0,1,1,2],[0,1,1,-1,0]])
    for costs in [(1,2,3,4,5),(2,2,4,4,4),(0,1,2,3,4)]:
     ks=[z for z in combinations(range(5),2) if F[:,z].rank()==2]
     ck(sum(costs[k] for k in (0,1))==min(sum(costs[k] for k in z) for z in ks))
    return count


def round3_chapter_5():
    import sympy as S
    from itertools import product
    from collections import Counter
    M=S.Matrix; I=S.eye; D=S.diag; t=S.symbols('t'); done={}
    def ck(k,*values):
     assert all(values),k
     done[k]=done.get(k,0)+len(values)
    v=lambda x:M(x)
    one=S.Rational(1,2)
    Q=M([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]])/2
    H=Q.T*D(-3,1,2,4)*Q
    ck('TK008',Q*Q.T==I(4),H.diagonal()==M([[1]*4]),sum(H[i,j]**2 for i in range(4) for j in range(i+1,4))==13)
    C=M([[1,1,0],[0,1,1]]);F=M.vstack(M.hstack(S.zeros(2),C),M.hstack(C.T,S.zeros(3)))
    ck('TK009',(C*C.T).eigenvals()=={1:1,3:1},F.eigenvals()=={1:1,-1:1,S.sqrt(3):1,-S.sqrt(3):1,0:1},len(F.nullspace())==1)
    A=D(-1,0,2)
    for x in product([-1,1],repeat=3):
     X=v(x)/S.sqrt(3);ck('TK010',abs(M.hstack(X,A*X,A**2*X).det())==2/S.sqrt(3))
    b=S.symbols('b')
    A=M([[t,2,0],[2,b,3],[0,3,t**2-2]])
    V=v([3,0,-2])
    for z in [-1,2]:ck('TK011',A.subs(t,z)*V==z*V)
    ck('TK011',S.solve(list(A*V-t*V),t)==[(-1,),(2,)])
    U=M([[0,-1,0],[1,0,0],[0,0,1]])
    B=(I(3)+U)/2
    ck('XZ008',B.T*B==(B.T+B)/2,B.det()!=0,B!=B.T,(B-I(3)).det()==0,B.eigenvals()=={1:1,(1+S.I)/2:1,(1-S.I)/2:1})
    for sign in [-1,1]:
     P=M([[1,0],[0,1],[sign,0]])
     ck('XZ009',P.T*(D(1,3,5)-3*I(3))*P==S.zeros(2))
    for a,b,c in product([-1,1],repeat=3):
     A=M([[0,a,b],[a,0,c],[b,c,0]]); G=D(1,a,b);
     ck('XZ010',(G*A*G)[1,2]==a*b*c,max(A.eigenvals())==(2 if a*b*c==1 else 1))
    ck('XZ011',(D(-2,1,4)+D(-1,2,5)).eigenvals()=={-3:1,3:1,9:1})
    A=M([[1,1,1],[1,1,-1],[1,-1,1]])
    ck('PD008',A.det()==-4,*[A.extract(J,J).det()==0 for J in [(0,1),(0,2),(1,2)]])
    A=D(1,-1);B=M([[0,1],[0,1]])
    s=S.symbols('s')
    ck('PD009',((s*I(2)-A-t*B).det()-(s-1)*(s+1-t)).expand()==0,(A+2*B-I(2)).rank()==1,A*B!=B*A)
    P=D(-1,1,1);L=D(2,2,5);Q=M([[0,1,0],[0,0,1],[1,0,0]])
    S0=P*Q.T;S1=P*D(-1,1,1)*Q.T
    ck('PD010',S0.det()==-1,S1.det()==1,S1.T*L*S1==S0.T*L*S0)
    A=M([[1,S.Rational(4,5),S.Rational(4,5)],[S.Rational(4,5),1,0],[S.Rational(4,5),0,1]])
    x=v([1,-S.Rational(4,5),-S.Rational(4,5)])
    ck('PD011',(x.T*A*x)[0]==-S.Rational(7,25),*[A.extract(J,J).is_positive_definite for J in [(0,1),(0,2),(1,2)]])
    A=M([[4,2,-1],[2,0,2],[-1,2,0]]);X=M([[4,0,0],[0,1,1],[0,1,1]])
    ck('JS008',sum(z*z for z in A-X)==14,X.is_positive_semidefinite,X.eigenvals()=={4:1,2:1,0:1})
    pts=[v(p) for p in [[-1,0],[1,0],[1,2]]];p=sum(pts,S.zeros(2,1))/3
    C=sum(((q-p)*(q-p).T for q in pts),S.zeros(2));n=v([1,-1])/S.sqrt(2)
    ck('JS009',C*n==S.Rational(4,3)*n,p==v([S.Rational(1,3),S.Rational(2,3)]),sum((n.dot(q-p))**2 for q in pts)==S.Rational(4,3))
    for i,j in product([-1,1],repeat=2):
     b=i*S.sqrt(S.Rational(10,3)); c=j*S.sqrt(S.Rational(8,3));A=M([[-1,0,b],[0,2,c],[b,c,2]])
     ck('JS010',S.expand((s*I(3)-A).det()-(s+2)*(s-1)*(s-4))==0)
    G=M([[1,one],[one,1]]);K=[]
    for a,b,c,d in product(range(-1,2),repeat=4):
     V=M([[a,b],[c,d]])
     if V.T*G*V==G:K.append(V)
    ck('JS011',len(K)==12,sum(k.det()==1 for k in K)==6,len({tuple(k[:,0]) for k in K})==6)
    for n in range(2,6):
     for x in product([0,1],repeat=n):
      if any(x):ck('ZM008',S.Rational(S.factorial(n)*x[0],sum(x)).is_integer)
    A=M([[2,1],[1,3]]);B=M([[3,-1],[-1,2]]);C=(A.inv()+B.inv()).inv()
    for x0 in product(range(-2,3),repeat=2):
     x=v(x0);u=A.inv()*C*x;w=B.inv()*C*x
     ck('ZM009',u+w==x,A*u==B*w,(x.T*C*x)[0]==(u.T*A*u+w.T*B*w)[0])
    for p,m,z in product((0,1,3),(0,1,2),range(3)):
     A=D(*[2]*p,*[-2]*m,*[0]*z);B=S.zeros(p+m+z)
     for i in range(min(p,m)):B[i,p+i]=B[p+i,i]=1
     for i in range(z):B[p+m+i,p+m+i]=1
     ck('ZM010',A*B+B*A==S.zeros(A.rows),B.rank()==2*min(p,m)+z)
    for n in range(2,7):
     A=S.zeros(n)
     for i in range(n-1):A[i,i+1]=3
     ck('ZM011',sum(z*z for z in A)==9*(n-1),*[sum(A[i,j]**2-A[j,i]**2 for i in range(k) for j in range(n))==9 for k in range(1,n)])
    return sum(done.values())


def round3_chapter_6():
    import sympy as s
    x,y,z,t=s.symbols('x y z t')
    R=s.Rational
    n=0
    def ck(v):
     nonlocal n
     assert v
     n+=1
    mon=[x**i*y**j for i in range(5) for j in range(5-i)]
    M=s.Matrix([[s.expand(m.subs({x:coords[0],y:coords[1]}, simultaneous=True)).coeff(t,k) for m in mon] for coords in [(t,0),(0,t),(t,t)] for k in range(5)])
    ck(M.rank()==12)
    for h in [1,x,y]:
     for coords in [(t,0),(0,t),(t,t)]: ck((x*y*(y-x)*h).subs({x:coords[0],y:coords[1]},simultaneous=True)==0)
    B=s.Matrix([[1,1],[-1,1],[0,-2]])
    L=s.Matrix([[0,1,0],[0,0,1],[1,0,0]])
    C=s.Matrix([[-R(1,2),R(3,2)],[-R(1,2),-R(1,2)]])
    ck(L*B==B*C);ck(C.det()==1);ck(B*s.Matrix([2,1])==s.Matrix([3,-1,-2]))
    unknown=s.symbols('u:16')
    A,B1,C1,D=[s.Matrix(2,2,unknown[4*i:4*i+4]) for i in range(4)]
    eq=[v for t0 in [-1,0,1] for v in (C1+t0*(D-A)-t0**2*B1)]
    ck(s.linear_eq_to_matrix(eq,unknown)[0].rank()==12)
    for q in range(1,12):
     u=R(q,12); a=(3*u-1)/(6*u);b=1/(6*u*(1-u));c=(2-3*u)/(6*(1-u))
     ck(a+b+c==1);ck(b*u+c==R(1,2));ck(b*u*u+c==R(1,3));ck((min(a,b,c)>=0)==(R(1,3)<=u<=R(2,3)))
    for u,v in [(0,0),(1,0),(0,-3),(4,9)]:
     ck(R(1,4)*(u*u+v*v)+3*R(1,4)*(u*u+v*v)==u*u+v*v)
    Lp=lambda p:s.expand((1-x*x)*s.diff(p,x)+4*x*p)
    ck(Lp(x+x**3)==1+6*x*x+x**4);ck(Lp((1-x*x)**2)==0)
    Lmat=s.Matrix([[Lp(x**k).coeff(x,j) for k in range(5)] for j in range(5)]);ck(Lmat.rank()==4)
    E=s.eye(6);S=E[:,[1,2,3,0,5,4]];D=s.diag(1,1,2,2,3,3);C=S*D-D*S
    ck(C.nullspace()==[E[:,j] for j in [0,2,4,5]])
    ck(C.col_join(C*S).nullspace()==[E[:,j] for j in [4,5]])
    u,vv,w,a,b,c,ss=s.symbols('u v w a b c ss')
    Tp=u*(a*x*x+b*x+c)+vv*x+w; q=(a-1)*x*x+b*x+c
    ck(s.expand(Tp-(u*x*x+vv*x+w)-u*q)==0)
    ck(s.expand(Tp.subs({u:1,vv:-2*ss,w:ss**2,x:ss})-q.subs(x,ss))==0)
    for j,r,h in [(0,0,3),(0,2,0),(2,0,0),(1,2,1),(2,1,2)]:
     I=s.eye(j+2*r+h)
     U=I[:,:j+r]; W=I[:,:j].row_join(I[:,j+r:j+2*r]); K=(I[:,j:j+r]+I[:,j+r:j+2*r]).row_join(I[:,j+2*r:])
     ck(U.row_join(K).rank()==I.rows);ck(W.row_join(K).rank()==I.rows)
    return n


if __name__=='__main__':
    data();round2_baseline_revisions();round2_new();round3_choice_contents();round3_revised()
    print(f'{sum(count.values())} 个独立符号/整数复算与选项断言，涉及 {len(count)} 个题号。未列题目以逐题审校表为准。')
    print('第三批分章另行复算断言：' + '、'.join(str(v) for v in [round3_chapter_1(), round3_chapter_2(), round3_chapter_3(), round3_chapter_4(), round3_chapter_5(), round3_chapter_6()]))
