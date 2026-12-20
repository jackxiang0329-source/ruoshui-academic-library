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
        '1-XZ004': '5fd67ab24d929670c060',
        '1-XZ005': '5b32f7382b4bdcafc96b',
        '1-XZ006': '8efc69ccf44c67e88ce3',
        '1-XZ007': '36acd46fb9b153704d77',
        '1-XZ008': 'e45dfc99e5b096e9f248',
        '1-XZ009': '95f73d3c0bc61204e59f',
        '1-XZ010': 'fa7fcdede704dc7e233d',
        '1-XZ011': '4f5d1010d013b6273719',
        '1-XZ012': '82d5ec012e664064d932',
        '1-XZ013': '4a8737f6a8e564b86755',
        '1-XZ014': '95cb6f13ae6d66731786',
        '1-XZ015': '2cc6e5c0460101b69bcf',
        '1-XZ016': 'b71be43b02045b8b4173',
        '2-XZ001': 'c5db885323852b4a73b9',
        '2-XZ002': '0b8540d82d034f65ea7f',
        '2-XZ003': 'edb77c9cbfb6fffe0410',
        '2-XZ004': 'b8cd62f0a3f5e60f95c7',
        '2-XZ005': '861bd7b928878a591281',
        '2-XZ006': '20f1f9a9ca5fa3945be7',
        '2-XZ007': '077d565b5754ea842801',
        '2-XZ008': 'c59672abfe48e7cf7308',
        '2-XZ009': '784b82577a1e27213777',
        '2-XZ010': '64fd43aab2190571ba29',
        '2-XZ011': 'dd01c5729e340351e2c8',
        '2-XZ012': '2793b8667e08700e8cea',
        '2-XZ013': '7bd805162fcde1f92ebe',
        '2-XZ014': 'aec84eb670d9236cc23b',
        '2-XZ015': 'e13152a0ad4fdbd9ff46',
        '2-XZ016': '7129fcaaeaa0765f95a6',
        '2-XZ017': 'c3fd0f9f1e5bf2391fb7',
        '3-XZ001': 'e3546c390c073814e7b7',
        '3-XZ002': '0117e9f26dc00513d633',
        '3-XZ003': '41bc251f746bc0830148',
        '3-XZ004': '2e9a26a541623dda1446',
        '3-XZ005': '94fc5cc17ac51f67ec6b',
        '3-XZ006': '3c84a444e8f04834a3b9',
        '3-XZ007': '8e0e25af191614c97e3a',
        '3-XZ008': '068b21762a0c5c7955d6',
        '3-XZ009': '9bd2d7b04cefa9be64a0',
        '3-XZ010': 'e724b317e0a6f8408503',
        '3-XZ011': 'c54b468ed9aaaf341bfb',
        '3-XZ012': 'fcaa8f505875e2791976',
        '3-XZ013': 'a0eb11b9df410878b61f',
        '3-XZ014': '44da44efd61f897370f6',
        '3-XZ015': '6ef504829d697f8d8148',
        '3-XZ016': 'ddad99b072265ac584ed',
        '3-XZ017': 'e45cf30b9a1c44229982',
        '3-XZ018': '72bc3c1b3553a71d525d',
        '3-XZ019': '435cfe8abb880571dcb8',
        '4-XZ001': 'f9f01f5beed52e171f40',
        '4-XZ002': 'ef31a316b11fce229caa',
        '4-XZ003': '84f31cbe406f25a5377d',
        '4-XZ004': 'a7ab3eab19bd93e48a0a',
        '4-XZ005': '592392639e4fb01781d3',
        '4-XZ006': 'a799d17e42b8a17f3091',
        '4-XZ007': '4a5b06b0ed4b54b09e99',
        '4-XZ008': '11047ff79b30ff58d689',
        '4-XZ009': '583d9843f4cce63b6c19',
        '4-XZ010': 'ede6eacfa02db85a4d9a',
        '4-XZ011': '1ab7338a9948250f1929',
        '4-XZ012': '077f0539962fc7f168aa',
        '4-XZ013': 'aa6b6f5a77b80d4506b9',
        '4-XZ014': '5541149356bd4e798f8f',
        '4-XZ015': '9523358742c72e1deb24',
        '4-XZ016': '28a6022cc52f770482fa',
        '5-XZ001': 'ca54e2118d4d8f210d4c',
        '5-XZ002': '9f7243e3549578d40d50',
        '5-XZ003': '97fd95f7d9a7d40dcc4a',
        '5-XZ004': '2428faed8ea1c1bbc5e5',
        '5-XZ005': '7d43bb73d56840ed988c',
        '5-XZ006': '55ff652bcf71f9243470',
        '5-XZ007': '3eadff0a0bd5bdd4f7b2',
        '5-XZ008': '080c6d2334a3857658c6',
        '5-XZ009': 'e5aadbf418c9b91da8f4',
        '5-XZ010': '634cb522789763540180',
        '5-XZ011': '68fb7ddcc0a8fe1583af',
        '5-XZ012': '2c938e338578d9d446f2',
        '5-XZ013': '60865051e7fc419daf3a',
        '5-XZ014': '0ba47a9bec090e2aa3ba',
        '5-XZ015': 'e6610155c030138409c5',
        '5-XZ016': 'f49bf1dd338cef8316a5',
        '5-XZ017': '81d3cf235774c922f652',
        '5-XZ018': '85789b75210fb564a9f5',
        '5-XZ019': '7c3478af79e7212d7a2a',
        '5-XZ020': 'f0fbdd1d93371ce62316',
        '5-XZ021': '9c572fb5bce0c74b29a6',
        '5-XZ022': 'baaacedfdae7d2c4526c',
        '6-XZ001': '3714777d368440407429',
        '6-XZ002': '1e0e373d46fab0133b71',
        '6-XZ003': 'acb7d97dc1e617f2be32',
        '6-XZ004': '96549a9a5f5d45aefc54',
        '6-XZ005': 'a59e57f2b95d1999d0d3',
        '6-XZ006': '8c90d54d1ab8b30fcc6c',
        '6-XZ007': 'ede6eacfa02db85a4d9a',
        '6-XZ008': '228e1cdc39efd5b5e062',
        '6-XZ009': 'a06b545b6a944727a2f2',
        '6-XZ010': '16d729e577bf5aac0e51',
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


def round4_revised():
    M=S.Matrix
    q=S.Rational
    a=M([[0,0,-2,0],[q(3,5),q(4,5),0,0],[0,0,0,2],[-q(4,5),q(3,5),0,0]])
    d,e=S.diag(1,1,4,4),S.diag(4,1,4,1)
    for z in (a,*[M([[0,0,0,2*s],[0,1,0,0],[0,0,2,0],[-s,0,0,0]]) for s in (-1,1)]):
        eq('2-PD011',z.T*z,d)
        eq('2-PD011',z*z.T,e)
        eq('2-PD011',z.det(),4)
        if z!=a:
            eq('2-PD011',S.trace(z),3)
    hit('2-PD011',a[1,0]*a[1,1]!=0)
    for t in [q(k,9) for k in range(82)]+[q(2,3),S.Integer(6)]:
        eps=q(2,3) if t<=q(2,3) else (t+2)/4 if t<=6 else t/3
        u=max(t-eps,0);v=max(2-eps,0)
        eq('3-TK010',u+v,2*eps)
        x,y=(u+v)/2,(u-v)/2
        eq('3-TK010',max(abs(x),abs(y),abs(x+y-t),abs(x-y-2)),eps)
        b=eps-q(1,90)
        hit('3-TK010',max(t-b,0)+max(2-b,0)>2*b)
    x=S.symbols('x', real=True)
    knots=range(4)
    ell=[S.prod((x-j)/S.Integer(i-j) for j in knots if j!=i) for i in knots]
    R=M([[p.subs(x,i) for p in ell] for i in knots])
    eq('6-PD010',R,S.eye(4))
    e=M([[p.subs(x,4) for p in ell]])
    hit('6-PD010',all(z!=0 for z in e))
    hit('6-PD010',S.diag(2,1,1,1)!=S.eye(4) and e*S.diag(2,1,1,1)!=e)
    for c in (-3,0,2):
        eq('6-PD010',e*(c*S.eye(4)),c*e)
    U=M([[1,0],[0,1],[-1,-2]])
    p=M([0,0,5])
    z=-(U.T*U).inv()*U.T*p
    y=p+U*z
    eq('3-ZM015',U.T*y,S.zeros(2,1))
    for k in (-2,-1,0,1,3):
        u=U*M([k,2-k])
        eq('3-ZM015',(y+u).dot(y+u),y.dot(y)+u.dot(u))
    A=M([[1,2],[0,0]])
    for knots in ((),(0,),(-2,0,3)):
        for k in range(-4,5):
            g=S.prod(k-l for l in knots)
            b=M([g,g])
            hit('3-ZM018',(A.rank()==A.row_join(b).rank())==(k in knots))
    A=M([[1,0,0],[0,0,0],[0,0,0]])
    B=M([[2,3,4],[1,0,0],[2,0,0]])
    C=M([[7,1,0],[5,2,0],[4,3,0]])
    r=A.rank();b=A.row_join(B).rank()-r;c=A.col_join(C).rank()-r
    eq('3-ZM017',b,1);eq('3-ZM017',c,1)
    for t in range(3):
        X=C[:,0]*B[0,:]+S.diag(0,int(t>=1),int(t>=2))
        eq('3-ZM017',A.row_join(B).col_join(C.row_join(X)).rank(),r+b+c+t)


def round4_chapter_1():
    _assertions4 = 0

    def _check4(value, key):
        nonlocal _assertions4
        assert bool(value), key
        _assertions4 += 1
    import sympy as s
    from itertools import permutations, product, combinations, combinations_with_replacement
    from collections import Counter
    from math import gcd, prod
    M = s.Matrix
    E = s.eye
    C = Counter()

    def ck(k, v):
        _check4(v, k)
        C['1-' + k] += 1
    p = list(permutations(range(7)))
    ck('TK012', sum((all((abs(i - j) <= 1 for i, j in enumerate(q))) for q in p)) == 21)
    for a, b, c in [(1, 3, -6), (-1, 2, 9), (0, 1, 3), (1, 1, 1)]:
        L = M(3, 3, lambda i, j: a + b * 2 ** (i + j) + c * 4 ** (i + j))
        ck('TK013', L.det() == 36 * a * b * c)
    t = s.symbols('t')
    D = M([[1, -1, 1, -1], [1, 0, 0, 0], [1, 2, 4, 8], [0, 1, 2 * t, 3 * t * t]])
    ck('TK014', s.expand(D.det() - 6 * (3 * t * t - 2 * t - 2)) == 0)
    Q = M([[1, s.Rational(3, 5)], [0, s.Rational(4, 5)]])
    for u in (M([[1, 3], [2, 4]]), M([[5, 1], [-1, 2]]), M([[3, 2], [4, 3]])):
        ck('TK015', (Q.T * Q * u).det() == s.Rational(4, 5) * (Q * u).det())
    g = 0
    for q in combinations(range(-3, 7), 5):
        d = prod((b - a for a, b in combinations(q, 2)))
        g = gcd(g, d)
        ck('TK016', d % 288 == 0)
    ck('TK016', g == 288)
    for n in range(3, 10):
        for m in range(3, n + 1):
            edges = [(i, (i + 1) % m) for i in range(m)] + [(i - 1, i) for i in range(m, n)]
            A = M(n, n, lambda i, j: int(i in edges[j]))
            ck('XZ012', abs(A.det()) == 2 * (m % 2))
    D = M([[1, t, 1, 0], [0, 1, t, 1], [1, 1, t, 0], [0, 1, 1, t]])
    ck('XZ013', s.factor(D.det()) == (t - 1) ** 2 * (t + 2))
    for n in (2, 3):
        ps = list(permutations(range(n)))
        masks = list(range(n * n))
        for holes in combinations(masks, n):
            zero = all((any((n * i + j in holes for i, j in enumerate(q))) for q in ps))
            line = len({a // n for a in holes}) == 1 or len({a % n for a in holes}) == 1
            ck('XZ014', zero == line)
    a = M([1, 0])
    b = M([0, 2])
    c = -3 * a / 2 - 5 * b / 2
    S = M([[1, 0], [1, s.Rational(1, 2)]])
    ck('XZ015', a.row_join(b).det() == 2 and b.row_join(c).det() == 3 and (c.row_join(a).det() == 5) and ((S * c)[1] == -4))
    nodes = [0, 1, 2, 4]
    w = [s.prod((s.Rational(3 - y, x - y) for y in nodes if y != x)) for x in nodes]
    ck('XZ016', w == [s.Rational(1, 4), -1, s.Rational(3, 2), s.Rational(1, 4)] and abs(w[2]) > max((abs(w[i]) for i in (0, 1, 3))))
    for a, b, c in product(range(-2, 3), repeat=3):
        if gcd(gcd(a, b), c) != 1:
            continue
        if a == b == 0:
            A = M([[a, b, c], [1, 0, 0], [0, c, 0]])
        else:
            X, Y, d = s.gcdex(a, b)
            U, V, h = s.gcdex(d, c)
            F = M([[X, -b / d, 0], [Y, a / d, 0], [0, 0, 1]])
            R = M([[U, 0, -c], [0, 1, 0], [V, 0, d]])
            A = (F * R).inv()
            ck('PD012', A[0, :] == M([[a, b, c]]))
        ck('PD012', A.det() == 1 and all((v.is_integer for v in A)))
    A = M([[0, 1, 1], [1, 0, 1], [1, 1, 2]])
    ck('PD013', A.det() == 0 and all((abs(A.minor_submatrix(i, j).det()) == 1 for i, j in product(range(3), repeat=2))))
    A = M([[2, 1, 3], [4, -1, 2], [0, 5, 6]])

    def border(A):
        return A.row_join(s.ones(3, 1)).col_join(M([[1, 1, 1, 0]]))
    for u, v in [(M([1, 2, 3]), M([4, 1, -2])), (M([-1, 0, 1]), M([0, 1, 0]))]:
        ck('PD014', border(A).det() == border(A + u * s.ones(1, 3) + s.ones(3, 1) * v.T).det())
    for (i, j), (k, l) in combinations([(i, j) for i, j in product(range(4), repeat=2) if i != j], 2):
        B = E(4)
        B[i, j] = 2
        B[k, l] = 3
        ck('PD015', B.det() == (1 - 6 if (i, j) == (l, k) else 1))
    A = M([[1, 2], [3, 1]])
    B = M([[2, -1], [1, 5]])
    corner = lambda i, j: M.hstack((A, B)[i][:, 0], (A, B)[j][:, 1]).det()
    for u, v in product([s.Rational(1, 5), s.Rational(1, 2), s.Rational(4, 5)], repeat=2):
        a = M.hstack((1 - u) * A[:, 0] + u * B[:, 0], (1 - v) * A[:, 1] + v * B[:, 1])
        ck('PD016', a.det() == sum((corner(i, j) * (u if i else 1 - u) * (v if j else 1 - v) for i, j in product(range(2), repeat=2))))
    for u, v, w in [(s.Rational(1, 3),) * 3, (-1, 1, 1), (1, -1, 1), (1, 1, -1)]:
        ck('JS012', abs(1 - v - w) == abs(v) == abs(w))
    A = M([[1, 0], [0, 2], [1, 1], [t, 1]])
    ck('JS013', s.expand(sum((A[[i, j], :].det() ** 2 for i, j in combinations(range(4), 2))) - (5 * t * t - 2 * t + 11)) == 0)
    for r in combinations_with_replacement(range(5), 4):
        A = M(4, 4, lambda i, j: int(int(j) + 1 <= r[int(i)]))
        ck('JS014', A.det() == int(r == (1, 2, 3, 4)))
    t, s0, r = s.symbols('t s r')
    AA = M([[1, 0, r], [t, 1, r * t], [0, s0, 1]])
    AB = M([[1, 0, r], [t, 1, 0], [0, s0, 1]])
    ck('JS015', AA.det() == 1 and s.expand(AB.det() - 1 - t * s0 * r) == 0)
    ck('JS015', s.expand(2 - (r ** 3 - 3 * r) - (2 - r) * (r + 1) ** 2) == 0 and s.expand(2 + (r ** 3 - 3 * r) - (2 + r) * (r - 1) ** 2) == 0)
    A = M([[s.Rational(1, 2), 0, 0], [0, s.Rational(2, 3), 0], [-1, -1, -s.Rational(1, 4)]])
    ck('JS016', A.det() == -s.Rational(1, 12) and 2 * -1 + s.Rational(3, 2) * 2 == 1)
    for sig in product((-1, 1), repeat=4):
        p, q, r, t = sig
        d = [p * t, -q * r]
        mixed = d[0] != d[1]
        for perm in [(0, 1), (1, 0)]:
            A = M(2, 2, lambda i, j: sig[2 * i + j] * (4 if j == perm[i] else 1))
            ck('ZM012', s.sign(A.det()) == d[perm[0]])
        ck('ZM012', (M(2, 2, sig).det() == 0) == mixed)
    a, b = s.symbols('a b')
    for n in (1, 2, 3):
        B = s.diag(*[M([[a, -b], [b, a]])] * n)
        ck('ZM013', s.expand(B.det() - (a * a + b * b) ** n) == 0)
    for n in (3, 5, 7):
        A = M(n, n, lambda i, j: 0 if i == j else (2 * (i + j) + 1) * (1 if i < j else -1))
        ck('ZM014', A.det() == 0)
        for i in range(n):
            ck('ZM014', A.minor_submatrix(i, i).det() % 2 == 1)
    for xv, yv in [([0, 1, 3, 4], [0, 0, 4, 8]), ([0, 1, 3, 4], [0, 1, 3, 6])]:
        slopes = [s.Rational(yv[i + 1] - yv[i], xv[i + 1] - xv[i]) for i in range(3)]
        for i, j, k in combinations(range(4), 3):
            A = M([[1, xv[h], yv[h]] for h in (i, j, k)])
            ck('ZM015', A.det() >= 0 and (not slopes[0] < slopes[1] < slopes[2] or A.det() > 0))
    for P in [[(1, 0), (0, 1), (-1, 0), (0, -1)], [(0, 0), (1, 0), (0, 1), (2, 2)], [(0, 0), (1, 0), (0, 1), (0, 1)]]:
        H = M([[1, x, y, x * x + y * y] for x, y in P])
        D = M(4, 4, lambda i, j: sum(((P[i][k] - P[j][k]) ** 2 for k in range(2))))
        ck('ZM016', D.det() == -4 * H.det() ** 2)
    return _assertions4

def round4_chapter_2():
    _assertions4 = 0

    def _check4(value, key):
        nonlocal _assertions4
        assert bool(value), key
        _assertions4 += 1
    import sympy as s
    from itertools import permutations, product, combinations
    from fractions import Fraction as F
    from math import comb
    from collections import Counter
    M = s.Matrix
    I = s.eye
    J = s.ones
    D = s.diag
    Z = s.zeros
    C = Counter()

    def ck(k, *vals):
        for v in vals:
            _check4(bool(v), k)
            C['2-' + k] += 1
    A = M(8, 8, lambda i, j: int(i ^ j in (1, 2, 4)))
    B = J(8) - I(8) - A
    ck('TK012', (A ** 3).trace() == 0, (B ** 3).trace() == 48)
    P = M([[1, 1, 0], [0, 2, 1], [0, 0, 1]])
    T = P.copy()
    T[1, 1] = 1
    for m in range(1, 14):
        ck('TK013', (P ** m)[0, 2] == 2 ** m - m - 1, (T ** m)[0, 2] == comb(m, 2))
    t = s.symbols('t')
    X = M([[0, 1], [1, -1]])
    ck('TK014', X ** 2 + X == I(2), s.expand((I(2) + t * X).det()) == 1 - t - t * t)
    basis = M([[j ** k for j in (0, 1, -1, 2)] for k in range(4)])
    weights = basis.inv() * M([1, 3, 1, 2])
    p = sum((w * (1 + t * j) ** 3 for j, w in zip((0, 1, -1, 2), weights)))
    ck('TK015', p.subs(t, 1) == 15, p.subs(t, -1) == -7, s.factor(p - 1 - 2 * t ** 3) == 3 * t * (t + 3))
    v = M([F(1, 2), F(1, 4), F(1, 4)])
    initial = v.copy()
    for i, j in ((0, 1), (1, 2), (2, 0)):
        d = v[i] / 2
        v[i] -= d
        v[j] += d
    ck('TK016', v == initial)
    j = I(3)[::-1, :]
    A = M([[1, 3, 4], [2, 5, 2], [4, 3, 1]])
    ck('TK017', j * A * j == A, A * J(3, 1) == M([8, 9, 8]))
    A = M([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
    B = A ** 2 / 2
    x, y = s.symbols('x y')
    G = lambda t: I(3) + t * A + t * t * B
    ck('XZ012', (G(x) * G(y) - G(x + y)).applyfunc(s.expand) == Z(3))
    for v in (s.Integer(0), s.sqrt(3), -s.sqrt(3)):
        ck('XZ013', s.simplify(1 / (v + 1) + 1 / (v - 1) - v) == 0)
    for m, n in product(range(-4, 5), repeat=2):
        X = M([[m, n], [n, m]])
        ck('XZ014', X ** 2 == M([[m * m + n * n, 2 * m * n], [2 * m * n, m * m + n * n]]))
    Q = M([[1 / s.sqrt(2), s.Rational(1, 2), s.Rational(1, 2)], [-1 / s.sqrt(2), s.Rational(1, 2), s.Rational(1, 2)], [0, 1 / s.sqrt(2), -1 / s.sqrt(2)]])
    ck('XZ015', Q * Q.T == I(3))
    L = list(range(15))
    v = L[:]
    for k in range(1, 7):
        v = [v[5 * r + c] for c in range(5) for r in range(3)]
        ck('XZ016', (v == L) == (k == 6))
        if k == 3:
            ck('XZ016', sum((i == j for i, j in zip(v, L))) == 3)
    A = M([[0, 1], [0, 0]])
    B = A.T
    D0 = -A - B
    V = [A, B, D0]
    ck('XZ017', sum((a * b for i, a in enumerate(V) for j, b in enumerate(V) if i != j), Z(2)) == -sum((a * a for a in V), Z(2)))
    A = M([[0, 1], [0, 0]])
    B = D(0, 1)
    for k in range(1, 5):
        ck('PD012', A ** k * B - B * A ** k == k * A ** k, (A ** k).trace() == 0)
    B = M([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
    A = D(0, 1, 1)
    ck('PD013', (A * B) ** 2 == Z(3), (B * A) ** 2 != Z(3), (B * A) ** 3 == Z(3))
    Q = I(3) - s.Rational(2, 3) * J(3)
    ck('PD014', Q * Q.T == I(3), Q.det() == -1, min(Q.diagonal()) > 0)
    weights = [s.Matrix([k, l, 3 - k - l]) / 3 for k in range(4) for l in range(4 - k)]
    cube = list(map(M, product((0, 1), repeat=3)))
    for p in weights:
        for q in weights:
            d = p - q
            ck('PD015', max((d.dot(x) for x in cube)) == 1 - sum((min(a, b) for a, b in zip(p, q))))
    for a, b in product(weights, repeat=2):
        d = weights[0] - weights[-1]
        e = a - b
        ck('PD015', any((d.dot(x) == max((d.dot(y) for y in cube)) and e.dot(x) == max((e.dot(y) for y in cube)) for x in cube)) == all((i * j >= 0 for i, j in zip(d, e))))
    P = M([[1, 1], [0, 0]])
    Q = M([[1, 0], [1, 0]])
    T = I(2) - P - Q
    ck('PD016', P * P == P, Q * Q == Q, T.det() != 0, P * T == T * Q, T * Q * T.inv() == P)
    a = M([[1, 1, 0, 0], [1, 1, 0, 0], [0, 0, 1, 1], [0, 0, 1, 1]]) / 2
    b = M([[1, 0, 1, 0], [0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 0, 1]]) / 2
    ck('PD017', b * a == J(4) / 4, a != J(4) / 4, b != J(4) / 4)
    for a, b in ((s.Rational(1, 2), s.Rational(1, 4)), (s.Rational(1, 4), s.Rational(1, 2))):
        T = M([[a, 0, 0], [1 - a, b, 0], [0, 1 - b, 1]])
        ck('JS012', (T ** 2)[2, 0] == F(3, 8), (T ** 3)[2, 0] == F(21, 32))
    S = I(13)[:, :]
    S = M(13, 13, lambda i, j: int(i == j + 1))
    T = I(13)
    for j in (1, 2, 4, 8):
        T *= I(13) + S ** j
    ck('JS013', T == M(13, 13, lambda i, j: int(bool(i >= j))), T * (I(13) - S) == I(13))
    for i, j in product((-1, 1), repeat=2):
        a, b = (2 * i / s.sqrt(7), 3 * j / s.sqrt(7))
        T = M([[2, 0, a], [0, 3, b], [a, b, 1]])
        R = T.inv()[:2, :2] - D(s.Rational(1, 2), s.Rational(1, 3))
        ck('JS014', R.trace() == 1, R[0, 0] == R[1, 1], s.simplify(R[0, 1] - s.Rational(i * j, 2)) == 0)
    for i in (-1, 1):
        U = i * M([[1, 2], [1, 3]])
        ck('JS015', U.det() == 1, U * D(1, -1) * U.inv() == M([[5, -4], [6, -5]]), U * M([[0, 1], [1, 0]]) * U.inv() == M([[5, -3], [8, -5]]))
    v = M([-3, 2])
    W = J(2) + D(2, 3) + s.Rational(6, 5) * v * v.T
    ck('JS016', W == M([[69, -31], [-31, 44]]) / 5)
    vals = [(F(i, 5), 2 * (6 * F(i, 5) - 2) ** 2) for i in range(6)]
    ck('JS017', min(vals, key=lambda z: z[1])[0] == F(2, 5))
    A = M([[2, 1], [0, 1]])
    N = M([[0, 1], [0, 0]])
    B = A * N
    ck('ZM012', B * A.inv() * B == Z(2), s.simplify((A + t * B).inv() - (A.inv() - t * A.inv() * B * A.inv())) == Z(2))
    S = M([[1, 2], [2, -3]])
    for c in (1, 2, 5):
        U = (S + c * I(2)) / (2 * s.sqrt(c))
        V = (S - c * I(2)) / (2 * s.sqrt(c))
        ck('ZM013', s.simplify(U.T * U - V.T * V) == S, U.det() != 0 and V.det() != 0)
    for m in range(1, 5):
        n = 2 * m
        S = M(n, n, lambda i, j: int(i == j + 1))
        ck('ZM014', (I(n) + S ** m) * (I(n) - S ** m) == I(n), S ** m != Z(n))
    for r in (2, 4, 6):
        F0 = D(*[M([[0, -1], [1, 0]])] * (r // 2))
        P = D(I(r), -I(r))
        Q = Z(r).row_join(I(r)).col_join(I(r).row_join(Z(r)))
        C0 = Z(r).row_join(F0).col_join((-F0).row_join(Z(r)))
        ck('ZM015', P * C0 == -C0 * P, Q * C0 == -C0 * Q, C0 * C0 == I(2 * r))
    for x in [M([1, 0]), M([1, 2]), M([-2, 3])]:
        p = s.Rational(1, 3)
        a = I(2) * x
        b = D(1, -1) * x
        y = p * a + (1 - p) * b
        ck('ZM016', p * (a - y).dot(a - y) + (1 - p) * (b - y).dot(b - y) == x.dot(x) - y.dot(y))
    for n in range(2, 9):
        A = M(n, n, lambda i, j: int(j == i + 1))
        ck('ZM017', ((I(n) + A) ** (n - 1))[0, -1] == 1, ((I(n) + A) ** (n - 2))[0, -1] == 0)
    return _assertions4

def round4_chapter_3():
    _assertions4 = 0

    def _check4(value, key):
        nonlocal _assertions4
        assert bool(value), key
        _assertions4 += 1
    import sympy as S
    from itertools import product, combinations
    from collections import Counter
    from math import gcd
    M = S.Matrix
    Q = S.Rational
    C = Counter()

    def ck(k, v):
        _check4(v, k)
        C[k] += 1
    T = S.symbols('t', real=True)
    X, Y = S.symbols('x y', real=True)
    hits = []
    for u, v in combinations([0, 1, 3, 5], 2):
        p = Q(v - 2, v - u)
        if 0 < p < 1 and p * u * u + (1 - p) * v * v == 7:
            hits.append((u, v, p))
    ck('TK012', hits == [(1, 5, Q(3, 4))])
    ck('TK013', S.expand(13 + (T + 2) ** 2 + (T + 4) ** 2 - 15 - 2 * (T + 3) ** 2) == 0)
    for t in range(-3, 4):
        ck('TK014', M([[1, t, t * t], [1, -t, t * t], [1, 1, 1]]).rank() == (2 if abs(t) <= 1 else 3))
    sizes = []
    for ij in combinations(range(4), 2):
        r = [1]
        for j in range(4):
            r.append(r[-1] * (0 if j in ij else j + 2))
        sizes.append(sum((bool(v) for v in r)))
    ck('TK015', Counter(sizes) == {1: 3, 2: 2, 3: 1})
    for a in range(-3, 4):
        pts = {(1, a), (1, -a), (-1, a)}
        ck('TK016', len(pts) == (2 if a == 0 else 3) and all((i * i + j * j == 1 + a * a and (i - 1) * (j - a) == 0 for i, j in pts)))
    ck('TK017', S.expand(M([[1, X, 2], [0, 1, Y], [Y, 0, X]]).det() - X * (1 + Y ** 2) + 2 * Y) == 0)
    ck('TK018', sum((1 for a in product(range(2), repeat=8) if (B := M(2, 4, a)).rref()[0] == B and B.rank() == 2)) == 35)
    for a, b, c in product(range(-2, 3), repeat=3):
        ck('TK019', bool(b - a - c and a - b - c and (4 * a == 4 * b) and (b - a - c == a - b - c)) == bool(a == b and c))
    for c in range(-4, 5):
        b = -3 - 2 * c
        B = M([[0, 1, b], [-1, 0, c], [-b, -c, 0]])
        ck('XZ012', B * M([1, 2, 0]) == M([2, -1, 3]) and b + 2 * (c - 1) == -5 and (B * M([1, 0, 1]) == M([b, c - 1, -b])))
    B = M([[0, X, -X], [Y, 0, -Y], [-Y, -X, X + Y]])
    ck('XZ013', B * S.ones(3, 1) == S.zeros(3, 1) and S.ones(1, 3) * B == S.zeros(1, 3) and all((M([f]).jacobian([X, Y]).rank() < 2 for f in B)))
    for t in map(Q, [-4, -2, -1, 0, Q(1, 3), Q(1, 2), 1, 2, 3, 4]):
        yes = t not in [-1, 1] and all((min((a - t * b) / (1 - t * t), (b - t * a) / (1 - t * t)) > 0 for a, b in product([1, 2], [2, 3])))
        ck('XZ014', yes == (-1 < t < Q(1, 3) or t > 3))
    A = M([[1, 0, 1, 1], [0, 1, 1, -1], [1, 1, 2, 0]])
    for j in combinations(range(4), 2):
        for i in combinations(range(3), 2):
            ck('XZ015', A[:, j].rank() == A.extract(i, j).rank())
    v = M([1, -1, 1, -1, 1, -1])
    ck('XZ016', M([[1, 0, 0, 1, 0, 0], [0, 1, 0, -1, 0, 0], [1, 1, 0, 0, 1, 1], [1, 0, 1, 0, 0, 1]]) * v == M([0, 0, 0, 1]))
    ck('XZ017', M([[1, 0, 0], [0, 1, 0]]).rank() == 2)
    A = S.eye(3).row_join(M([1, -2, 3]))
    B = S.eye(3).col_join(S.zeros(1, 3))
    ck('XZ018', A * B == S.eye(3) and (S.eye(4) - B * A).rank() == 1)
    for t in range(-3, 4):
        A = S.eye(4).col_join(M([[1] * 4, [1, t, t * t, t ** 3]]))
        f = sum((A[list(j), :].det() == 0 for j in combinations(range(6), 4)))
        ck('XZ019', (f == 0) == (t not in [-1, 0, 1]) and (t != -1 or f == 2))
    for rows in product(range(2), repeat=6):
        A = M(3, 2, rows)
        D = A[1:, :] - S.ones(2, 1) * A[0, :]
        ck('PD012', D.rank() + 1 == A.row_join(S.ones(3, 1)).rank())
    A = M([[1, 0], [0, 0]])
    B = M([[0, 1], [0, 0]])
    ck('PD013', A.columnspace() == B.columnspace() and A.rref() != B.rref())
    J = M([[1, 0, 0], [0, 1, 0]])
    P = M([[1, 2], [0, 1]])
    R = M([[1, 2, 3], [0, 1, 1], [0, 0, 1]])
    A = P.inv() * J * R.inv()
    G = R * J.T * P
    ck('PD014', A * G * A == A and G * A * G == G)
    for u, v in combinations(product([-1, 1], repeat=2), 2):
        ck('PD015', M([u, v]).det() in {-2, 0, 2})
    ck('PD016', M([[1, 2]]) * M([1, 0]) == M([[1, 2]]) * M([0, Q(1, 2)]))
    ck('PD017', min((sum((x != y for y in (0, 0, 1, 1))) for x in (0, 1, 2))) == 2)
    v = M([1, -1, 0]) + T * M([-1, 1, 0]) + T * T * M([1, 0, 1])
    ck('PD018', S.simplify((M([[1, 1, -1]]) * v)[0]) == 0 and all((f.subs(T, 2) != 0 for f in v)))
    ck('PD019', B * A != A * B if B.cols == A.rows and A.cols == B.rows else M([[0, 1], [0, 0]]) * M([[0, 0], [0, 1]]) != S.zeros(2))
    for a, b in product(range(5), repeat=2):
        trials = {(Q(a, 2), 0), (0, Q(b, 2)), (Q(2 * a - b, 3), Q(2 * b - a, 3)), (0, 0)}
        ck('JS012', sum((1 for x, y in trials if min(x, y, 2 * x + y - a, x + 2 * y - b) >= 0 and x * (2 * x + y - a) == y * (x + 2 * y - b) == 0)) == 1)
    for x, y, z in [(20, 12, 15), (47, 0, 0), (0, 47, 0), (0, 0, 47)]:
        ck('JS013', y * z + z * x == 2 * x * y and x * z + x * y == 3 * y * z and (x + y + z == 47))
    for a, b, c in product(range(-2, 3), repeat=3):
        if b:
            r = Q(2 * a, b)
            d = Q(c - a, b)
            ck('JS014', (r * r == r and r * d == 0) == (a == 0 or (b == 2 * a and c == a)))
    for s in range(4, 13):
        q = min(s - 4, 12 - s)
        p = Q(12 - s - q, 2)
        ck('JS015', 0 <= p <= p + q <= 4 and 12 - 2 * p - q == s)
    p = T * (T + 1) * (2 * T + 1) / 6
    ck('JS016', S.expand(p.subs(T, T + 1) - p - (T + 1) ** 2) == 0 and p.subs(T, 4) - p.subs(T, 3) == 16)
    x, y, z = (-3 + 8 * T, -1 + 3 * T, 2 - 5 * T)
    ck('JS017', S.expand(2 * x + 3 * y + 5 * z) == 1 and S.expand(x - y + z) == 0 and (S.expand(x * x + y * y + z * z) == 98 * T * T - 74 * T + 14))
    hits = [(x, y, 4 - x - y) for x, y in product(range(-5, 7), repeat=2) if all(((t + 1) * x + (t - 1) * y == 2 * t or t * y + (t + 2) * (4 - x - y) == 3 * t + 2 for t in range(3)))]
    ck('JS018', hits == [(1, 1, 2), (1, 2, 1)])
    t = Q(5, 3)
    I = S.I
    A = M([[1, 1 + I, I], [I, 1, t + I]])
    ck('JS019', (A * M([Q(1, 2), Q(7, 6), Q(1, 2)]) - M([(1 + I) * t, 2 + I])).applyfunc(S.expand) == S.zeros(2, 1) and S.expand(A[:, :2].det()) == 2 - I)
    A = M([[1, 0, 1], [0, 1, 1]])
    ck('ZM012', A * M([1, 1, 1]) == A * M([0, 0, 2]))
    C0 = M([[1, 0], [0, 1], [1, 2]])
    A = C0 * M([[1, 2], [2, 0]]) * C0.T
    for j in combinations(range(3), 2):
        ck('ZM013', (A[:, j].rank() == 2) == (A.extract(j, j).det() != 0))
    for r, s in product(range(4), repeat=2):
        mk = lambda k: M(3, 4, lambda i, j: int(bool(i == j and i < k)))
        ck('ZM014', (mk(r) - mk(s)).rank() == abs(r - s))
    for a, b, c in product(range(-2, 3), repeat=3):
        if (a or b) and (c or a + b - c):
            ck('ZM016', any((M([[u, a - u], [c - u, b - c + u]]).det() != 0 for u in (0, 1))))
    for n in range(2, 9):
        A = M(n, n, lambda i, j: 1 if i == j else -int(bool(i < j)))
        ck('ZM019', list(A.inv()[:, -1]) == [2 ** (n - i - 2) for i in range(n - 1)] + [1])
    _check4(len(C) == 37, None)
    return _assertions4

def round4_chapter_4():
    _assertions4 = 0

    def _check4(value, key):
        nonlocal _assertions4
        assert bool(value), key
        _assertions4 += 1
    from itertools import combinations, product, permutations
    from collections import Counter
    import sympy as S
    M = S.Matrix
    R = S.Rational
    C = Counter()

    def ck(i, *values):
        for v in values:
            _check4(bool(v), i)
            C['4-' + i] += 1
    e = S.eye(6)
    edges = [(i, j) for i in range(3) for j in range(3, 6)] + [(0, 1), (3, 4)]
    for k in combinations(range(11), 2):
        cols = [e[:, i] + e[:, j] for h, (i, j) in enumerate(edges) if h not in k]
        ck('TK012', M.hstack(*cols).rank() == (5 if k == (9, 10) else 6))
    a, b, t = S.symbols('a b t', real=True)
    ck('TK013', set(S.solve([a * a + b * b - 1, (1 - a) ** 2 + (1 - b) ** 2 - 1], [a, b])) == {(0, 1), (1, 0)})
    u = e[:, [0, 1, 2]]
    v = e[:, [0, 3, 4]]
    for g, dim in [(e[:, 2] + e[:, 4], 5), (e[:, 5], 6)]:
        w = M.hstack(e[:, 1], e[:, 3], g)
        ck('TK014', M.hstack(u, v, w).rank() == dim, u.row_join(w).rank() == 5, v.row_join(w).rank() == 5, w.row_join(e[:, 0]).rank() == 4)
    a, b, c = (M([1, 2]), M([-1, 1]), M([2, -1]))
    ab = [(a, b), (b, c), (c, a)]
    ck('TK015', [(i + j).norm() ** 2 for i, j in ab] == [9, 1, 10], (a + b + c).dot(a + b + c) == 8, sum(((i - j).dot(i - j) for i, j in ab)) == 28)
    ck('TK016', M([[1, t], [t, 1]]).det() == 1 - t * t)
    for t0 in (-2, -1, 0, 1, 2):
        rr = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, t0, 1), (t0, 1, 1)]
        f = M([[x * x, y * y, z * z, 2 * x * y, 2 * x * z, 2 * y * z] for x, y, z in rr])
        ck('TK016', f.rank() == 6 - (abs(t0) == 1))
    allP = [M(3, 3, lambda i, j: int(j == p[i])) for p in permutations(range(3))]
    for tr in [0, 1, 2, 3]:
        feasible = [f for f in allP if f.trace() == tr]
        for a, b in combinations(allP, 2):
            i, j = (a.trace(), b.trace())
            if i != j and min(i, j) <= tr <= max(i, j):
                feasible.append((a * (j - tr) + b * (tr - i)) / (j - i))
        ck('XZ012', M.hstack(*[x.reshape(9, 1) for x in feasible]).rank() == {0: 2, 1: 4, 2: 4, 3: 1}[tr])
    for t0 in range(-5, 0):
        ds = M([2, 1, R(-6, t0)])
        F = M([[1, 1, 0], [1, -2, 1], [1, -2, t0]])
        ck('XZ013', (F * S.diag(*ds) * F.T).is_diagonal(), min(ds) > 0)
    for k in range(-3, 4):
        u, v = (S.eye(3)[:, :2], M([[1, 0], [0, 1], [0, k]]))
        products = [u[:, i].cross(v[:, j]) for i, j in product(range(2), repeat=2)]
        ck('XZ014', M.hstack(*products).rank() == (1 if k == 0 else 3))
    I = S.eye(3)
    a, b, c = [I[:, i] for i in range(3)]
    cols = [a, b, c, a + b, b + c, c + a]
    ways = [p for n in range(7) for p in combinations(range(6), n) if sum((cols[j] for j in p), S.zeros(3, 1)) == a + 2 * b + c]
    ck('XZ015', [p for p in ways if len(p) == min(map(len, ways))] == [(3, 4)])
    pool = list(product(range(-3, 4), repeat=2))
    for i, x in enumerate(pool):
        for y in pool[:i]:
            if all((abs(x[0] + k * x[1]) == abs(y[0] + k * y[1]) for k in (-1, 1, 3))):
                ck('XZ016', tuple((-a for a in x)) == y)
    for j, k in combinations((-1, 1, 3), 2):
        L = M([[1, j], [1, k]])
        x = L.inv() * M([1, 1])
        y = L.inv() * M([1, -1])
        ck('XZ016', x != y, x != -y)
    for a, b in product((-3, -1, 1, 3), repeat=2):
        v = M([2, -3])
        w = (abs(a) + abs(b)) * v
        for x in [M([0, 1]), M([2, -3]), M([3, 2])]:
            ck('PD012', abs(x.dot(a * v)) + abs(x.dot(b * v)) == abs(x.dot(w)))
    f = M([[3, 0, 0], [1, 2, 1], [2, 1, 0]])
    ck('PD013', f.det() != 0)
    for i in range(3):
        left = f[:, :i + 1]
        right = f[:, i:]
        ck('PD013', left.rank() + right.rank() - left.row_join(right).rank() == 1)
    for xs in [[-1, 0, 1], [1, 2, 5, 8], [-3, -1, 1, 4, 7]]:
        ck('PD014', M([[(a - b) ** 2 for b in xs] for a in xs]).rank() == 3)
    u = M([1, 0])
    p = M([0, 0])
    q = M([0, 1])
    ck('PD015', u.row_join(q - p).rank() == 2, u.row_join(q - q).rank() == 1)
    for n in range(2, 9):
        U = M(n, n // 2, lambda i, j: int(i // 2 == j))
        ck('PD016', U.rank() == n // 2)
        for c in product((-1, 0, 1), repeat=n // 2):
            ck('PD016', sum((int(x != 0) for x in U * M(c))) % 2 == 0)
    vals = [(1, 5), (2, 2), (0, 4), (-1, 3)]
    candidates = set()
    for signs in product((0, 1), repeat=4):
        a = tuple((v[s] for v, s in zip(vals, signs)))
        b = tuple((v[1 - s] for v, s in zip(vals, signs)))
        if a[0] == 1 and [sorted((a[i] + a[i + 1], b[i] + b[i + 1])) for i in range(3)] == [[3, 7], [2, 6], [-1, 7]]:
            candidates.add((a, b))
    ck('JS012', len(candidates) == 2)
    for l in range(-5, 6):
        ck('JS012', len({tuple(sorted((l * a[0] + a[2], l * b[0] + b[2]))) for a, b in candidates}) == (1 if l == 0 else 2))
    X = S.eye(3).row_join(M([R(1, 2), R(1, 2), -1]))
    good = []
    for p in permutations(range(4)):
        y = X[:, p]
        g = y[:, :3]
        valid = g.det() != 0 and g * X == y
        ck('JS013', valid == (set(p[:2]) == {0, 1}))
        if valid:
            good.append(p)
    ck('JS013', len(good) == 4)
    w = (1, 2, -3, -1)
    records = Counter()
    for signs in product((-1, 0, 1), repeat=4):
        zz = [a * b for a, b in zip(w, signs)]
        kp = sum((a > 0 for a in zz))
        kn = sum((a < 0 for a in zz))
        if kp * kn or kp + kn == 0:
            ys = [R(1, kp * wi) if z > 0 else -R(1, kn * wi) if z < 0 else 0 for wi, z in zip(w, zz)]
            ck('JS014', sum((wi * yi for wi, yi in zip(w, ys))) == 0, tuple(map(S.sign, ys)) == signs)
            records[kp + kn] += 1
    ck('JS014', [records[i] for i in range(5)] == [1, 0, 12, 24, 14])
    pairs = list(combinations(range(4), 2))
    ck('JS015', sum((len({(i in a, i in b) for i in range(4)}) == 4 for a, b in product(pairs, repeat=2))) == 24)
    for a, b in product(range(-2, 3), repeat=2):
        c = -2 * a - b
        u = M([[a, b, c, a], [c, a, a, b], [b, a, a, c], [a, c, b, a]])
        ck('JS016', u == u.T[:, ::-1], u * S.ones(4, 1) == S.zeros(4, 1))
        for t0 in (-1, R(1, 2), 1):
            q = (1 - t0) * b + t0 * c
            ck('JS016', q == -a if 2 * t0 == 1 else (q + 2 * t0 * a) / (1 - 2 * t0) == b)
    u = M([[1, 0, 2, 1], [0, 1, 1, -3]])
    w = M([[R(3, 5), R(-4, 5)], [R(4, 5), R(3, 5)], [0, 0]]) * u
    ck('ZM012', u.T * u == w.T * w, u.nullspace() == w.nullspace())
    f = M([[1, 2], [0, 1], [1, 3], [2, 4]])
    for x in map(M, product((-1, 0, 1), repeat=4)):
        actual = f.row_join(x).rank() == 2
        for j in (2, 3):
            pass
        local = all((f[[0, 1, j], :].row_join(x[[0, 1, j], :]).rank() == 2 for j in (2, 3)))
        ck('ZM013', local == actual)
    grid = list(product(range(3), range(2)))

    def det(p, q, z):
        return (q[0] - p[0]) * (z[1] - p[1]) - (q[1] - p[1]) * (z[0] - p[0])
    for k in range(3, 7):
        for pts in combinations(grid, k):
            if any((det(*v) for v in combinations(pts, 3))):
                ck('ZM014', any((sum((det(a, b, x) == 0 for x in pts)) == 2 for a, b in combinations(pts, 2))))
    for r, s in product(range(1, 4), repeat=2):
        a = [M([int(x == i) for x, y in product(range(r), range(s))]) for i in range(r)]
        b = [M([int(y == j) for x, y in product(range(r), range(s))]) for j in range(s)]
        ck('ZM015', M.hstack(*[x.multiply_elementwise(y) for x, y in product(a, b)]).rank() == r * s)
    A = M([[1, 0], [2, 1], [0, 3]])
    B = M([[1, 0, 2], [2, 3, 4]])
    for S0 in [M([[2, -1], [1, 3]]), M([[0, 1], [-1, 0]])]:
        C0 = A * S0
        D = S0.inv() * B
        ck('ZM016', C0 * D == A * B, A.gauss_jordan_solve(C0)[0] == S0)
    ck('ZM016', S.diag(1, 0).rank() != S.eye(2).rank())
    return _assertions4

def round4_chapter_5a():
    _assertions4 = 0

    def _check4(value, key):
        nonlocal _assertions4
        assert bool(value), key
        _assertions4 += 1

    def round4_5a_checks():
        import sympy as S
        from itertools import product
        from collections import Counter
        M = S.Matrix
        D = S.diag
        I = S.eye
        R = S.Rational
        ck = Counter()

        def test(i, *values):
            for z in values:
                _check4(bool(z), (i, z))
                ck['5-' + i] += 1
        x, t, s = S.symbols('x t s', real=True)
        den = (x + 1) * (x - 2) * (x - 5)
        F = x * (x - 3) / den
        test('TK012', S.limit((x - 2) * F, x, 2) == R(2, 9), sum((S.limit((x - j) * F, x, j) for j in (-1, 2, 5))) == 1)
        A = M([[0, 1, 0], [0, 0, 1], [t, 3, 0]])
        test('TK013', S.expand((x * I(3) - A).det() - x ** 3 + 3 * x + t) == 0)
        for v in (-2, 2):
            b = A.subs(t, v)
            test('TK013', not b.is_diagonalizable(), len(b.eigenvals()) == 2)
        test('TK013', A.subs(t, 0).is_diagonalizable())
        mats = set()
        for i, j in product(range(4), repeat=2):
            if i == j:
                continue
            b = S.zeros(4)
            b[i, i] = 1
            b[j, j] = -1
            mats.add(tuple(b))
            b = S.zeros(4)
            b[i, j] = b[j, i] = 1 if i < j else -1
            mats.add(tuple(b))
        test('TK014', len(mats) == 24)
        for z in mats:
            b = M(4, 4, z)
            test('TK014', b.trace() == 0, (b * b).trace() == 2, b.eigenvals() == {1: 1, -1: 1, 0: 2})
        a = M([[0, -4], [1, 0]])
        for p, q in [(0, 2), (0, -2), (1, 0), (-1, 0), (R(3, 5), R(8, 5))]:
            b = M([[-4 * p, q], [q, p]])
            test('TK015', a * b == b * a.T, b.det() == -4, abs(b.trace()) <= 3)
        u = M([-1, 1, 1])
        a = 2 * I(3) - 2 * u * u.T
        test('TK016', (a - 2 * I(3))[:, 0] == M([-2, 2, 2]), a[1, 2] == -2, a.eigenvals() == {2: 2, -4: 1})
        for y in (-1, 1):
            u = M([0, 1, y]) / S.sqrt(2)
            a = 2 * I(3) - 6 * u * u.T
            test('TK016', a[1, 2] == -3 * y)
        r = (3 + S.sqrt(13)) / 2
        test('TK017', S.simplify(r - r ** (-1)) == 3, S.simplify((r - r ** (-1)) ** 2 + (r ** (-1) - r) ** 2) == 18)
        a = M([[1, 2], [2, 3]])
        b = M([[3, 2], [2, 1]])
        test('XZ012', (a * a).trace() == (b * b).trace(), S.simplify(((1 - t) * a + t * b) ** 2).trace().expand() == ((a * a).trace() - t * (1 - t) * ((a - b) ** 2).trace()).expand())
        N = M([[0, 1], [0, 0]])
        a = I(2) + N
        P = D(1, 3)
        test('XZ013', P.inv() * a * P == a ** 3, not a.is_diagonalizable(), a ** 3 != a)
        a = M([[2, t], [0, -1]])
        p = (a + I(2)) / 3
        test('XZ014', S.simplify(p * p - p) == S.zeros(2), (p * p.T)[0, 0] == 1 + t * t / 9)
        for t0 in (-3 * S.sqrt(3), 3 * S.sqrt(3)):
            test('XZ014', (p * p.T)[0, 0].subs(t, t0) == 4)
        p = S.ones(3) / 3
        test('XZ015', p.eigenvals() == {0: 2, 1: 1}, p * S.ones(3, 1) == S.ones(3, 1))
        J = M([[0, 1], [-1, 0]])
        a = D(1, 1, 3, 3)
        k = D(J, J)
        test('XZ016', k.T == -k, k.det() == 1, k * a == a * k)
        u = M([1, 1, 0])
        v = M([1, 0, 1])
        p = u + v
        q = u - v
        h = p.cross(q)
        Q = M.hstack(p, q, h)
        a = Q * D(1, -1, -1) * Q.inv()
        test('XZ017', a.det() == 1, a.T == a, a * u == v, a * v == u)
        a = D(2, -1)
        b = M([[0, 1], [1, 1]])
        test('PD012', (x * I(2) - a * b).det().expand() == x * x + x + 2)
        a = M([[2, 3, 4], [0, -1, 2], [0, 0, 3]])
        test('PD013', (a.T * a).trace() - sum((a[i, i] ** 2 for i in range(3))) == 29)
        a = D(-1, 1, 2, R(1, 2))
        test('PD014', a.det() == -1, a.eigenvals() == a.inv().eigenvals(), (a - I(4)).det() == 0, (a + I(4)).det() == 0)
        a = S.ones(4) - I(4)
        test('PD015', a.det() == -3, a.eigenvals() == {-1: 3, 3: 1})
        a = M([[1, 1, 3], [0, 2, 4], [0, 0, 3]])
        for b in [a, a[:2, :2], a[2:, 2:]]:
            eye = I(b.rows)
            test('PD016', (b - eye) * (b - 2 * eye) * (b - 3 * eye) == S.zeros(b.rows), b.is_diagonalizable())
        a = D(-1, 2, 2, 0)
        b = D(0, 0, 3, 0)
        test('PD017', a.trace() == b.trace(), (a * a).trace() == (b * b).trace(), a.det() == b.det(), a.rank() != b.rank())
        q = (2 * x * x - 8 * x + 7) / 7
        test('JS012', [q.subs(x, i) for i in (1, 2, 3)] == [R(1, 7), -R(1, 7), R(1, 7)], S.simplify(q.subs(x, 2 + S.sqrt(2) / 2)) == 0, S.simplify(q.subs(x, 2 - S.sqrt(2) / 2)) == 0)
        p = M([[2, 2, 0], [1, 2, 1], [0, 2, 2]]) / 4
        u = M([9, 1, -3])
        for k in range(1, 9):
            v = p ** k * u - 2 * S.ones(3, 1)
            test('JS013', v == M([6, 0, -6]) / 2 ** k, (max(map(abs, v)) <= R(1, 16)) == (k >= 7))
        for t0 in [R(1, 3), 1, 4]:
            for v in [-2, 0, 3]:
                c = S.sqrt((1 + S.Integer(v) ** 2) / t0)
                g = M([[t0 * c, v], [v, c]])
                a = M([[0, 1], [t0, 0]])
                test('JS014', S.simplify(g.det()) == 1, g * a == a.T * g, S.simplify(g.trace() - (t0 + 1) / S.sqrt(t0)) >= 0)
        for c, s0 in [(1, 0), (0, 1), (R(3, 5), R(4, 5)), (1 / S.sqrt(6), S.sqrt(R(5, 6)))]:
            v = M([c, s0])
            a = D(4, 1) - I(2) + 4 * v * v.T
            test('JS015', S.simplify(a.trace() ** 2 - 4 * a.det() - 25 - 24 * (2 * c * c - 1)) == 0)
        for n in range(2, 10):
            a = M(n, n, lambda i, j: int(abs(i - j) == 1))
            test('JS016', (a.det() != 0) == (n % 2 == 0), sum((3 * k < n + 1 for k in range(1, n + 1))) == n // 3)
        for u in (M([1, 0]), M([R(3, 5), R(4, 5)]), M([1, 1]) / S.sqrt(2), M([1, -1]) / S.sqrt(2)):
            b = D(-2 * I(2) + 3 * u * u.T, -R(1, 2))
            test('JS017', b * b + b == D(2, 2, -R(1, 4)), b.det() == 1)
        J = M([[0, -1], [1, 0]])
        test('ZM012', J ** 3 + J == S.zeros(2), J != J.T)
        for a, b in [(D(1, 2), D(-1, 4)), (D(1, 2), M([[1, 2], [2, 3]]))]:
            k = a * b - b * a
            test('ZM013', 2 * ((a * a * b * b).trace() - (a * b * a * b).trace()) == (k.T * k).trace())
        u = M([1, 2, -1])
        v = M([1, 0, 1])
        a = u * v.T
        test('ZM014', a.rank() == 1, a * a == S.zeros(3), (a.T * a).trace() == u.dot(u) * v.dot(v))
        for a in [I(3), D(1, 1, -1), M([[0, 1, 0], [0, 0, 1], [1, 0, 0]]), D(-1, -1, -1)]:
            b = a.copy()
            steps = 0
            while b != I(3):
                e = next((I(3)[:, j] for j in range(3) if b[:, j] != I(3)[:, j]))
                d = b * e - e
                h = I(3) - 2 * d * d.T / d.dot(d)
                test('ZM015', h * b * e == e, h.T * h == I(3))
                b = h * b
                steps += 1
            test('ZM015', steps == (a - I(3)).rank())
        for r0 in range(5):
            a = D(*[4] * r0 + [3] * (4 - r0))
            b = 3 * I(4)
            test('ZM016', (a - b).rank() == r0, sum((n for k, n in a.eigenvals().items() if k > 3)) == r0)
        vals = [-2, -2, 0, 1, 1, 1]
        for m in range(1, 7):
            h = M(m, m, lambda i, j: sum((k ** (i + j) for k in vals)))
            test('ZM017', h.rank() == min(m, 3))
        return dict(ck)
    if __name__ == '__main__':
        c = round4_5a_checks()
    return _assertions4

def round4_chapter_5b():
    _assertions4 = 0

    def _check4(value, key):
        nonlocal _assertions4
        assert bool(value), key
        _assertions4 += 1
    import sympy as S
    from itertools import product, combinations
    from math import gcd
    M = S.Matrix
    D = S.diag
    R = S.Rational
    done = {}

    def ck(k, *vals):
        _check4(all((bool(v) for v in vals)), k)
        done[k] = done.get(k, 0) + len(vals)
    t, a, b, c, u, v, w, x, y, z, h = S.symbols('t a b c u v w x y z h', real=True)
    G = M([[1, R(1, 2), t], [R(1, 2), 1, R(1, 3)], [t, R(1, 3), 1]])
    ck('5-TK018', S.expand(G.det() - (R(2, 3) - (t - R(1, 6)) ** 2)) == 0)
    for r in [-1, 1]:
        ck('5-TK018', G.subs(t, R(1, 6) + r * S.sqrt(6) / 3).rank() == 2)
    for sign in (-1, 1):
        U = sign * 5 ** (-R(1, 4))
        X = (U + 1 / U) / 2
        Y = (U - 1 / U) / 2
        ck('5-TK019', S.simplify(X ** 2 - Y ** 2 - 1) == 0, S.simplify(3 * X ** 2 + 4 * X * Y + 3 * Y ** 2 - S.sqrt(5)) == 0)
    X = -t * z / 5 - 2 * u
    Y = -2 * t * z / 5 + u
    ck('5-TK020', S.expand(X + 2 * Y + t * z) == 0, S.expand(X ** 2 + Y ** 2 - z ** 2 + 2 * w ** 2 - (5 * u ** 2 + (t ** 2 / 5 - 1) * z ** 2 + 2 * w ** 2)) == 0)
    for k in (-2, 2):
        A = M([[2, k], [k, 5]])
        vs = [M([1, r]) / S.sqrt(2) for r in (1, -1)]
        ck('5-TK021', A.det() == 6, abs((vs[0].T * A * vs[0] - vs[1].T * A * vs[1])[0]) == 4)
    G = M([[2 + t / 2, (20 - t) / 4], [(20 - t) / 4, 5 + t / 2]])
    H = 3 - t / 2
    for z0, dv in ((M([1, 0]), 5), (M([0, 1]), 8), (M([1, 1]), 20), (M([1, -1]), t)):
        ck('5-TK022', S.simplify((z0.T * G * z0)[0] + H - dv) == 0)
    ck('5-TK022', S.expand(16 * G.det() - 3 * (t ** 2 + 32 * t - 80)) == 0, S.factor(G.det().subs(t, -16 + 4 * S.sqrt(21))) == 0)
    q = (x + y) ** 2 + 2 * (y + z) ** 2 + 2 * (a * x + 3 * y + (3 - a) * z)
    ck('5-XZ018', S.expand(q - ((x + y + a) ** 2 + 2 * (y + z + (3 - a) / 2) ** 2 - 3 - 3 * (a - 1) ** 2 / 2)) == 0)
    G = (3 * S.eye(3) - S.ones(3)) / 2
    ck('5-XZ019', G.rank() == 2, G * S.ones(3, 1) == S.zeros(3, 1), G ** 2 != G)
    T = M([[1, 1, R(1, 2)], [0, 1, 1], [0, 0, 1]])
    for j in range(7):
        ck('5-XZ020', T ** j * M([0, 0, 1]) == M([R(j * j, 2), j, 1]))
    for p, q0, r, s in product(range(-2, 3), repeat=4):
        if p * s - q0 * r == 1:
            ck('5-XZ021', gcd(6 * p + 9 * r, 6 * q0 + 9 * s) == 3)
    A = M([[1, 1], [0, 1]])
    ck('5-XZ021', M([[6, 9]]) * A == M([[6, 15]]), A.det() == 1)
    A = D(1, S.sqrt(2), S.sqrt(8))
    ii = M([1, 0, -1]) / S.sqrt(2)
    jj = M([0, 1, 0])
    ck('5-XZ022', (A * ii).cross(A * jj).dot((A * ii).cross(A * jj)) == 9, 16 * x ** 2 + 8 * (1 - 2 * x ** 2) + 2 * x ** 2 == 8 + 2 * x ** 2)
    A = D(1, 0)
    ii = M([1, 0])
    jj = M([1, 1])
    ck('5-PD018', A * (ii - jj) == S.zeros(2, 1), (ii + jj).dot(A * (ii + jj)) == 4)
    ck('5-PD019', S.expand((x * x - y * y) ** 2 + 4 * x * x * y * y - (x * x + y * y) ** 2) == 0, M([[a, b], [b, -a]]).det() == -a * a - b * b)
    for g in (-3, -1, 1, 3):
        B = M([[1, 2, 3], [2, -2, 1], [3, 1, g]])
        P = M([[1, 0, 0], [0, 1, 0], [-R(3, g), -R(1, g), 1]])
        C = P.T * B * P
        ck('5-PD020', P.T * D(1, 1, 0) * P == D(1, 1, 0), C[0, 2] == 0, C[1, 2] == 0)
    ck('5-PD021', S.expand((x - y) ** 2 + 6 * x * y - (x * x + 4 * x * y + y * y)) == 0, 1 - 4 + 1 < 0)
    A = D(1, -1)
    ii = M([1, 1]) / S.sqrt(2)
    jj = A * ii
    K = ii * jj.T - jj * ii.T
    ck('5-PD022', K.T == -K, (A + K) * ii == S.zeros(2, 1))
    for tau in (0, 1, 3, 4, 8):
        V = {s: tau * (s[0] - s[1]) ** 2 + (s[0] - s[2]) ** 2 + 3 * (s[2] + s[1]) ** 2 + 4 * (s[0] - s[3]) ** 2 + 2 * (s[3] + s[1]) ** 2 for s in product((-1, 1), repeat=4)}
        opt = {s for s, e in V.items() if e == min(V.values())}
        expected = set()
        for j in (-1, 1):
            if tau <= 3:
                expected.add((j, -j, j, j))
            if tau >= 3:
                expected.add((j, j, -j, j))
        ck('5-JS018', min(V.values()) == 4 * min(tau, 3), opt == expected)
    for j in (1, 2, 3, 9):
        m = R(9, j)
        s = j - m
        ck('5-JS019', S.simplify(s ** 2 / (j + m) ** 2 - s ** 2 / (s ** 2 + 36)) == 0)
    for aa, bb, cc in product(range(-2, 3), repeat=3):
        f = M([[1 + t * aa, t * bb], [t * bb, -1 + t * cc]]).det()
        ck('5-JS020', S.expand(f - (-1 + (cc - aa) * t + (aa * cc - bb * bb) * t * t)) == 0, (not S.polys.polytools.real_roots(f, t) if S.degree(f, t) > 0 else True) == (abs(aa + cc) < 2 * abs(bb) or (aa == cc and aa * aa == bb * bb)))
    X = M([[u + v, w + z], [w - z, u - v]])
    ck('5-JS021', S.expand(X.det() + t * S.trace(X) ** 2 - ((1 + 4 * t) * u ** 2 - v ** 2 - w ** 2 + z ** 2)) == 0)
    lines = [M([1, 0]), M([R(1, 2), S.sqrt(3) / 2]), M([-R(1, 2), S.sqrt(3) / 2])]
    for i, j in combinations(lines, 2):
        ck('5-JS022', (i * i.T + j * j.T).eigenvals() == {R(1, 2): 1, R(3, 2): 1})
    G = D(1, -1)
    P = M([[R(5, 3), R(4, 3)], [R(4, 3), R(5, 3)]])
    U = M([[1, 1], [1, 2]])
    V = P * U
    ck('5-ZM018', P.T * G * P == G, U.T * G * U == V.T * G * V, V * U.inv() == P)
    A = D(2, 0, 0)
    B = D(0, 1, 3)
    ck('5-ZM019', A * B == S.zeros(3), S.trace(A * B) == 0, S.trace(D(1, -1)) == 0)
    for j in (R(1, 4), R(1, 2), 1):
        ck('5-ZM020', (1 - j) ** 2 + j * j > 0, 4 - j * j > 0)
    for n in (3, 4, 5):
        pairs = list(combinations(range(n), 2))
        trip = list(combinations(range(n), 3))
        tests = pairs + trip
        C = M([[int(i in T) for i in range(n)] + [2 * int(i in T and j in T) for i, j in pairs] for T in tests])
        ck('5-ZM021', C.rank() == (4 if n == 3 else n + len(pairs)))
    for s in (R(1, 4), R(1, 2), 1, 2, 4):
        s = S.sympify(s)
        P = D(s, 1 / s, 1)
        ck('5-ZM022', P.det() == 1, S.trace(P.T * D(2, -3, 1) * P) == 2 * s * s - 3 / s ** 2 + 1, S.trace(P.T * D(2, 0, 0) * P) == 2 * s * s)
    _check4(len(done) == 25, None)
    return _assertions4

def round4_chapter_6():
    _assertions4 = 0

    def _check4(value, key):
        nonlocal _assertions4
        assert bool(value), key
        _assertions4 += 1
    import sympy as S
    from itertools import product
    from collections import Counter
    M = S.Matrix
    C = Counter()

    def ck(id, x):
        _check4(x, id)
        C['6-' + id] += 1
    P = M([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
    B = M([[1, 0, 1, 0], [0, 1, 0, 1]])
    ck('TK010', M.vstack(P + S.eye(4), B).nullspace() == [M([1, -1, -1, 1])])
    for a in range(-3, 4):
        G = M([[0, 1, 0], [0, 0, 1], [1, 0, -2], [1, 1, 1]])
        v = M([-1, 1, -a, 1])
        ck('XZ010', (G.rank() == G.row_join(v).rank()) == (a == 1))
    t = S.symbols('t')
    weights = [S.prod((S.Rational(4 - j, i - j) for j in range(4) if j != i)) for i in range(4)]
    ck('PD010', weights == [-1, 4, -6, 4])
    a, b, c, u, v, w, n = S.symbols('a b c u v w n')
    X = M([[u, v], [v, w]])
    R = M([[1, n], [0, 1]])
    Y = R * X * R.T
    ck('JS010', S.expand(Y[0, 1] + c * Y[1, 1] - (v + c * w) - n * w) == 0)
    Q = M([[1, 1], [0, 1]])
    Z = Q * X * Q.T
    f = lambda A: a * A[0, 0] + b * A[0, 1] + c * A[1, 1]
    ck('JS010', S.expand(f(Z) - f(X) - 2 * a * v - (a + b) * w) == 0)
    for n in (2, 3, 4):
        I = S.eye(n)
        e = lambda i: I[:, i]
        for i, j in product(range(n), repeat=2):
            if i != j:
                ck('ZM010', (e(i) * (e(i) + e(j)).T).trace() == 1 and e(i).dot(e(i) + e(j)) == 1)
    return _assertions4

def round5_chapter_1():
    _assertions5 = 0

    def _check5(value, key):
        nonlocal _assertions5
        assert bool(value), key
        _assertions5 += 1
    from itertools import combinations, product
    from math import gcd, comb
    import sympy as S

    def main():
        n = 5
        ss = [0, -1, 2, 2, -3, 7]
        u = S.Symbol('u')
        M = S.Matrix(n, n, lambda i, j: ss[min(i, j) + 1])
        M[-1, -1] += u
        for k in range(1, n + 1):
            subsets = list(combinations(range(n), k))
            for a, b in product(subsets, repeat=2):
                lr = list(zip([max(i, j) + 1 for i, j in zip((-1,) + a, (-1,) + b)], [min(i, j) + 1 for i, j in zip(a, b)]))
                adj = ss[:-1] + [ss[-1] + u]
                val = S.prod((adj[r] - adj[l] if r > l else 0 for l, r in lr))
                _check5((M.extract(a, b).det() - val).expand() == 0, None)
        x, y, t = S.symbols('x y t', real=True)
        seq = (1, 2, 3, 4, 6, 12)
        G = S.Matrix(6, 6, lambda i, j: gcd(seq[i], seq[j]))
        G[-2, -2] += x
        G[-1, -1] += y
        P = G.det().expand()
        Q = P.xreplace({x: y, y: x})
        _check5(P == 4 * x * y + 24 * x + 8 * y + 32 and set(S.solve([P - 40, Q - 56], (x, y))) == {(0, 1), (-9, -8)}, None)
        for n in range(1, 6):
            for d in range(1, n + 1):
                for k in range(n + 1):
                    ct = sum((all((v in (0, 2) for v in face)) or all((v in (int(j < d), 2) for j, v in enumerate(face))) for face in product(range(3), repeat=n) if face.count(2) == k))
                    _check5(ct == 2 * comb(n, k) - (comb(n - d, k - d) if k >= d else 0), None)
        for r in [S.Rational(i, 2) for i in (-2, -1, 1, 2)]:
            a = 3 / (2 * r)
            b = 2 * r ** 3
            D = S.Matrix([[t, 1, a], [0, t, 1], [b, 0, t]]).det()
            _check5((D - (t - r) ** 2 * (t + 2 * r)).expand() == 0 and D.subs(t, 1) * D.subs(t, -1) == 0, None)
        v = S.Matrix([1, -t, 3]) - S.ones(3, 1) * (4 - t) / 3
        _check5((3 * v.dot(v) - (2 * t * t + 8 * t + 14)).expand() == 0, None)
        _check5(S.solve(3 * ((t - 3) ** 2 - v.dot(v)), t) == [13 - 2 * S.sqrt(39), 13 + 2 * S.sqrt(39)], None)
        obs = [2, 1, 4, 19, 46, 97]
        weights = [1, -4, 6, -4, 1]
        _check5([sum((a * b for a, b in zip(weights, obs[i:]))) for i in range(2)] == [-8, 12], None)
        obs[3] -= 2
        _check5(obs == [i ** 3 + 2 * i ** 2 + 1 for i in range(-1, 5)], None)
        U = S.Matrix([2, 0])
        V = S.Matrix([S.Rational(3, 2), 3 * S.sqrt(3) / 2])
        p = U + V
        q = 2 * U - V
        _check5(S.det(S.Matrix.hstack(p, q)) == -9 * S.sqrt(3) and (p + q).dot(p + q) == 36 and ((p - q).dot(p - q) == 28), None)
        norm = S.Matrix([0, 1])
        _check5(abs(norm.dot(p)) == abs(norm.dot(q)) == 3 * S.sqrt(3) / 2, None)
        h, r = S.symbols('h r', real=True)
        A = (h - r) ** 2 * (h + 2 * r)
        B = (-h - r) ** 2 * (-h + 2 * r)
        _check5(S.factor(A * B - (h ** 2 - r ** 2) ** 2 * (4 * r ** 2 - h ** 2)) == 0, None)
        for caps in product(range(3), repeat=3):
            for budget in range(7):
                for scores in ((4, 2, 1), (4, 4, 0), (1, 0, 0)):
                    g = []
                    rem = budget
                    for c in caps:
                        g.append(min(rem, c))
                        rem -= g[-1]
                    _check5(sum((a * b for a, b in zip(g, scores))) == max((sum((a * b for a, b in zip(q, scores))) for q in product(*(range(c + 1) for c in caps)) if sum(q) <= budget)), None)
    if __name__ == '__main__':
        main()
    return _assertions5

def round5_chapter_2():
    _assertions5 = 0

    def _check5(value, key):
        nonlocal _assertions5
        assert bool(value), key
        _assertions5 += 1
    import sympy as s
    from itertools import product
    from fractions import Fraction as F
    from pathlib import Path
    M = s.Matrix
    I = s.eye
    z, a, b, c, t = s.symbols('z a b c t')
    P = 1 + a * z + b * z * z
    inv = 1 - a * z + (a * a - b) * z ** 2 + (2 * a * b - a ** 3) * z ** 3 + (a ** 4 - 3 * a * a * b + b * b) * z ** 4
    _check5(s.rem(P * inv - 1, z ** 5, z).expand() == 0, None)
    for e in [-1, 1]:
        br = (3 + e * s.sqrt(5)) * a ** 2 / 2
        _check5(s.simplify(inv.coeff(z, 4).subs(b, br)) == 0 and s.simplify(inv.coeff(z, 3).subs(b, br) - (2 + e * s.sqrt(5)) * a ** 3) == 0, None)
    A = M([[0, 1], [0, 0]])
    B = A.T
    C = -A - B
    _check5(2 * (A * B + B * C + C * A) == -(A * A + B * B + C * C) + 3 * (A * B - B * A), None)
    grid = [F(i, 5) for i in range(6)]
    for l in [F(0), F(1, 5), F(2, 5), F(3, 5), F(4, 5), F(2), F(5)]:
        vals = [max(l, abs(6 * t - 2)) for t in grid]
        _check5(min(vals) == max(l, F(2, 5)), None)
        _check5((sum((i == min(vals) for i in vals)) == 1) == (l < F(4, 5)), None)
    for k in [-1, 1]:
        A = M([[F(5, 2), F(k, 2), 0], [F(k, 2), F(5, 2), 0], [0, 0, 0]])
        _check5(A.adjugate() == s.diag(0, 0, 6) and A.trace() == 5, None)
    A = s.diag(-3, -2, 10)
    _check5(A.adjugate() == s.diag(-20, -30, 6) and A.trace() == 5, None)
    x, y, z = s.symbols('x y z')
    H = M([[0, x, y], [x, 0, z], [y, z, 0]])
    W = s.symbols('u v w')
    _check5(s.expand(sum((W[i] * (H * H)[i, i] for i in range(3))) - (W[0] + W[1]) * x * x - (W[0] + W[2]) * y * y - (W[1] + W[2]) * z * z) == 0, None)
    u, v, p, q = [M(x) / 5 for x in [(3, 4, 0, 0), (0, 0, 3, 4), (-4, 3, 0, 0), (0, 0, -4, 3)]]
    for a, b in [(F(3, 5), F(4, 5)), (F(4, 5), F(3, 5))]:
        Q = M.hstack(u, v, a * p + b * q, b * p - a * q)
        _check5(Q.det() == 1 and Q.T * Q == I(4) and (Q[0, 2] * Q[2, 2] == F(192, 625)) and (Q[1, 3] - Q[3, 3] == F(21, 25)), None)
    for A, B in [(M([[1, 0]]), M([[1], [3]])), (M([[1, 1]]), M([[1], [1]])), (s.zeros(2, 3), s.zeros(3, 2))]:
        K = I(A.rows) - A * B
        T = I(A.cols) - B * A
        for yy in product([-1, 0, 1], repeat=A.cols):
            y = M(yy)
            ex = T.gauss_jordan_solve
            _check5((T.row_join(y).rank() == T.rank()) == (K.row_join(A * y).rank() == K.rank()), None)
            if T.row_join(y).rank() == T.rank():
                x = ex(y)[0]
                w = A * x
                _check5(K * w == A * y and y + B * w == x, None)
            if K.row_join(A * y).rank() == K.rank():
                w = K.gauss_jordan_solve(A * y)[0]
                x = y + B * w
                _check5(T * x == y and A * x == w, None)
    for A in [M([[1, 2], [3, 5]]), s.eye(3), M([[2, 1, 3], [1, 0, 1], [2, 3, 2]])]:
        G = A.inv()
        for i, j in product(range(A.rows), repeat=2):
            if i == j:
                continue
            D = s.zeros(A.rows)
            D[i, j] = 1
            D[j, i] = c
            h = G[j, i] + c * G[i, j]
            k = c * (G[i, j] * G[j, i] - G[i, i] * G[j, j])
            _check5(s.expand((A + t * D).det() - A.det() * (1 + h * t + k * t * t)) == 0, None)
    for A, B in [(M([[1, 0]]), M([[1], [3]])), (M([[1, 1]]), M([[1], [0]])), (I(2), M([[1, 2], [0, 3]]))]:
        K = I(A.rows) - A * B
        T = I(A.cols) - B * A
        r = K.nullspace()[0]
        ell = K.T.nullspace()[0].T
        for y, w in product(list(product([-1, 0, 1], repeat=A.cols)), repeat=2):
            u = M(y)
            v = M(w).T
            coef = (ell * A * u)[0] * (v * B * r)[0]
            D = (T + t * u * v).det().expand()
            _check5(D.subs(t, 0) == 0 and (D == 0) == (coef == 0) and (s.degree(D, t) <= 1), None)
    return _assertions5

def round5_chapter_3():
    _assertions5 = 0

    def _check5(value, key):
        nonlocal _assertions5
        assert bool(value), key
        _assertions5 += 1
    from itertools import product, combinations
    from fractions import Fraction as F
    import sympy as S
    from sympy import Matrix as M
    t, a = S.symbols('t a')
    _check5(S.expand((3 * t - 1) ** 2 * (3 * t - 4)) == S.expand(27 * t * (t - 1) ** 2 - 4), None)
    for x, c in [(F(1, 3), F(25, 3)), (F(4, 3), F(31, 12))]:
        p = lambda u, v: 1 + u + c * v - u * v
        _check5(p(x, x) == 4 and p(x * x, x) == 4 - F(4, 27), None)
    for i, j in combinations(range(1, 5), 2):
        mat = M.hstack(*(M([int(l <= k < h) for k in range(5)]) for l, h in [(0, i), (i, j), (j, 5)]))
        reads = M([[1, 0, 0, 0, -1], [1] * 5, [1, 0, 1, 0, F(1, 2)]]) * mat
        _check5((reads.rank() == 2) == ((i, j) in [(1, 3), (2, 4)]), None)
        if reads.rank() == 2:
            _check5(reads[1, :] - 2 * reads[2, :] == (-1 if i == 1 else 0) * reads[0, :], None)
    for t0, a0 in product(range(-4, 5), repeat=2):
        pts = {(1, a0), (1, -a0 - 2 * t0), (-1 - 2 * t0 * a0, a0)}
        _check5(len(pts) == 3 - (a0 == -t0) - (t0 * a0 == -1), None)
        for u, v in pts:
            _check5(u * u + 2 * t0 * u * v + v * v == 1 + 2 * t0 * a0 + a0 * a0, None)
    for T in range(-6, 7):
        mat = M([[1, T, -1], [1, 2, -1], [T, 1, -1]])
        aug = mat.row_join(M([1 - T, 1, 0]))
        _check5((mat.rank(), aug.rank()) == ((2, 3) if T == 2 else (2, 2) if T == 1 else (3, 3)), None)
    for C in [M([[1, 1], [0, 1]]), M.eye(2), -M.eye(2)]:
        A = M.eye(2)
        basis = (A - C).nullspace()
        _check5((M.hstack(*(A * v for v in basis)).rank() if basis else 0) == 2 - (A - C).rank(), None)
    for p, q in [(2, 2), (2, 3), (3, 3), (3, 4)]:
        weights = [sum((i + j != 0 for i in a for j in b)) for a in product([-1, 0, 1], repeat=p) for b in product([-1, 0, 1], repeat=q)]
        _check5(min((w for w in weights if w)) == min(p, q), None)
    for start in product(range(4), repeat=3):
        x, y, z = map(F, start)
        for k in range(1, 7):
            x = y = (x + y) / 2
            y = z = (y + z) / 2
            z = x = (z + x) / 2
            D = (-8) ** (k - 1) * (x - y)
            P = (2 * x + y + D) / 3
            Q = (2 * x + y - 2 * D) / 3
            _check5(4 * P - 2 * Q == sum(start[:2]) and 3 * Q - 2 * P == start[2], None)
    for d, w in product(range(-3, 4), repeat=2):
        fixed = set()
        for i, j in combinations(range(1, 5), 2):
            c = [-1, 1, -1, 1, 0]
            A = sum(c[:i])
            B = sum(c[i:j])
            if not B:
                continue
            v = F(w - A * d, B)
            C = F(-i * d - (j - i) * v, 5)
            fixed.add((C + d,) * i + (C + v,) * (j - i) + (C,) * (5 - j))
        if w not in [0, -d]:
            _check5(len(fixed) == 4, None)
    for t0, a0, h in product(range(-3, 4), range(-3, 4), range(-16, 9)):
        A = (a0 + t0) ** 2
        B = (1 + t0 * a0) ** 2
        N = lambda u: 1 + (u > 0) if u >= 0 else 0
        _check5((N(A + h) + N(B + h) - (h == 0) == 3) == (h == 0 and min(A, B) > 0 or (h != 0 and A != B and (h == -min(A, B)))), None)
    return _assertions5

def round5_chapter_4():
    _assertions5 = 0

    def _check5(value, key):
        nonlocal _assertions5
        assert bool(value), key
        _assertions5 += 1
    'Independent exact regression on the seven Chapter 4 revisions.'
    from itertools import combinations, product
    import sympy as s
    M = s.Matrix
    feat = lambda x, y, z: [x * x, y * y, z * z, x * y, x * z, y * z]
    base = [feat(1, i, i * i) for i in range(7)]
    _check5(M(base).rank() == 5, None)
    for keep in combinations(base, 5):
        _check5(M(keep).rank() == 5, None)
    for t in [-2, 0, 1, 2, 4, 5]:
        vals = [t - j * j for j in range(3)]
        _check5(all(vals) == (t not in (0, 1, 4)), None)
    E = [(i, j) for i in range(3) for j in range(3, 6)] + [(0, 1), (3, 4)]
    G = M([[int(i in e) for i in range(6)] for e in E])
    bad = [d for d in combinations(range(11), 3) if G[[i for i in range(11) if i not in d], :].rank() < 6]
    _check5(len(bad) == 11 and sum((max(d) < 9 for d in bad)) == 2, None)
    for w in product(range(-2, 3), repeat=3):
        if not any(w):
            continue
        V = M([w])
        u = M([[0, 0, 1]]).col_join(V).nullspace()
        v = M([[0, 1, 0]]).col_join(V).nullspace()
        ok = any((a.cross(b) != s.zeros(3, 1) for a in u for b in v))
        _check5(ok == (w[0] != 0 or w[:2] == (0, 0) or w[0] == w[2] == 0), None)
    for a, b, c, d in product([-2, -1, 1, 2], repeat=4):
        if a * d == b * c:
            continue
        C = M([[1, 0, -a, 0], [0, 1, -b, 0], [1, 0, 0, -c], [0, 1, 0, d]])
        _check5((C.det() == 0) == (a * d == -b * c), None)
    h = [0, 2, 7, 9]
    for a, b, d in product(range(-2, 3), repeat=3):
        R = M([[d + a * x + b * y - 2 * x * y for y in h] for x in h])
        _check5((R.rank() == 1) == (-2 * d == a * b), None)
    for n in range(3, 7):
        I = range(n)
        A = M([[int(i == k) for k in I] + [int(j == k) for k in I] + [int((i + j) % n == k) for k in I] for i in I for j in I])
        mix = lambda i, j: [int((a, b) == ((i + 1) % n, (j + 1) % n)) - int((a, b) == ((i + 1) % n, j)) - int((a, b) == (i, (j + 1) % n)) + int((a, b) == (i, j)) for a in I for b in I]
        B = M([[u - v for u, v in zip(mix(i, j), mix(0, (i + j) % n))] for i in I for j in I])
        _check5(B * A == s.zeros(B.rows, A.cols) and A.rank() == n * n - B.rank() == 3 * n - 2, None)
    t = s.symbols('t')
    A = M([[t - 1, -t], [-1, 1 + t]])
    _check5(s.expand(A.det()) == t * t - t - 1, None)
    for t in [(1 + s.sqrt(5)) / 2, (1 - s.sqrt(5)) / 2, 0, 1, -1, 3]:
        B = A.subs(next(iter(A.free_symbols)), t)
        for k in [-1, 0, 2]:
            for h in [(1 - t) * k, (1 - t) * k + 1]:
                _check5((B.rank() == B.row_join(M([h, k])).rank()) == (B.rank() == 2 or s.simplify(h + (t - 1) * k) == 0), None)
    return _assertions5

def round5_chapter_5():
    _assertions5 = 0

    def _check5(value, key):
        nonlocal _assertions5
        assert bool(value), key
        _assertions5 += 1
    import itertools as it, sympy as S
    from sympy import Matrix as M, Rational as R
    n = 0

    def ck(x):
        nonlocal n
        _check5(x, None)
        n += 1
    x, a, d, t, s, b = S.symbols('x a d t s b')
    A = M([[0, 1, 0, 0], [0, 0, 1, 0], [t, 3, 0, 0], [1, b, 0, s]])
    ck(S.expand(A.charpoly(x).as_expr() - (x - s) * (x ** 3 - 3 * x - t)) == 0)
    for rt in [R(1, 2), R(-1, 2), 1, -1, 0]:
        for bb in [-2, -1, 0, 1, 2]:
            mat = A.subs({t: rt ** 3 - 3 * rt, s: rt, b: bb})
            ck(len((mat - rt * S.eye(4)).nullspace()) == 1 + int(1 + bb * rt == 0))
    ck(S.expand((a + d) ** 2 + (3 - a - d) ** 2 / 2 - (3 + 3 * (a + d - 1) ** 2 / 2)) == 0)
    for aa in [R(i, 8) for i in range(-15, 24)]:
        worst = max((aa - 2) ** 2, (aa + 1) ** 2)
        ck(worst >= R(9, 4) and (worst == R(9, 4)) == (aa == R(1, 2)))
    z = x
    p = [2, z]
    for k in range(2, 13):
        p.append(S.expand(z * p[-1] - p[-2]))
    for zz, m in [(-2, 2), (-1, 3), (0, 4), (1, 6)]:
        ck(next((i for i in range(1, 13) if p[i].subs(z, zz) == 2)) == m)
    for c, h, j, dd, ff in it.product([-1, 0, 1], repeat=5):
        C = M([[c, h], [h, j]])
        D = M([dd, ff])
        H = C.row_join(D).col_join(S.zeros(1, 3))
        ck(H.charpoly(x).as_poly().as_dict().get((0,), 0) == 0)
        ck(min((i[0] for i in H.charpoly(x).as_poly().as_dict())) - len(H.nullspace()) == C.row_join(D).rank() - C.rank())
    for p, q in it.product([M([1, 0]), M([0, 1]), M([R(3, 5), R(4, 5)])], repeat=2):
        k = p.dot(q)
        val = (1 - abs(2 * k * k - 1)) / 4
        ck((val == 0) == (p * q.T - q * p.T == S.zeros(2) or k == 0))
    for Q in [S.eye(2), S.diag(1, -1), M([[R(3, 5), R(-4, 5)], [R(4, 5), R(3, 5)]])]:
        G = S.eye(2).col_join(Q)
        ck(G.T * S.diag(-2, -2, 2, 2) * G == S.zeros(2))
    for sign in it.product([-1, 1], repeat=4):
        H = S.zeros(4)
        for i, e in enumerate(sign):
            H[i, (i + 1) % 4] = H[(i + 1) % 4, i] = e
        B = 3 * S.eye(4) + H
        plus = S.prod(sign) == 1
        ck(B.det() == (45 if plus else 49))
        ck(S.expand(H.charpoly(x).as_expr() - (x * x * (x * x - 4) if plus else (x * x - 2) ** 2)) == 0)
        for k in range(1, 4):
            for I in it.combinations(range(4), k):
                sub = B.extract(I, I)
                ck(sub.det() == sub.applyfunc(abs).det())
    before = n
    for u, v, w in it.product([-2, -1, 0, 1, 2], repeat=3):
        A = M([[3, u, v], [0, 1, w], [0, 0, -3]])
        H = (A + A.T) / 2
        ck(H[0, 0] == 3 and H[2, 2] == -3)
        ck((S.trace(A.T * A) == 19) == (u == v == w == 0))
        if v == w == 0:
            ck(H[2, 2] == -3 and H[:2, 2:] == S.zeros(2, 1) and (A[:2, 2:] == S.zeros(2, 1)))
        for q in (R(0), R(1, 2), R(1)):
            for mu in [(3, 3, -3), (3, 1, -3)]:
                m1, m2, m3 = map(R, mu)
                c1, c2, c3 = (1, q, 1 - q)
                ck(m1 + m2 - (m1 * c1 + m2 * c2 + m3 * c3) == (m1 - m2) * (1 - c1) + (m2 - m3) * c3)
    return _assertions5

def round5_chapter_6():
    _assertions5 = 0

    def _check5(value, key):
        nonlocal _assertions5
        assert bool(value), key
        _assertions5 += 1
    import sympy as s
    from math import lcm, gcd
    for m, n in [(2, 4), (4, 6), (6, 10), (4, 4), (4, 10)]:
        N = lcm(m, n)
        I = s.eye(N)
        eq = [I.row(i) + I.row((1 - i) % N) for i in range(N)]
        eq += [sum([I.row(i) for i in range(j, N, k)], s.zeros(1, N)) for k in (m, n) for j in range(k)]
        _check5(N - s.Matrix.vstack(*eq).rank() == (N - m - n + gcd(m, n)) // 2, None)
    for n in range(3, 9):
        I = s.eye(n)
        M = s.Matrix.vstack(*[I.row(i) + I.row((i - 1) % n) for i in range(n)])
        _check5(M.rank() == n - (n % 2 == 0), None)
    a, b, c, d, z = s.symbols('a b c d z')
    A = s.Matrix([[a, b], [c, d]])
    J = s.Matrix([[0, 1], [0, 0]])
    for z in [-2, 0, 3]:
        K = s.Matrix([[0, 1], [z, 0]])
        eq = list(A * J - J * A) + list(A * K - K * A)
        _check5(4 - s.linear_eq_to_matrix(eq, [a, b, c, d])[0].rank() == (2 if not z else 1), None)
    for n in range(1, 4):
        S = s.zeros(2 * n)
        S[:n, n:] = s.eye(n)
        F = s.eye(n)
        B = s.Matrix(n, n, lambda i, j: i + j + 1)
        P = F.row_join(B).col_join(s.zeros(n).row_join(F))
        _check5(P.det() == 1 and P * S == S * P, None)
    T = s.Matrix([[1, 2, 1], [0, 1, 1], [0, 0, 1]])
    R = s.Matrix([[1, 0, 0], [1, 1, 0], [1, 2, 1]])
    _check5(T * R - R * T == s.Matrix([[3, 2, 0], [1, 0, -1], [0, -2, -3]]), None)
    for n in (2, 3, 4):
        E = s.eye(n)
        vects = []
        for i in range(n):
            for j in range(n):
                if i != j:
                    vects.extend([E[:, i] * E[:, j].T, (E[:, i] + E[:, j]) * (E[:, i] - E[:, j]).T])

        def rank(V):
            return s.Matrix.vstack(*[v.reshape(1, n * n) for v in V]).rank()
        _check5(rank(vects) == n * n - 1 and rank(vects + [E[:, 0] * E[:, 0].T]) == n * n, None)
    for r in (1, 2, 3):
        for d in range(r + 1):
            I = s.eye(r)
            mat = s.Matrix.vstack(*[s.kronecker_product(I[:, j].T, I) for j in range(d)]) if d else s.zeros(0, r * r)
            _check5(r * r - mat.rank() == r * (r - d), None)
    x, y = s.symbols('x y')
    P = s.Matrix([[1, x], [0, y]])
    _check5(s.solve(list(P * s.Matrix([0, 1]) - s.Matrix([0, 1])) + list(P * s.Matrix([1, 1]) - s.Matrix([0, 1])), [x, y]) == [], None)
    return _assertions5

def round5_chapter_root():
    _assertions5 = 0

    def _check5(value, key):
        nonlocal _assertions5
        assert bool(value), key
        _assertions5 += 1
    from itertools import combinations
    import sympy as S
    from fractions import Fraction as F
    for s, t in combinations(range(-7, 11), 2):
        extras = []
        for a, b in ((s, t), (t, s)):
            k = 4 + (1 - a) * b
            if k:
                p = F(4, k)
                q = -a * p
                _check5(a * p + q == 0 and 2 * (1 - p) - (p + q) * b / 2 == 0, None)
                if (p, q) not in ((0, 0), (1, -1)):
                    extras.append((p, q))
        _check5(bool(extras) == ({s, t} != {1, 5}), None)
    for q2 in range(5):
        q = (F(1), F(q2, 2), F(4 - q2, 2), F(0))
        _check5(sum(q) == 3 and sum((a * b for a, b in zip([4, 3, 3, 1], q))) == 10, None)
    for c1, c2, c3 in __import__('itertools').product(range(5), repeat=3):
        q = [F(c1, 4), F(c2, 2), F(c3, 2), F(0)]
        d = sum((a * b for a, b in zip([4, 3, 3, 1], q)))
        if d == 10:
            _check5(sum(q) >= 3, None)
            _check5((sum(q) == 3) == (q[0] == 1), None)
    return _assertions5

def round6_chapter_1():
    _assertions6 = 0

    def _check6(value, key):
        nonlocal _assertions6
        assert bool(value), key
        _assertions6 += 1
    from sympy import Matrix, symbols, factor, binomial
    from itertools import product
    from collections import Counter

    def K(s):
        a, b = (1, 0)
        for x in s:
            a, b = (x * a + b, a)
        return a
    for z in product(range(1, 7), repeat=4):
        a, b, c, d = z
        _check6(K(z[:3]) * K(z[1:]) - K(z) * K((b, c)) == -1, None)
    _check6([K(y) for y in ((2, 3, 4), (3, 4, 5), (3, 4), (2, 3, 4, 5))] == [30, 68, 13, 157], None)
    t = symbols('t')
    A = Matrix([[-2, 0, 0, 0, 1], [3, -3, -5, 0, -1], [0, 5, 0, 0, 0], [0, 0, 7, -7, 0], [0, 0, 0, 11, t]])
    _check6([A.cofactor(i, 4) for i in range(5)] == [1155, 770, 462, 550, 350] and A.det() == 385 + 350 * t, None)
    L = Matrix(9, 9, lambda i, j: binomial(i, j))
    D = {(i, j): L.minor(i, j) for i in range(9) for j in range(9)}
    _check6(all((v == (binomial(j, i) if i <= j else 0) for (i, j), v in D.items())), None)
    v = max((x for (i, j), x in D.items() if (j - i) % 2))
    _check6((v, sorted((k for k, x in D.items() if x == v and (k[1] - k[0]) % 2))) == (56, [(3, 8), (5, 8)]), None)
    for n in (1, 2, 3):
        states = list(product((0, 1), repeat=n))
        for z in product((0, 1), repeat=n * n):
            A = Matrix(n, n, z)
            C = Counter((tuple((sum((z[i * n + j] * x[j] for j in range(n))) % 2 for i in range(n))) for x in states))
            _check6((len(C) == 2 ** n) == bool(A.det() % 2) and (len(C) == 2 ** n or max(C.values()) >= 2), None)
    return _assertions6

def round6_chapter_2():
    _assertions6 = 0

    def _check6(value, key):
        nonlocal _assertions6
        assert bool(value), key
        _assertions6 += 1
    import itertools as it
    from fractions import Fraction as F
    from sympy import Matrix as M, eye, zeros, diag
    from pathlib import Path
    g = [F(i, 8) for i in range(-8, 17)]
    count = 0
    for x, y, z in it.product(g, repeat=3):
        a = [4 * x, 4 * y, 4 * z + x * y, 12 * x, 12 * y, 12 * z + 6 * x * y]
        ok = all((v.denominator == 1 for v in a))
        _check6(ok == all((v.denominator == 1 for v in (4 * x, 4 * y, 4 * z, x * y))), None)
        count += ok and all((0 <= v < 1 for v in (x, y, z)))
    _check6(count == 28, None)
    S = M([[1, 2, 0], [0, 1, 3], [2, 0, 1]])
    J = zeros(3)
    J[0, 1] = 1
    A = S * J * S.inv()
    B = S * diag(0, 1, 0) * S.inv()
    _check6(A * A == B * A == zeros(3) and A * B == A and (B * B == B), None)
    T = M([[1, 1, 0, 0], [0, 0, 1, 1]])
    P = eye(4)
    P.row_swap(1, 2)
    _check6(T * P * P == T and (T * P)[:, 0] != (T * P)[:, 1], None)
    for a, b, c, d in it.product(range(-2, 3), repeat=4):
        D = M([[a, b], [c, d]])
        Z = D * T
        _check6(Z[:, 0] == Z[:, 1] and Z[:, 2] == Z[:, 3] and (Z[:, [0, 2]] == D), None)
    V = list(it.product((0, 1), repeat=3))
    rows = [x for x in it.product(range(4), repeat=3) if sum(x) == 3]

    def sub(x, y):
        return tuple((a - b for a, b in zip(x, y)))

    def dot(x, y):
        return sum((a * b for a, b in zip(x, y)))
    for p, q in it.product(rows, repeat=2):
        d = sub(p, q)
        w = max((dot(d, x) for x in V))
        _check6(w == 3 - sum((min(i, j) for i, j in zip(p, q))), None)
        for r, s in it.product(rows, repeat=2):
            e = sub(r, s)
            t = sum((max(i, 0) for i in e))
            _check6(any((dot(d, x) == w and dot(e, x) == t for x in V)) == all((a * b >= 0 for a, b in zip(d, e))), None)
    return _assertions6

def round6_chapter_3():
    _assertions6 = 0

    def _check6(value, key):
        nonlocal _assertions6
        assert bool(value), key
        _assertions6 += 1
    from itertools import product, combinations
    from fractions import Fraction as Q
    from math import prod
    import sympy as s
    I = s.eye

    def ck(ok):
        _check6(ok, None)
        nonlocal count
        count += 1
    count = 0
    for t, expected in [(0, 22), (1, 22), (-1, 14), (2, 0), (-2, 0), (s.Rational(-1, 2), 0)]:
        A = I(4).col_join(s.Matrix([[t ** (i * k) for i in range(4)] for k in range(3)]))
        ck(sum((A[list(ix), :].det() == 0 for ix in combinations(range(7), 4))) == expected)
    for n in range(2, 6):
        for k in range(n):
            for ix in combinations(range(n * n), k):
                neg = set(ix)
                distinct = len({z // n for z in ix}) == len({z % n for z in ix}) == k
                from itertools import permutations
                M = [[1 - 2 * (i * n + j in neg) for j in range(n)] for i in range(n)]

                def nonsing(A):
                    A = [row.copy() for row in A]
                    for i in range(len(A)):
                        piv = next((r for r in range(i, len(A)) if A[r][i]), None)
                        if piv is None:
                            return False
                        A[i], A[piv] = (A[piv], A[i])
                        for r in range(i + 1, len(A)):
                            a, b = (A[i][i], A[r][i])
                            if b:
                                A[r] = [a * x - b * y for x, y in zip(A[r], A[i])]
                    return True
                ck(nonsing(M) == (distinct and k == n - 1))
    Cs = [(1, 2), (2, 3), (3,), ()]
    bs = [2, 1, 2]
    bound = [0, 0, 0, 1]
    for i in (2, 1, 0):
        bound[i] = bs[i] * max((bound[j] for j in Cs[i]))
    opts = [[v for v in product(range(-b, b + 1), repeat=len(C)) if sum(map(abs, v)) <= b] for b, C in zip(bs, Cs)]
    samples = []
    for rows in product(*opts):
        x = [0, 0, 0, 1]
        for i in (2, 1, 0):
            x[i] = -sum((v * x[j] for v, j in zip(rows[i], Cs[i])))
        ck(all((abs(u) <= v for u, v in zip(x, bound))))
        samples.append(x)
    ck(bound in samples)
    T, c, k, a = s.symbols('T c k a')
    P = a * T ** 3 / 3 + T ** 2 + (4 - 4 * a / 3) * T
    D = s.expand((P.subs(T, c + k) - P.subs(T, c - k)) / (2 * k))
    ck(s.simplify(D - (2 * c + 4 + a * (c * c + k * k / 3 - s.Rational(4, 3)))) == 0)
    ck(s.simplify(D.subs({c: -1, k: 1}) - 2) == 0)
    ck(s.simplify(D.subs({c: 1, k: 1}) - 6) == 0)
    for m, n in product(range(1, 7), repeat=2):
        for r in range(1, min(m, n - 1) + 1):
            A = s.zeros(m, n)
            for j in range(r):
                A[j, j] = 1
            B = A.copy()
            B.col_swap(r - 1, r)
            ck(A.row_join(B).rank() == A.rank() == B.rank() == r and A.rref()[0] != B.rref()[0])
    return _assertions6

def round6_chapter_4():
    _assertions6 = 0

    def _check6(value, key):
        nonlocal _assertions6
        assert bool(value), key
        _assertions6 += 1
    from sympy import Matrix, Rational as Q, zeros, eye, symbols, simplify
    from itertools import combinations

    def run():
        _check6(Matrix([Q(24, 25), Q(7, 25)]) + Matrix([0, 1]) == Q(8, 25) * Matrix([3, 4]), None)
        _check6(2 * Matrix([Q(3, 5), Q(4, 5)]) == Q(2, 5) * Matrix([3, 4]), None)
        A = eye(3).row_join(Matrix([1, 1, 1])).row_join(zeros(3, 1))
        _check6(sum((A[:, list(c)].rank() == 3 for c in combinations(range(5), 3))) == 4, None)
        _check6(all((A[:, list(c)].rank() == 3 for c in combinations(range(5), 4))), None)
        for n in range(3, 7):
            for mask in range(1 << n):
                A = eye(n)
                for i in range(n):
                    if mask >> i & 1:
                        A[i, i] = 2
                        A[(i - 1) % n, i] = -1
                        A[(i + 1) % n, i] = -1
                _check6(A.rank() == n - (mask == (1 << n) - 1), None)
                if mask == (1 << n) - 1:
                    _check6(A * Matrix.ones(n, 1) == zeros(n, 1) and Matrix.ones(1, n) * A == zeros(1, n), None)
        s = symbols('s')
        w = Matrix([[1, 2], [2, 1]]) * Matrix([1, s])
        _check6(w.subs(s, -2) == Matrix([-3, 0]), None)
        _check6(simplify(w[0] / (2 + s) - (1 + 2 * s) / (2 + s)) == 0, None)
        A = Matrix([[1, 0, 1, 2], [0, 1, 1, 2]])
        for tri in [(0, 1, 2), (0, 1, 3)]:
            _check6(A[:, list(tri)].rank() == 2 and all((A[:, list(p)].rank() == 2 for p in combinations(tri, 2))), None)
        _check6(A[:, [2, 3]].rank() == 1 and A[:, [1, 2, 3]].rank() == 2, None)
    if __name__ == '__main__':
        run()
    return _assertions6

def round6_chapter_5():
    _assertions6 = 0

    def _check6(value, key):
        nonlocal _assertions6
        assert bool(value), key
        _assertions6 += 1
    import sympy as z
    s, t, h, r, a, b, c, u, v = z.symbols('s t h r a b c u v', real=True)
    I = z.eye(2)
    K = z.Matrix([[0, -h], [h, 0]])
    B = (I + K).inv()

    def eq(x, y):
        _check6(z.simplify(x - y) == 0, (x, y))
    eq(B.det(), 1 / (1 + h * h))
    eq(B.trace(), 2 / (1 + h * h))
    _check6((B + B.T - 2 * B.T * B).applyfunc(z.simplify) == z.zeros(2), None)
    eq(z.Rational(1, 4) - s * (1 - s), (s - z.Rational(1, 2)) ** 2)
    A = z.Matrix([[h, u, v], [u, a, b], [v, b, c]])
    C = A[1:, 1:]
    w = z.Matrix([u, v])
    eq(A.det(), C.det() * (h - (w.T * C.inv() * w)[0]))
    from itertools import product
    for x, y, k in product([-r, r], repeat=3):
        M = z.Matrix([[1, x, y], [x, 1, k], [y, k, 1]])
        eq(M.det(), 1 - 3 * r * r + 2 * x * y * k)
    eq(1 - 3 * r * r - 2 * r ** 3, (1 + r) ** 2 * (1 - 2 * r))
    for sg in (-1, 1):
        H = z.Matrix([[2, sg * z.sqrt(2 * z.sqrt(13) - 5)], [sg * z.sqrt(2 * z.sqrt(13) - 5), z.sqrt(13) - 2]])
        eq(H.det(), 1)
        eq(z.trace((H - H.inv()) ** 2), 18)
    eq(z.diff(a / s + c * s, s), c - a / s ** 2)
    eq((9 + 2 * -z.Rational(13, 4) * s + s * s).subs(s, 2), 0)
    return _assertions6

def round6_chapter_6():
    _assertions6 = 0

    def _check6(value, key):
        nonlocal _assertions6
        assert bool(value), key
        _assertions6 += 1
    import sympy as S
    from itertools import combinations, permutations
    M = S.Matrix
    eye = S.eye
    x = S.symbols('x')
    n = 0

    def ck(q):
        nonlocal n
        _check6(q, None)
        n += 1
    D = M([[S.expand(((x + a) ** i - (-x + a) ** i) / 2).coeff(x, k) for i in range(6)] for a in (0, 1) for k in (1, 3, 5)])
    ck(D.rank() == 5)
    ck(D[2, :] == D[5, :])
    ck(D.nullspace() == [eye(6)[:, 0]])
    ck(D.col_join(eye(6)[0, :]).rank() == 6)
    A = M([[1, -1], [1, 1]])
    e = eye(2)[:, 0]
    ck(A * M([1, 2]) == M([-1, 3]))
    ck(all(((A ** k * e)[1] != 0 for k in (1, 2, 3))))
    ck(A ** 4 == -4 * eye(2))
    for a in range(3):
        for b in range(3):
            for c in range(3):
                for d in range(3):
                    A = M([[a, b], [c, d]])
                    if A.det():
                        ck(all((i >= 0 for i in A.inv())) == (a * d != 0 and b == c == 0 or (b * c != 0 and a == d == 0)))
    G = S.diag(1, 0)
    A = G
    ck(A.T * G * A == G and A.rank() == 1)
    for h in range(-3, 4):
        for j in range(-3, 4):
            A = M([[1, 0], [h, j]])
            ck(A.T * G * A == G and (A.det() != 0) == (j != 0))
    for k in range(1, 6):
        rows = eye(k).col_join(eye(k))
        ck(all((rows[list(i), :].rank() == k for i in combinations(range(2 * k), 2 * k - 1))))
        for j in range(k):
            ck(rows[[s for s in range(2 * k) if s % k != j], :].rank() == k - 1)
        for m in (S.ones(1, k), S.zeros(1, k)):
            B = eye(k).col_join(m)
            ck(all((B[list(i), :].rank() == k for i in combinations(range(k + 1), k))) == all(m))
    return _assertions6

def round6_chapter_extra1():
    _assertions6 = 0

    def _check6(value, key):
        nonlocal _assertions6
        assert bool(value), key
        _assertions6 += 1
    from fractions import Fraction as F
    from itertools import product
    want = {(F(2 * d % 5, 5), F(d, 5), F(0)) for d in range(5)}
    A = [[2, 1, 3], [1, 3, 2], [4, 2, 1]]
    for m in [25, 125]:
        got = set()
        for a, b, c in product(range(5), range(m), range(5)):
            x = (F(a, 5), F(b, m), F(c, 5))
            if all((sum((p * q for p, q in zip(row, x))).denominator == 1 for row in A)):
                got.add(x)
        _check6(got == want, None)
    return _assertions6

def round6_chapter_extra2():
    _assertions6 = 0

    def _check6(value, key):
        nonlocal _assertions6
        assert bool(value), key
        _assertions6 += 1
    from sympy import Matrix, eye, zeros, diag, Rational
    from itertools import product
    for n in range(2, 6):
        S = zeros(n)
        P = zeros(n)
        P[0, 0] = 1
        for j in range(n):
            S[(j + 1) % n, j] = 1

        def data(A):
            return list(A * S - S * A) + list(A * P - P * A) + [A.trace()]
        cols = [Matrix(data(Matrix(n, n, lambda i, j: int((i, j) == (a, b))))) for a, b in product(range(n), repeat=2)]
        _check6(Matrix.hstack(*cols).rank() == n * n, None)
        for D, sl in [(eye(n), slice(0, -1)), (S, None), (diag(1, -1, *[0] * (n - 2)), None)]:
            d = data(D)
            if sl:
                _check6(not any(d[sl]), None)
            elif D == S:
                _check6(not any(d[:n * n] + d[-1:]), None)
            else:
                _check6(not any(d[n * n:]), None)
    A = Matrix([[0, 1], [0, 0]])
    B = diag(0, 1)
    _check6(A * B == A and B * A == zeros(2) and (B ** 2 == B), None)
    cc = 0
    for u, v, w in product(range(4), repeat=3):
        x, y, z = map(lambda a: Rational(a, 4), (u, v, w))
        M = 2 * eye(3) + Matrix([[0, x, z], [0, 0, y], [0, 0, 0]])
        cc += all((a.is_Integer for a in [*M ** 2, *M ** 3]))
    _check6(cc == 28, None)
    T = Matrix([[1, 1, 0, 0], [0, 0, 1, 1]])
    S = eye(4)
    S.row_swap(1, 2)
    _check6(T * S ** 2 == T and (T * S)[:, 0] != (T * S)[:, 1], None)
    for d in product((-1, 0, 1), repeat=3):
        for e in product((-1, 0, 1), repeat=3):
            ok = any((sum((a * b for a, b in zip(d, x))) == sum((max(a, 0) for a in d)) and sum((a * b for a, b in zip(e, x))) == sum((max(a, 0) for a in e)) for x in product((0, 1), repeat=3)))
            _check6(ok == all((a * b >= 0 for a, b in zip(d, e))), None)
    return _assertions6

def round6_chapter_root():
    _assertions6 = 0

    def _check6(value, key):
        nonlocal _assertions6
        assert bool(value), key
        _assertions6 += 1
    import sympy as s
    t, v = s.symbols('t v', real=True, nonzero=True)
    for radical, target in [(t ** 4 * v ** 2 + (1 + t * v) ** 2, t * t * (1 + t * t) * (v + 1 / (t * (1 + t * t))) ** 2 + t * t / (1 + t * t)), (t * t * v * v + (1 + t * t * v) ** 2, t * t * (1 + t * t) * (v + 1 / (1 + t * t)) ** 2 + 1 / (1 + t * t))]:
        _check6(s.simplify(radical - target) == 0, None)
    for x in [s.Rational(1, n) for n in (-5, -3, -2, -1, 1, 2, 3, 5)]:
        pa = -1 / (x * (1 + x * x))
        pb = -1 / (1 + x * x)
        _check6(s.simplify((x ** 2 * pa) ** 2 + (1 + x * pa) ** 2 - x * x / (1 + x * x)) == 0, None)
        _check6(s.simplify((x * pb) ** 2 + (1 + x * x * pb) ** 2 - 1 / (1 + x * x)) == 0, None)
    return _assertions6


def _wrapper7_a():
    from fractions import Fraction as F
    from itertools import combinations,product
    from collections import Counter
    def mm(A,B):
     return [[sum(x*y for x,y in zip(a,b)) for b in zip(*B)] for a in A]
    def eye(n):return [[int(i==j) for j in range(n)] for i in range(n)]
    def round7_a():
     C=Counter()
     def ck(k,v):
      assert v,k
      C[k]+=1
     # Four path determinants computed from the two-term continuant recurrence.
     def K(seq):
      left,right=0,1
      for x in seq:left,right=right,x*right+left
      return right
     fits=[]
     for b,c in product(range(1,31),repeat=2):
      q=K((b,c))
      for a in range(1,31):
       if K((a,b,c))!=30:continue
       for d in range(1,69):
        if K((b,c,d))==68 and 150<K((a,b,c,d))<160:fits.append((a,b,c,d))
     ck('1-TK003',fits==[(2,3,4,5)])
     # Invert M(t) by exact Gauss-Jordan elimination, without the printed inverse formula.
     U=(1,2,-1);V=(2,-1,3)
     def M(t):return [[int(i==j)+t*U[i]*V[j] for j in range(3)] for i in range(3)]
     def inv(A):
      n=len(A); H=[a+e for a,e in zip(A,eye(n))]
      for i in range(n):
       pivot=next((j for j in range(i,n) if H[j][i]),None)
       if pivot is None:return
       H[i],H[pivot]=H[pivot],H[i]; H[i]=[F(x,H[i][i]) for x in H[i]]
       for j in range(n):
        if j!=i:H[j]=[x-H[j][i]*y for x,y in zip(H[j],H[i])]
      return [h[n:] for h in H]
     def accepts(A):return A is not None and all(F(1,2)<A[i][i]<F(3,2) for i in range(3))
     pts=[F(j,36) for j in range(-18,19)]
     for t in pts:
      G=inv(M(t)); ck('2-TK002',accepts(G)==(F(-1,3)<t<F(1,9)))
      if not accepts(G):continue
      for s in pts:
       ck('2-TK002',accepts(mm(G,M(s)))==(F(1,2)<(1-3*s)/(1-3*t)<F(3,2)))
     for a,b in combinations(pts,2):
      L,U0=1-3*b,1-3*a
      if F(2,3)<=L and U0<=2 and 2*U0<=3*L:
       ck('2-TK002',b-a<=F(2,9) and ((b-a==F(2,9))==((a,b)==(F(-1,3),F(-1,9)))))
     # The two polynomial branches compared with multiplication on integer representatives.
     for a,b,c,d in product(range(-3,4),repeat=4):
      B=[[0,a,b],[0,1,0],[0,c,d]]
      ck('2-PD003',(mm(B,B)==B)==((d==0 and b==0) or (d==1 and c==0)))
     # Explicit shift matrix and simultaneous coordinate classes.
     for n in range(2,15):
      S=[[int(i==(j+1)%n) for j in range(n)] for i in range(n)]
      seen=set()
      for k in range(n):
       D=[[int((i-j)%n==k) for j in range(n)] for i in range(n)]
       ck('2-PD005',mm(S,D)==mm(D,S))
       if any(D[i][n-1-i] for i in range(n)):seen.add(k)
      ck('2-PD005',len(seen)==(n if n%2 else n//2))
      if n%2==0:ck('2-PD005',(set(range(n))-seen)==set(range(0,n,2)))
     # Enumerate each word once and multiply its elementary shear factors directly.
     freq=Counter();wit=[];I=eye(4);A={}
     for j,L in enumerate('PQR'):
      J=[r[:] for r in I];J[j][j+1]=1;A[L]=J
     for r in range(8):
      for q in combinations([j for j in range(8) if j!=r],3):
       word=''.join('R' if j==r else 'Q' if j in q else 'P' for j in range(8))
       mat=eye(4)
       for l in word:mat=mm(mat,A[l])
       if mat[0][2]==6:
        freq[mat[0][3]]+=1
        if mat[0][3]==4:wit.append(word)
     ck('2-JS008',dict(freq)=={0:16,1:3,2:8,3:3,4:1,6:9})
     ck('2-JS008',wit==['PPQQRQPP'])
     return dict(C)
    return round7_a

def _wrapper7_b():
    import itertools
    from sympy import Matrix, eye, symbols, simplify, factor, Rational, zeros
    def round7_b():
        n=0
        def check(cond):
            nonlocal n
            assert cond
            n+=1
        t,u=symbols('t u'); a=t*(t-1)
        Y=Matrix([[0,a,1,t],[-a,0,t,1],[-1,-t,0,u],[-t,-1,-u,0]])
        S=Matrix([[1,0,0,0],[1,0,1,0],[0,1,0,0],[0,1,0,1]])
        X=S.T.inv()*Y*S.inv(); h=a*u+t*t-1
        check(simplify(X*S[:,0]-Matrix([1,-1,t-a,-t]))==zeros(4,1))
        check(simplify(X*S[:,1]-Matrix([a+t,-t,1,-1]))==zeros(4,1))
        check(X[1,3]==u); check(Y+Y.T==zeros(4))
        check(simplify(Y[1,:]-t*Y[0,:]-a*Y[2,:]-Matrix([[0,0,0,-h]]))==zeros(1,4))
        check(simplify(Y[3,:]+u*Y[0,:]-t*Y[2,:]-Matrix([[0,h,0,0]]))==zeros(1,4))
        check(factor(Y.det()-h**2)==0)
        qset={Rational(i,4) for i in range(-14,15)}
        for q in qset:
            vv={Rational(i,4) for i in range(-4,5)}
            if q:vv.add(-1-1/q)
            feasible=set()
            for v in vv:
                rr=Y.subs({t:q,u:v}).rank()
                check(rr==(2 if (q-1)*(q*v+q+1)==0 else 4))
                if abs(v)<=1 and rr==2:feasible.add(v)
            check(bool(feasible)==(q<=-Rational(1,2) or q==1)); check((len(feasible)>1)==(q==1))
        U=Matrix([1,0,1]); V=Matrix([0,1,1]); A=Matrix.hstack(U,V,U+V)
        for k in qset-{0}:
            B=Matrix.hstack(U,V,k*(U+V))
            check(B.rank()==2);check(A.row_join(B).rank()==2)
            check(B*Matrix([0,0,1/k])==U+V)
            check(B.nullspace()==[Matrix([-k,-k,1])])
            check((B.rref()[0]==A.rref()[0])==(k==1))
        e,f,g=(eye(3)[:,i] for i in range(3))
        for q in qset:
            M=Matrix.hstack(e,f,e+f,g,e+q*f+g)
            check(sum(M[:,I].det()!=0 for I in itertools.combinations(range(5),3))==9-int(q in {0,1}))
        # Signed coordinate check: exact finite sample, not a substitute for the proof.
        coords=list(itertools.product((-1,0,1),repeat=3))
        coords.remove((0,0,0)); cs=[Matrix(x) for x in coords]
        adj={i:{j for j in range(i+1,len(cs)) if cs[i].dot(cs[j])<=0} for i in range(len(cs))}
        seen6=0
        def extend(clique,tail):
            nonlocal seen6
            check(len(clique)<=6)
            if len(clique)==6:
                seen6+=1
                for i in clique:
                    check(sum(cs[i].cross(cs[j])==zeros(3,1) for j in clique if j!=i)==1)
                for i,j in itertools.combinations(clique,2):
                    check(cs[i].cross(cs[j])==zeros(3,1) or cs[i].dot(cs[j])==0)
            for i in tail:extend(clique+[i],tail & adj[i])
        extend([],set(range(len(cs))))
        check(seen6>0)
        return n
    return round7_b

def _wrapper7_c():
    from fractions import Fraction as Q
    from itertools import product
    import sympy as S
    from math import comb
    from collections import Counter
    from functools import reduce

    def round7_c(ck):
        # enumerate all signed closed paths in the finite cyclic angle group, then independently compare every Gram entry, using equality of cos via residues up to sign
        for den in range(3,26):
            for num in range(1,den//2+1):
                from math import gcd
                if 2*num==den or gcd(den,num)!=1: continue
                tables=Counter()
                for w in product((-1,1),repeat=6):
                    vs=[0]
                    for sign in w:vs.append((vs[-1]+sign*num)%den)
                    if vs[-1]:continue
                    vs.pop()
                    key=tuple(min((a-b)%den,(b-a)%den) for i,a in enumerate(vs) for b in vs[:i])
                    tables[key]+=1
                ck('5-TK018',set(tables.values())=={2} and len(tables)=={3:11,4:16,6:11}.get(den,10))
        # Verify every Gram-based PSD pair in a bounded family, including singular sums, complementing and coincident kernels
        v=[S.Matrix([i,j]) for i,j in [(1,0),(0,1),(1,1),(1,-1),(2,1)]]
        Z=S.zeros(2)
        Ds=[Z,S.eye(2),S.diag(2,3)]+[u*u.T for u in v]
        for A,B in product(Ds,repeat=2):
            C=A+B
            KA=S.Matrix.hstack(*A.nullspace(),*B.nullspace()) if A.nullspace() or B.nullspace() else S.zeros(2,0)
            for x in [S.Matrix([0,0]),*v]:
                sol=C.gauss_jordan_solve(B*x)[0]
                sol=sol.subs({s:0 for s in sol.free_symbols})
                y=x-sol
                E=(sol.T*A*sol+y.T*B*y)[0]
                ck('5-ZM009',A*sol==B*y and E>=0 and ((E==0)==(KA.rank()==KA.row_join(x).rank())))
                ck('5-ZM009',len(C.nullspace())==2-A.col_join(B).rank())
                for h in v[:3]:
                    actual=((sol+h).T*A*(sol+h)+(y-h).T*B*(y-h))[0]
                    ck('5-ZM009',actual-E==(h.T*C*h)[0])
        x,y=S.symbols('x y')
        p0=S.symbols('b s e t d w')
        p=sum(a*x**j for j,a in enumerate(p0))
        v=S.expand((p.subs(x,1+y)-p.subs(x,1-y))/2)
        h,k,m=[v.coeff(y,j) for j in (1,3,5)]
        b,s,e,t,d,w=p0
        ck('6-TK003',m==w and S.expand((k-t-10*w)/4-d)==0 and S.expand((h-s-3*t-5*w-4*d)/2-e)==0)
        for a,b,k in [(1,0,1),(0,1,1),(3,4,5),(5,-12,13)]:
            for det,tx,ty,g in product((-1,1),(-2,0,2),(-1,1),(-3,0,2)):
                T=S.Matrix([[Q(a,k),Q(-det*b,k),0],[Q(b,k),Q(det*a,k),0],[tx,ty,g]])
                G=S.diag(1,1,0)
                ck('6-PD004',T.T*G*T==G and (T.rank()==3)==(g!=0))
                for target in [S.Matrix([0,0,1]),S.Matrix([Q(3,5),Q(4,5),0])]:
                    ok=T.rank()==T.row_join(target).rank()
                    if g: ck('6-PD004',ok and (T.inv()*target).dot(G*(T.inv()*target))==target.dot(G*target))
                    elif target[:2]==[0,0]: ck('6-PD004',not ok)
    return round7_c

def _wrapper7_extra():
    from fractions import Fraction as F
    from itertools import product

    def round7_extra(ck):
        for a,b,c in product(range(-2,3),repeat=3):
            for h,k in [(1,0),(0,1),(1,1),(1,-2)]:
                # exact parameterization x=x0+t*(-k,h); positivity of the restricted univariate quadratic
                r=h*h+k*k
                x,y=F(h,r),F(k,r)
                p,d=-k,h
                q=lambda u,v:a*u*u+2*b*u*v+c*v*v
                A=q(p,d); B=2*(a*x*p+b*(x*d+y*p)+c*y*d); C=q(x,y)
                passes=(A>0 and B*B<4*A*C) or (A==0 and B==0 and C>0)
                det=a*c-b*b
                psd=a>=0 and c>=0 and det>=0
                # h lies in the column space iff inner product with every kernel direction is zero
                if det: annihilates=True
                elif (a,b)!=(0,0): annihilates=a*k-b*h==0
                elif (b,c)!=(0,0): annihilates=b*k-c*h==0
                else: annihilates=False
                ck('5-PD006',passes==(psd and annihilates))
    return round7_extra

def round7_checks():
    from fractions import Fraction as Q
    from itertools import product
    counts=Counter()
    def check7(k,condition):
        assert condition, k
        counts[k]+=1
    def area2(p,a,b):
        x,y = a[0]-p[0],a[1]-p[1]
        z,t = b[0]-p[0],b[1]-p[1]
        return abs(x*t-y*z)/2
    corners=[(0,0),(2,0),(2,2),(0,2)]
    for a,b in product(range(25),repeat=2):
        point=(Q(a,12),Q(b,12))
        v,*other=[area2(point,corners[i],corners[(i+1)%4]) for i in range(4)]
        square=sum(x*x for x in other)
        w2=(2-v)**2
        match_left=max(0,square-4)<=w2<=min(4,square-2)
        check7('1-XZ006',v==point[1] and 2<=square<=8 and match_left)
        check7('1-XZ006',(w2==max(0,square-4)) == ((b==24 and square<=4) or (a in (0,24) and square>=4)))
        check7('1-XZ006',(w2==min(4,square-2)) == ((a==12 and square<=6) or (b==0 and square>=6)))
    import sympy as sp
    for l,k in product(range(-10,11),repeat=2):
        base=sp.Matrix([[l,4,1],[0,3,0]])
        m=base.copy()
        m[:,0]+=3*m[:,1]
        m[:,1]-=2*m[:,2]
        m[:,0]-=3*m[:,1]
        for rv in ([Q(k,l+6)] if l!=-6 else [0,1,-4]):
            mm=m.copy()
            mm[:,2]+=rv*m[:,0]
            delta=mm-base
            check7('2-XZ004',delta[:,0]==sp.Matrix([6,0]) and delta[:,1]==sp.Matrix([-2,0]))
            check7('2-XZ004',(delta[:,2]==sp.Matrix([k,0]))==(l!=-6 or k==0))
    for a,b in product(range(-5,6),repeat=2):
        A=sp.Matrix([[1,1,0,0],[1,1+a,1,0],[0,a,b,1],[1,1+a+b,1+b*b,b]])
        d=sp.Matrix([0,1,2,1+b*b]); rank=A.rank()
        check7('3-TK014',rank==(3 if b==0 or a==1 else 4))
        check7('3-TK014',(A.row_join(d).rank()==rank)==(a!=1 or b in (0,2)))
        if rank==4:check7('3-TK014',(A.inv()*d)[1]==Q(b-2,1-a))
    res=_wrapper7_a()()
    _wrapper7_c()(check7)
    _wrapper7_extra()(check7)
    return (sum(res.values()),_wrapper7_b()(),sum(counts[k] for k in ('5-TK018','5-ZM009','6-TK003','6-PD004','5-PD006')),sum(counts[k] for k in ('1-XZ006','2-XZ004','3-TK014')))


def _w8_13():
    from itertools import product,combinations
    from fractions import Fraction as F
    from math import isqrt
    def run(ck):
     def det3(A):
      (a,b,c),(d,e,f),(g,h,i)=A
      return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
     grid=[F(i,32) for i in range(33)]
     for a,b in product(grid,repeat=2):
      D=det3(((a,1,0),(1,2,1),(0,1,b)))
      ck('1-XZ013',2*D+1==4*(a-F(1,2))*(b-F(1,2)))
     for den in range(4,36):
      for i in range((den+3)//4,den//2+1):
       r=F(i,den)
       for e,f in product([-1,1],repeat=2):
        a,b=F(1,2)+e*r,F(1,2)+F(f,16)/r; t=a+b
        ck('1-XZ013',0<=a<=1 and 0<=b<=1 and (F(3,8)<=t<=F(1,2) or F(5,8)<=t<=F(11,8) or F(3,2)<=t<=F(13,8)))
        ck('1-XZ013',(a==b)==(t in (F(1,2),F(3,2))))
     vs=[(F(x,5),F(y,5)) for x,y in [(3,4),(4,3),(3,-4),(4,-3),(-3,-4),(-4,3),(5,0),(0,5)]]
     for v in product(vs,repeat=3):
      D=det3(tuple((x*x,2*x*y,y*y) for x,y in v))
      B=[x*w-y*z for (x,y),(z,w) in combinations(v,2)]
      ck('1-JS010',D==2*B[0]*B[1]*B[2] and 16*D*D<=27)
     triples=set()
     for a,b in product(range(-5,12),range(-12,13)):
      c=6-a
      # Use matrix determinant after adjoining the probe and independently test normalized directions.
      def probe(s,t):
       return det3(((1,0,1),(0,1,t),(0,0,a*s*s+b*s*t+c*t*t)))
      ok=(a>0 and c>0 and b*b<4*a*c)
      if ok: triples.add((a,b,c))
      for s,t in [(-1,0),(0,1),(1,1),(-b,2*a)]:
       if not(s or t):continue
       ck('3-TK006',probe(s,t)==a*s*s+b*s*t+c*t*t and (not ok or probe(s,t)>0))
     ck('3-TK006',len(triples)==51)
     ck('3-TK006',sorted(sum(aa==a for aa,b,c in triples) for a in range(1,6))==[9,9,11,11,11])
     for t in range(-5,6):
      states=[(x,y,(x,y,x+y,x+t*y)) for x,y in product(range(-2,3),repeat=2)]
      amb_state=False;amb_sum=False
      for (x,y,R),(u,v,Q) in combinations(states,2):
       if sum(a!=b for a,b in zip(R,Q))<=2:
        amb_state=True
        if x+y!=u+v:amb_sum=True
      ck('3-XZ001',amb_state==(t in (0,1)) and amb_sum==(t==0))
    return run

def _w8_26():
    def run(ck):
        import sympy as S
        from itertools import product, combinations_with_replacement
        from math import gcd
        for a,b,t in product((-1,0,2),(-2,0,3),(-2,1,2)):
            A=S.Matrix([[0,a],[1,0]]); B=S.Matrix([[b,1],[0,0]])
            u=S.Matrix([1,-2]);w=S.Matrix([2,1]);M=S.eye(2).row_join(A).col_join(B.row_join(B*A+t*S.eye(2)))
            ck('2-TK003',M.inv()*u.col_join(B*u+t*w)==(u-A*w).col_join(w))
            k=S.Matrix([1,-2])
            faulty=M.inv()*u.col_join(B*u+t*w+k)
            ck('2-TK003',t*(faulty[2:4,0]-w)==k)
        x,y,z,p,q,r=S.symbols('x y z p q r')
        U=S.Matrix([[1,x,p,r],[0,-1,y,q],[0,0,1,z],[0,0,0,-1]])
        T=U*U
        ck('2-TK008',S.expand(z*T[0,2]-x*T[1,3]-2*T[0,3])==0)
        for a,b in product(range(-6,7),repeat=2):
            v=a*a+b*b
            if not v:continue
            z=S.Rational(4*a,v);x=S.Rational(-4*b,v)
            y=S.Integer(3);r=S.Integer(-2)
            U=S.Matrix([[1,x,(a-x*y)/2,r],[0,-1,y,(y*z-b)/2],[0,0,1,z],[0,0,0,-1]])
            T=U**2
            ck('2-TK008',bool(x*x+z*z<=1)==(v>=16) and (T[0,2],T[1,3],T[0,3])==(a,b,2))
        for m,n in combinations_with_replacement(range(1,15),2):
            a,b=m,n
            while a!=b:
                if a>b:a-=b
                else:b-=a
            d=gcd(m,n)
            ck('2-PD002',a==d)
            if d>1:
                # exact multiples of pi measure rotation; symmetry iff angle is 0 mod pi
                ck('2-PD002',S.Rational(m,d).is_integer and S.Rational(n,d).is_integer and not S.Rational(1,d).is_integer)
        for n in range(2,7):
            for h in combinations_with_replacement((-2,-1,1,2),n):
                A=S.zeros(n)
                for i,v in enumerate(h):
                    A[i,i]=-S.Rational(1,v);A[i,(i+1)%n]=S.Rational(1,v)
                for j in (1,2,3):
                    ck('6-TK004',(A**j).rank()==(n-2 if sum(h)==0 and j>=2 else n-1))
        X=S.symbols('X')
        for n in range(2,8):
            for a,b in product((-1,1),(-2,0,3)):
                D=lambda p: (S.sympify(p).subs(X,a*X+b)-p).expand()
                ck('6-ZM004', (S.degree(D(X**n),X)<n)==(a**n==1))
                for i in range(n+1):
                    p=1+X**i;q=2+X**(n-i)
                    ck('6-ZM004',(D(p*q)-p*D(q)-q*D(p)-D(p)*D(q)).expand()==0)
    return run

def _w8_4():
    def run(ck):
        from itertools import permutations, combinations
        from fractions import Fraction as Q
        import sympy as S
        for q in sorted({Q(i,j) for i in range(-5,6) if i for j in range(1,4)}):
            t=S.Rational(q.numerator,q.denominator)
            a,b,c=[S.eye(3)[:,i] for i in range(3)]
            F=S.Matrix.hstack(a,b,c,(a+b)/t-c)
            counts=[0,0]
            for v in permutations(range(4)):
                V=F[:,v]
                T=V[:,:3]
                good=T*F==V
                if good:
                    ck('4-JS013',T.det() in (-1,1))
                    counts[0]+=1;counts[1]+=int(bool(T.det()>0))
            ck('4-JS013',counts==([24,12] if t==-1 else [8,4] if t==1 else [4,2]))
        for j in range(-12,13):
            t=S.Rational(j,4)
            a,b,c=[S.eye(3)[:,i] for i in range(3)];d=a+t*b-c
            ranks=[S.Matrix.hstack(*group).rank() for group in ((a+d,b-d,c),(a+c,b+c,d),(a+b,a-c,c),(a-c,d-b,a+b))]
            ck('4-XZ005',ranks==[2 if t==2 else 3,2 if t==-2 else 3,3,2 if t==1 else 3])
            a,b=S.eye(2)[:,0],S.eye(2)[:,1]
            c=a+2*b;d=b+t*c
            for h in (-2,0,1,2):
                target=a+h*b
                B=[S.Matrix.hstack(*cols) for cols in combinations((a,b,c,d),2)]
                has=all(M.rank()==M.row_join(target).rank() for M in B)
                unique=all(M.rank()==2 for M in B)
                ck('4-JS004',has==bool(t!=0 and (2*t!=-1 or h==0)))
                ck('4-JS004',unique==bool(t!=0 and 2*t!=-1))
    return run

def _w8_5():
    def run(ck):
        from itertools import product,combinations
        from math import prod
        import sympy as s
        for b in product(range(4),repeat=4):
            limit=min(b[0]+b[2],b[1]+b[2],b[1]+b[3])
            x,z=min(b[:2]),min(b[2:]); y=min(b[1]-x,b[2]-z)
            best=0
            for lengths in product(range(4),repeat=3):
                i,j,k=lengths
                if i<=b[0] and i+j<=b[1] and j+k<=b[2] and k<=b[3]: best=max(best,i+j+k)
            ck('5-ZM011',best==limit==x+y+z and 0<=y and x+y<=b[1] and y+z<=b[2])
        for A in [s.eye(2),s.Matrix([[2,1],[1,3]]),s.Matrix([[3,-1],[-1,2]])]:
            for i,j in product(range(-2,3),repeat=2):
                if i==j==0:continue
                b=s.Matrix([i,j]); v=A.inv()*b; h=(b.T*v)[0]
                for d in (-2,0,3):
                    C=A.row_join(b).col_join(b.T.row_join(s.Matrix([[h+d]])))
                    U=s.eye(3); U[:2,2]=-v
                    ck('5-ZM004',U.T*C*U==s.diag(A,d) and C.rank()==2+bool(d))
        S=s.Matrix([[0,0,s.Rational(1,6)],[2,0,0],[0,3,0]])
        for a,b,c in product(range(-2,3),repeat=3):
            g=0 if a==b==c==0 else 1 if a==b==c else 2 if a+b+c==0 else 3
            ck('5-TK005',(a*s.eye(3)+b*S+c*S**2).rank()==g)
        for t,b in product([s.Integer(-2),s.Integer(0),s.Integer(1),s.sqrt(2),-s.sqrt(2)],range(-2,3)):
            A=s.Matrix([[t,2,0,0],[2,b,3,0],[0,3,0,1],[0,0,1,t/2]])
            cols=(A-t*s.eye(4))[:,[0,2,3]]
            ck('5-TK011',(cols.rank()==2)==(t*t==2))
            if t*t==2:
                w=s.Matrix([3,0,-2,-2*t])
                ck('5-TK011',A*w==t*w)
        pairs=list(combinations(range(4),2)); locations=[(i,i) for i in range(4)]+pairs; counts=[0,0,0]
        for m in (2,3,4):
          for support in combinations(locations,m):
            if sum(1 if i==j else 2 for i,j in support)!=4:continue
            for signs in product((-1,1),repeat=m):
                A=s.zeros(4)
                for (i,j),v in zip(support,signs):A[i,j]=A[j,i]=v
                if A.trace() or not A.det(): continue
                counts[sum(i!=j for i,j in support)]+=1
        ck('5-TK014',counts==[6,24,12])
        X,Y=(2,2,11,21),(1,6,7,22)
        f=lambda t:(sum(t),sum(i*i for i in t),prod(t))
        ck('5-PD017',f(X)==f(Y)==(36,570,924) and sorted(X)!=sorted(Y))
        z=s.symbols('z')
        for a,b,c in product(range(1,5),repeat=3):
            p,q,r=f((a,b,c))
            ck('5-PD017',s.expand((z-a)*(z-b)*(z-c))==z**3-p*z*z+((p*p-q)//2)*z-r)
    return run

def round8_checks():
    c=Counter()
    def ck(k,cond):
        assert k in rows and bool(cond),k
        c[k]+=1
    _w8_13()(ck)
    _w8_26()(ck)
    _w8_4()(ck)
    _w8_5()(ck)
    return c


def _wrapped9_n9c1():
    def run(ck):
     import sympy as s
     import random,itertools
     R=random.Random(41009); M=s.Matrix
     for k in range(20):
      B=s.eye(4) if k==0 else M(4,4,lambda i,j:R.randint(-3,3))
      a,u,w,v=[B.row(i) for i in range(4)]
      b=a+6*u;c=a+u-v+2*w;d=c+10*v
      ck('1-TK005',all(int(i)%4==0 for i in a+b-c-d) and M.vstack(a,b,c,d).det()==120*B.det())
     x=s.symbols('x');P=(x+1)*(x-1)*(x-4)
     def D(k):return M([[x,0,s.sqrt(2)],[0,x-2,s.sqrt(3)],[s.sqrt(2),s.sqrt(3),x-k]]).det()
     ck('1-XZ009',s.expand(D(2)-P)==0)
     Q=s.Poly(D(3),x)
     ck('1-XZ009',Q.count_roots(-s.oo,0)==Q.count_roots(1,2)==Q.count_roots(2,s.oo)==1)
     for n in (1,3,5):
      for k in range(8):
       B=M(n,n,lambda i,j:R.randint(-2,2));A=B-B.T
       u,v=[M(n,1,lambda i,j:R.randint(-2,2)) for _ in range(2)]
       a,b=R.randint(-3,3),R.randint(-3,3)
       ck('1-PD003',(A+a*u*v.T+b*v*u.T).det()==(a+b)*(A+u*v.T).det())
     ts={s.Rational(k,36) for k in range(145)}|{s.Rational(8,11),s.Rational(8,9)}
     for t in ts:
      pts=set();rim=set()
      for e,f in itertools.product((-1,1),repeat=2):
       d=1+2*e+f*t
       if not d:continue
       x,y=8*e/d,2*f*t/d
       test=(x-2)**2+(y-1)**2-5
       if test<=0:pts.add((x,y))
       if test==0:rim.add((x,y))
      ck('1-JS012',len(pts)==(1 if not t or s.Rational(8,11)<t<s.Rational(8,9) else 2) and len(rim)==int(t in (s.Rational(8,11),s.Rational(8,9))))
    return run

def _wrapped9_n9c3():
    from fractions import Fraction as F
    from itertools import product,combinations
    import sympy as s
    def run(ck):
     p='3-TK006'
     good={(d-6,36//d-6) for d in range(-36,37) if d and 36%d==0}
     ck(p,len(good)==18)
     for a,b in list(good)+list(product(range(-4,5),repeat=2)):
      w=[2,-3,a,b]; E=s.zeros(4)
      for i in range(4): E[i,i]=w[i]; E[i,(i+1)%4]=-w[i]
      D=s.Matrix([list(E.row(i)-E.row(3)) for i in range(3)])
      ck(p,(D.rank()==2)==((a,b) in good))
     p='3-XZ001'
     for i in range(-11,12):
      t=F(i,12); col=[2,3,4+t,6-t]; rows=[[0,0,0,4],[2,0,1+t,2-t],[0,3,3,0]]
      ck(p,list(map(sum,rows))==[4,5,6] and list(map(sum,zip(*rows)))==col and sum(v>0 for r in rows for v in r)==6)
      opt=[]
      for assign in product(range(3),repeat=3):
       rem=[4,5,6]
       for j,k in enumerate(assign):rem[k]-=col[j]
       if rem[2]==0 and min(rem[:2])>0 and sum(rem)==col[3]:opt.append(assign)
      ck(p,len(opt)==(2 if i==0 else 0))
     p='3-PD003'
     for vals in product((-1,0,1),repeat=4):
      A=s.Matrix(2,2,vals); U=A**2; V=A**3
      if U.rank()!=V.rank():continue
      L=V.columnspace()+U.nullspace(); ck(p,len(L)==2 and s.Matrix.hstack(*L).rank()==2)
     p='3-ZM003'
     for cols in product(range(3),repeat=4):
      A=s.Matrix([[1 for x in cols],list(cols)])
      N=A.nullspace(); K=s.Matrix.hstack(*N)
      for J in combinations(range(4),3):
       I=[i for i in range(4) if i not in J]; ck(p,(A[:,I].rank()==A.rank())==(K[list(J),:].rank()==3))
     A=s.Matrix([[1,1,1]]);ck(p,all(A[:,[i]].rank()==A.rank() for i in range(3)) and A.nullspace()[0][0]!=0)
    return run

def _wrapped9_n9c4():
    from fractions import Fraction as F
    from itertools import combinations,product
    def run(ck):
     for n in range(-4,23):
      y=F(9-n,4); z2=4-y*y
      ck('4-TK015',(z2>0)==(2<=n<=16) and 1+(y-2)**2+z2==n)
     for i in range(51):
      t=F(i,50); x,y=1+t,2-t
      u,v=x/4,y/6; w=1-u-v
      ck('4-XZ009',min(w,u,v)>=F(1,6) and (min(w,u,v)==F(1,6))==(t==1) and 4*u==x and 6*v==y)
     for t in range(-4,5):
      for a,b,c,d in product(range(-2,3),repeat=4):
       ok=(a+c==0 and b+c*t+d==0)
       exp=(a==-c and ((c!=0 and t==F(-b-d,c)) or (c==0 and b==-d)))
       ck('4-JS012',ok==exp)
     for s,t in product(range(-6,7),repeat=2):
      y=(s,t,s+t,s-t)
      for i,j in combinations(range(4),2):
       ck('4-PD009', (y[i]==y[j]==0)==(s==t==0))
     for i,j in combinations(range(4),2):
      rows=[(1,0),(0,1),(1,1),(1,-1)]
      a,b=rows[i];c,d=rows[j]; det=a*d-b*c
      s,t=F(-b,det),F(a,det)
      ck('4-PD009',a*s+b*t==0 and c*s+d*t==1)
    return run

def _wrapped9_n9c5():
    def run(ck):
        from itertools import permutations,product,combinations
        from fractions import Fraction as F
        from math import comb
        import sympy as S
        count=0; traces=[]
        for p in permutations(range(4)):
            for signs in product((-1,1),repeat=4):
                M=S.zeros(4)
                for i in range(4): M[i,p[i]]=signs[i]
                if M==M.T and list(M.diagonal()).count(0)==2 and M.det()==1:
                    count+=1;traces.append(M.trace())
        ck('5-TK014',count==24 and set(traces)=={0})
        b,c,s=S.symbols('b c s',real=True)
        M=S.Matrix([[2,b],[b,5]]);u=S.Matrix([c,s]);v=S.Matrix([-s,c])
        ck('5-TK021',S.expand((u.T*M*u-v.T*M*v)[0])==-3*c**2+4*b*c*s+3*s**2)
        ck('5-TK021',M.det()==10-b**2 and 10-F(7,4)==F(33,4))
        for n in range(3,9):
            for k in range(2,n):
                M=S.Matrix(n,n,lambda i,j: 1 if i==j else (i+j)%5-2)
                x=S.Matrix([1-2*(i%3) for i in range(n)])
                vals=sum((x.extract(U,[0]).T*M.extract(U,U)*x.extract(U,[0]))[0] for U in combinations(range(n),k))
                ck('5-PD011',vals==comb(n-2,k-2)*((x.T*M*x)[0]+F(n-k,k-1)*x.dot(x)))
                r=-(F(1,k-1)+F(1,n-1))/2
                ck('5-PD011',1+(k-1)*r>0>1+(n-1)*r and 1-r>0)
        # Test compression with fixed non-eigenvectors in orthogonal rational bases.
        for n in range(2,8):
            d=S.Matrix(range(1,n+1));Q=S.eye(n)-2*d*d.T/d.dot(d)
            B=S.Matrix(n,n,lambda i,j: 3 if i==j else (i+j)%7-2); A=Q*B*Q.T
            ck('5-PD016',Q.T*Q==S.eye(n) and A.trace()==3*n)
            for j in range(1,n):
                V=Q[:,j:]; ck('5-PD016',(V.T*A*V).trace()==(n-j)*3)
        for a in range(-6,5):
            for b in range(a+1,7):
                m=F(2*a+b,3)
                ck('5-PD016',a*(b-m)/(b-a)+b*(m-a)/(b-a)==m)
        for a in sorted({F(1,3),F(3,5),F(13,5)}|{F(i,30) for i in range(10,79)}):
            b=(13-5*a)/2;c=(3*a-1)/2
            def h(k): return a*(-2)**k+b+c*3**k
            ck('5-JS003',min(a,b,c)>=0 and h(0)==6 and h(1)==5 and h(2)==2+15*a)
            ck('5-JS003',h(3)-h(2)==h(2)-11 and all(h(k+1)>h(k) for k in range(2,101))==(h(2)>11))
    return run

def _wrapped9_n9c6():
    def run(ck):
     import sympy as s
     M=s.Matrix
     for t in [s.Rational(k,2) for k in range(-12,13)]:
      D=M([[1,0,1],[1,2*t,t*t],[t*t,2*t,1]])
      ck('6-TK005',D.rank()==(2 if t in [-1,0,1] else 3))
      if D.rank()==2:
       u=M([0,1,0]) if not t else M([1,0,-1])
       ck('6-TK005',D*u==s.zeros(3,1))
     A,B,C=s.symbols('A B C'); H=M([[A,B],[B,C]]); L=M([[-1,3],[-1,-1]])/2
     ck('6-TK009',s.linsolve(list(L.T*H*L-H),(A,B,C))==s.FiniteSet((C/3,0,C)))
     F=M([[-1,0],[0,1]]); G=M([[-1,2],[0,1]])
     ck('6-PD005',F**2==G**2==s.eye(2))
     ck('6-PD005',s.linsolve(list(F.T*H*F-H)+list(G.T*H*G-H),(A,B,C))==s.FiniteSet((0,0,C)))
     lo=s.Rational(1,5); hi=s.Rational(7,10)
     def row(t): return M([[s.Rational(6,5)-t,t,s.Rational(7,10)-t]])
     for x in range(5):
      for y in range(6):
       for z in range(5):
        v=M([x,y,z])
        ck('6-JS006',((row(lo)-row(hi))*v==M([0]))==(y==x+z))
     ck('6-JS006',[(row(t)*M([2,0,1]))[0] for t in (lo,hi)]==[s.Rational(5,2),1])
    return run

def round9_checks():
    c=Counter()
    def ck(k,cond):
        assert k in rows and bool(cond),k
        c[k]+=1
    _wrapped9_n9c1()(ck)
    _wrapped9_n9c3()(ck)
    _wrapped9_n9c4()(ck)
    _wrapped9_n9c5()(ck)
    _wrapped9_n9c6()(ck)
    return c


def _wrapped_n10c1():
    from itertools import combinations,product
    from fractions import Fraction
    import sympy as sp
    def run(ck):
     for n in (5,9,13,17):
      m=(n-1)//2; B=n*sum(i*i for i in range(1,n+1)); T=n*(n+1)//2
      aset={T-2*sum(neg) for neg in combinations(range(1,n+1),m)}
      vals=sorted({B-a*a for a in aset},reverse=True)
      ck('1-XZ009',vals[:2]==[B-1,B-9])
      for neg in combinations(range(1,n+1),m):
       if n>9:break
       a=[(-i if i in neg else i) for i in range(1,n+1)]
       ck('1-XZ009',sum((u-v)**2 for u,v in combinations(a,2))==B-sum(a)**2)
     for n in range(2,8):
      for d,m in ((x,y) for x in range(1,n+1) for y in range(1,n+1) if x!=y):
       rs=sorted([i for i in range(1,n+1) if i!=m]+[d])
       for h in range(n):
        for new in range(n+1):
         a=rs[:];a[h]=new
         val=0 if 0 in a or len(set(a))<n else (-1)**sum(x>y for x,y in combinations(a,2))
         ck('1-JS014',val==((-1)**abs(h+1-m) if rs[h]==d and new==m else 0))
         if n<=4:
          ck('1-JS014',int(sp.Matrix([[int(j<r) for j in range(n)] for r in a]).det())==val)
     for n in (1,3,5):
      for k in range(7):
       A=sp.Matrix(n,n,lambda i,j:(i+1)*(j+k+2)%7);A=A-A.T
       u=sp.Matrix([1+(i*i+k*i)%5 for i in range(n)]);v=sp.Matrix([(i+k)**2%7 for i in range(n)])
       d=(A+u*v.T).det()
       for t in (-3,-1,0,1,2,sp.Rational(2,3)):
        ck('1-PD003',(A+t*v*u.T).det()==t*d)
     for l in {Fraction(i,j) for i in range(1,20) for j in range(1,30)}:
      err={k:max(abs(2-(4+6*k)),l*abs(2*(4+6*k)+5)) for k in range(-20,21)}
      low=min(err.values());keys={k for k,x in err.items() if x==low}
      ck('1-TK007',keys==({0} if l<Fraction(4,13) else {-1} if l>Fraction(4,13) else {0,-1}))
     E=[(0,1),(1,2),(2,3),(3,0),(0,2),(1,3)];dets=[]
     for sel in combinations(range(6),2):
      A=sp.zeros(4)
      for i,(x,y) in enumerate(E):
       if i in sel:x,y=y,x
       A[x,y]=1
      dets.append(int(A.det()))
     ck('1-XZ010',sum(dets)==-5 and dets.count(-1)==5 and dets.count(0)==10)
    return run

def _wrapped_n10c2():
    def run(ck):
     from fractions import Fraction as F
     from itertools import product
     import sympy as s
     for t in map(F,[-1,F(-1,2),0,1]):
      A=s.Matrix([[1,1,t],[0,-1,1],[0,0,1]])
      for m in range(1,9):
       ck('2-TK001',(A**m==s.eye(3))==(t==F(-1,2) and m%2==0))
       if A**m==s.eye(3):
        for y in range(-2,3):
         v=s.Matrix([F(1,4)-F(y,2),y,1]); ck('2-TK001',sum((A**j*v for j in range(m)),s.zeros(3,1))==m*s.Matrix([0,F(1,2),1]))
     for a,b,c,d in product(range(-1,2),repeat=4):
      p=(F(c-b,2),F(d-a,2))
      f=lambda x,y:(y+a,x+b)
      g=lambda x,y:(-y+c,-x+d)
      ck('2-XZ010',(f(*p)==p and g(*p)==p)==(a+b==0 and c==d))
      q=(3,4); ck('2-XZ010',g(*f(*g(*f(*q))))==q)
     S=s.diag(2,-2,3); u=s.symbols('u'); D=s.Matrix([[0,u,0],[u,0,0],[0,0,0]])
     ck('2-PD001',(S+D)**2==(S-D)**2)
     ck('2-PD001',[ (i,j) for i,j in product(range(3),repeat=2) if S[i,i]+S[j,j]==0]==[(0,1),(1,0)])
     B=s.diag(1,0,0); A=s.diag(0,1,0); C=s.Matrix([[0,0,0],[0,0,1],[0,1,0]])
     ck('2-PD009',A*B==B*A and B*C==C*B and A*B*C==(A*B*C).T and A*C!=C*A)
     for n in range(-4,5):
      K=s.Matrix([[0,n],[-n,0]])
      ck('2-PD009',K.det()==n*n and (K.rank()<2)==(n==0))
    return run

def _wrapped_n10c3():
    import sympy as S
    from itertools import product
    def run(ck):
     I=S.eye(8); e=[I[:,j] for j in range(8)];z=S.zeros(8,1)
     for t in [S.Rational(j,2) for j in range(-9,10)]:
      v=e[2]+(t+1)*e[0]+(t*t-1)*e[6];b=e.copy();o=[e[5],t*v,z,z,z,z,z,z]
      if t==1:
       ck('3-TK006',v==e[2]+2*e[0] and 2*e[5]!=z)
       continue
      if t not in (0,-1):b[6]=v
      for a,h in product([0,1],repeat=2):
       o[6]=a*e[3] if t in (0,-1) else z;o[7]=h*e[4]
       X=S.Matrix.hstack(*o)*S.Matrix.hstack(*b).inv()
       ck('3-TK006',X*X==S.zeros(8) and X[:,0]==e[5] and X[:,1]==t*v and X[:,2:5]==S.zeros(8,3) and X.rank()==1+(t!=0)+(a if t in (0,-1) else 0)+h)
     F=S.Matrix([[1,-2,1,0],[0,1,-2,1]])
     for p,q in product(range(-6,8),repeat=2):
      y=S.Matrix([0,p,q,6]);a,b=F*y
      possible=False
      for j in range(3):
       d=S.eye(4)[:,j]-S.eye(4)[:,j+1];e=F*d;h=a/e[0]
       if h!=0 and F*(y-h*d)==S.zeros(2,1):possible=True
      ck('3-TK005',possible==((a,b)!=(0,0) and (a+3*b)*(a+b)*(3*a+b)==0))
     T=S.Matrix([[1,1,0],[0,1,1],[-1,0,1],[1,2,1]]);A=S.Matrix([[1,1,0,0],[0,0,-1,1]])
     ck('3-XZ003',T.rank()==2 and (A*T).rank()==2 and A*S.Matrix([0,4,0,2])==S.Matrix([4,2]) and T.row_join(S.Matrix([0,4,0,2])).rank()==3)
     for t in range(-6,7):ck('3-XZ003',T*S.Matrix([1-t,t,3-t])==S.Matrix([1,3,2,4]))
     for ds in product(range(1,4),repeat=3):
      D=S.diag(*ds);B=S.Matrix([[1,6,-12],[6,0,18],[-12,18,-2]]);A=D.inv()*B
      ck('3-ZM005',D*A==(D*A).T and A[0,1]*A[1,2]*A[2,0]==A[1,0]*A[2,1]*A[0,2])
      A[0,2]*=2
      M=S.Matrix([[A[0,1],-A[1,0],0],[0,A[1,2],-A[2,1]],[-A[0,2],0,A[2,0]]])
      ck('3-ZM005',M.det()!=0)
    return run

def _wrapped_n10c4():
    def run(ck):
     from itertools import combinations,product
     from fractions import Fraction as F
     from collections import Counter
     for p in range(-12,13):
      for q in range(1,5):
       z=F(p,q); t=-z*z-2*z;s=z*z
       ck('4-JS012',(-t)==z*(z+2) and s==z*z and -(s+t)/2==z)
       u=-2-z
       ck('4-JS012', (u*u==s)==(u==z))
     choices=list(combinations(range(4),2))
     for n in [4,5]:
      successful=0
      for a in product(choices,repeat=n):
       if min(sum((i in row)!=(j in row) for row in a) for i,j in choices)>=3: successful+=1
      ck('4-JS015',successful==({4:0,5:2880}[n]))
     for d in range(2,24):
      for u,v in product(range(1,d),repeat=2):
       ck('4-PD015',(Counter([u,d-u,d])==Counter([v,d-v,d]))==(v in (u,d-u)))
     subsets=[set(x) for x in combinations(range(7),3)]
     ranks={7-len(u&v&w) for u,v,w in combinations(subsets,3) if len(u&v)==len(v&w)==len(w&u)==2}
     ck('4-TK011',ranks=={5,6})
    return run

def _wrapped_n10c6():
    def run(ck):
     from math import gcd,lcm
     from sympy import Matrix
     A=Matrix([[-1,3],[-1,-1]])/2
     B=Matrix([[1,1],[-1,1],[0,-2]])
     ck('6-TK009', B*A == B[[1,2,0],:] and A**3==Matrix.eye(2) and B*Matrix([2,1])==Matrix([3,-1,-2]) and A.det()==1)
     for x in range(-3,4):
      for y in range(-3,4):
       b=x+2*y
       ck('6-PD005',(x+y)**2+y*y==(b-y)**2+(-y)**2 and x*x+y*y==x*x+(-y)**2)
     for a in range(-2,3):
      for c in range(-2,3):
       if a or c:
        for t in range(-2,3):
         ck('6-PD007',(Matrix([[1,0,a],[0,1,0],[0,t,c]]).det()!=0)==(c!=0))
     for m in range(1,9):
      for n in range(1,9):
       h=lcm(m,n)
       rows=[[int(j==i)+int(j==(1-i)%h) for j in range(h)] for i in range(h)]
       rows += [[int(j%k==i) for j in range(h)] for k in (m,n) for i in range(k)]
       ck('6-TK010',h-Matrix(rows).rank()==h//2-m//2-n//2+gcd(m,n)//2)
    return run

def round10_checks():
    c=Counter()
    def ck(k,cond):
        assert k in rows and bool(cond),k
        c[k]+=1
    _wrapped_n10c1()(ck)
    _wrapped_n10c2()(ck)
    _wrapped_n10c3()(ck)
    _wrapped_n10c4()(ck)
    _wrapped_n10c6()(ck)
    return c

def _r11_n11c16():
    def run(ck):
        from itertools import product, permutations
        from fractions import Fraction as F
        import random
        import sympy as s
        def det3(t):
            a,b,c,d,e,f,g,h,i=t
            return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
        # 采用原三阶行列式直接算符号，全部取值均为有理数。
        for k in range(-139,140):
            t=F(k,130); a,b=F(3,5),F(5,13)
            d=det3((1,a,t,a,1,b,t,b,1))
            ck("1-PD004", (abs(t)<1 and d<0)==(-1<t<F(-33,65) or F(63,65)<t<1))
            ck("1-PD004",(d==0)==(t in [F(-33,65),F(63,65)]))
        masks=set()
        for v in product((-1,0,1),repeat=9):
            if det3(v): continue
            if any(v[3*r+i]*v[3*s0+j]==v[3*r+j]*v[3*s0+i]
                   for r,s0 in ((0,1),(0,2),(1,2))
                   for i,j in ((0,1),(0,2),(1,2))): continue
            z=[divmod(i,3) for i,x in enumerate(v) if x==0]
            ck("1-PD013",len(set(x for x,y in z))==len(z)==len(set(y for x,y in z)) and len(z)<=3)
            if len(z)==3: masks.add(tuple(y for x,y in sorted(z)))
        ck("1-PD013",masks==set(permutations(range(3))))
        rng=random.Random(474127)
        for m in range(1,5):
            J=s.eye(m)[:,::-1]
            for trial in range(12):
                B=s.Matrix(m,m,lambda i,j:rng.randint(-3,3))
                C=s.Matrix(m,m,lambda i,j:rng.randint(-3,3)) if trial>1 else ((-1)**trial)*B*J
                top=B.row_join(C)
                A=top.col_join(-top[::-1,::-1])
                ck("1-ZM010",A[::-1,::-1]==-A and A.det()==(-1)**m*(B+C*J).det()*(B-C*J).det())
        for n in (1,3,5,7):
            U=s.Matrix(n,n,lambda i,j:rng.randint(-2,2))
            ck("1-ZM010",(U-U[::-1,::-1]).det()==0)
        for tick in range(5,20):
            t=s.Rational(tick,4)
            R=s.eye(5)[::-1,:]-s.eye(5)
            M=R.col_join(s.ones(1,5)).col_join(s.Matrix([[0,1,t,5,6]]))
            bs=[s.Matrix([1,0,-2,0,1]),s.Matrix([0,1,-2,1,0])] if t==3 else [s.Matrix([1,-1,0,-1,1])]
            ck("6-TK007",all(M*x==s.zeros(M.rows,1) for x in bs) and s.Matrix.hstack(*bs).rank()==len(bs)==5-M.rank())
        # 直接在二维读出矩阵上检验压缩条件、两条校准与等距性质。
        accepted=0
        for den in (1,2,5):
            for a,b,c,d in product(range(-den,den+1),repeat=4):
                p=den**2-a*a-c*c; q=den**2-b*b-d*d; h=a*b+c*d
                if min(p,q)<0 or p*q<h*h: continue
                u=(a*a+c*c==den**2)
                v=((3*a+4*b)**2+(3*c+4*d)**2==25*den**2)
                if u and v:
                    accepted+=1
                    ck("6-PD004",p==q==h==0 and abs(a*d-b*c)==den**2)
        ck("6-PD004",accepted>20)
        T=s.diag(1,s.Rational(1,2),1)
        ck("6-PD004",T*s.eye(3)[:,0]==s.eye(3)[:,0] and T[2,2]!=0 and (T.inv()*s.eye(3)[:,1])[1]>1)
    return run

def _r11_n11c2():
    def run(ck):
        from fractions import Fraction as F
        from itertools import product
        def mm(A,B):
            return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*B)) for row in A)
        def tp(A):
            return tuple(zip(*A))
        def sym(A):
            return tp(A)==A
        def mv(A,v):
            return tuple(sum(x*y for x,y in zip(row,v)) for row in A)

        # Recover rather than assume nonnegative inputs; exercise the forward cumulative operator twice.
        q='2-TK005'
        S=tuple(tuple(int(i>=j) for j in range(6)) for i in range(6))
        YY=mm(S,S)
        seen=set()
        for a2 in range(4,19):
            for b2 in range(a2,19):
                c2=30-a2-b2
                if not b2<=c2<=18:
                    continue
                a,b,c=(F(x,2) for x in (a2,b2,c2))
                ds=(1,2,a,b,c,9)
                x=tuple(v-w for v,w in zip(ds,(0,)+ds))
                y=mv(YY,x)
                ck(q,min(x)>=0 and (y[0],y[1],y[4],y[5])==(1,3,18,27))
                ans=x[4]-x[3]
                ck(q,ans==15-3*b and F(-9,2)<=ans<=6)
                seen.add(ans)
        ck(q,min(seen)==F(-9,2) and max(seen)==6)
        for l in (F(1,7),F(4,7),F(13,23)):
            lo=(3,3,9); hi=(2,F(13,2),F(13,2))
            a,b,c=(i*l+j*(1-l) for i,j in zip(lo,hi))
            ds=(1,2,a,b,c,9)
            x=tuple(v-w for v,w in zip(ds,(0,)+ds))
            ck(q,min(x)>=0 and mv(YY,x)[4:]==(18,27) and x[4]-x[3]==6*l-F(9,2)*(1-l))

        q='2-PD006'
        for t in [F(1,10),F(1,2),F(1),F(199,100),F(2),F(201,100),F(7,2),F(100)]:
            A=((1,2,0),(0,1,1),(1,0,t))
            d=tuple(F(x,t+2) for x in (2-t,t,2))
            ck(q,mv(A,d)==(1,1,1))
            ck(q,(min(d)>0)==(t<2) and all(d)==(t!=2))
            det=A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])-A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
            ck(q,det==t+2 and det!=0)

        q='2-PD009'
        B=((1,0,0),(0,1,0),(0,0,0))
        vals=[((a,b,0),(b,c,0),(0,0,z)) for a,b,c,z in product((0,1),repeat=4)]
        symcases=set()
        for A,C in product(vals,repeat=2):
            full=mm(A,C)
            thin=mm(A,mm(B,C))
            ck(q,mm(A,B)==mm(B,A) and mm(B,C)==mm(C,B))
            ck(q,sym(thin)==sym(full))
            symcases.add(sym(full))
        ck(q,symcases=={True,False})
        swap=((0,0,1),(0,1,0),(1,0,0))
        ck(q,sym(swap) and not sym(mm(B,swap)) and mm(B,swap)!=mm(swap,B))

        q='2-JS016'
        def mean(pts): return tuple(F(sum(col),len(pts)) for col in zip(*pts))
        def scatter(pts):
            mu=mean(pts)
            return tuple(tuple(sum((x[i]-mu[i])*(x[j]-mu[j]) for x in pts) for j in range(2)) for i in range(2))
        r1=((1,0),(0,1),(-1,-1));r2=((1,0),(-1,0),(0,1),(0,-1),(0,0))
        ck(q,[k for k in range(1,8) if F(8*k,8-k)==F(24,5)]==[3])
        for h,z in ((F(1,2),F(17,5)),(F(-1,2),F(-7,5))):
            p=tuple((3+a,1+h+b) for a,b in r1)
            r=tuple((F(7,5)+a,1-F(3,5)*h+b) for a,b in r2)
            ck(q,mean(p+r)==(2,1) and mean(p)==(3,1+h) and mean(r)==(F(7,5),1-F(3,5)*h))
            W1=scatter(p);W2=scatter(r)
            ck(q,tuple(tuple(W1[i][j]+W2[i][j] for j in range(2)) for i in range(2))==((4,1),(1,4)))
            ck(q,scatter(p+r)==((F(44,5),z),(z,F(26,5))))
    return run

def _r11_n11c35():
    def run(ck):
        from fractions import Fraction as F
        from itertools import combinations,product
        from sympy import Matrix,eye,symbols,simplify,sqrt,diag
        # Literal two-row data: read pivot positions by Gaussian elimination.
        for t in [F(k,3) for k in range(-15,16)]:
            L=Matrix([[-t*(t-1),1,0],[-t*(t+1),0,1]])
            A=Matrix([[1,2,0,1,0],[0,0,1,1,0],[0,0,0,0,1]])
            actual=tuple(i+1 for i in (L*A).rref()[1])
            ck('3-XZ007',actual==((3,5) if t==0 else (1,5) if t==-1 else (1,3)))
        # Compare the sign criterion with a literal linear minimax solve: every
        # feasible vertex comes from three tight signed measurement constraints.
        nodes=(0,1,3,6)
        masks=list(product(range(4),(-1,1)))
        systems=[]
        for qs in combinations(masks,3):
            T=Matrix([[1,nodes[i],s] for i,s in qs])
            if T.det()!=0:
                U=T.inv()
                systems.append((tuple(i for i,s in qs),[[F(U[i,j]) for j in range(3)] for i in range(3)]))
        for y in product((-1,0,1),repeat=4):
            val=max(map(abs,y))
            if not val:continue
            alternate=any(y[i]==y[k] and y[i]==-y[j] and abs(y[i])==val for i,j,k in combinations(range(4),3))
            def vertexvals():
                for q,inv in systems:
                    a,b,e=(sum(c*y[j] for c,j in zip(row,q)) for row in inv)
                    if e>=0 and all(abs(yy-a-b*t)<=e for t,yy in zip(nodes,y)):
                        yield (a,b,e)
            verts=list(vertexvals()); optimum=min(e for a,b,e in verts)
            ck('3-PD018',(optimum==val)==alternate)
            if alternate:ck('3-PD018',{(a,b) for a,b,e in verts if e==val}=={(0,0)})
        # Reconstruct each admissible two-channel block and expand the full spectrum.
        z=symbols('z')
        for t in [F(k,2) for k in range(-12,17)]+[2-2*sqrt(2),2+2*sqrt(2)]:
            delta=simplify(t*t-4*t-4); permitted=(t<=2-2*sqrt(2)) or (t>=2+2*sqrt(2))
            ck('5-TK003',bool(delta>=0)==bool(permitted))
            if delta<0:continue
            u,v=(t+sqrt(delta))/2,(t-sqrt(delta))/2
            ck('5-TK003',len({(u,v),(v,u)})==(1 if delta==0 else 2))
            for i,j in {(u,v),(v,u)}:
                A=Matrix([[i,1,0],[1,j,0],[0,0,2]])
                ck('5-TK003',simplify(A.charpoly(z).as_expr()-(z-2)*(z*z-t*z+t))==0)
                ck('5-TK003',bool(i>0 and simplify(i*j-1)>0)==bool(t>=2+2*sqrt(2)))
        # A real-rooted polynomial without a zero root has its positive-root
        # count equal to its sign variations (zero coefficients skipped).
        seen=set()
        for entries in product((-1,0,1),repeat=6):
            B=Matrix.zeros(4)
            for val,(i,j) in zip(entries,combinations(range(4),2)):B[i,j]=B[j,i]=val
            coeffs=B.charpoly(z).all_coeffs()
            d=coeffs[-1]
            if d==0:continue
            trace3=(B**3).trace()
            signs=[1 if c>0 else -1 for c in coeffs if c]
            pos=sum(a!=b for a,b in zip(signs,signs[1:]))
            ck('5-PD015',d>0 or trace3!=0)
            ck('5-PD015',pos==(2 if d>0 else 1 if trace3>0 else 3))
            seen.add(pos)
        ck('5-PD015',seen=={1,2,3})
    return run

def _r11_n11c4():
    def run(ck):
        from itertools import product
        from sympy import Matrix, zeros, eye
        # Generate complete tilings cell by cell rather than assuming aligned pairs.
        for m in range(2, 6):
            n = 2*m
            edges = [(j,n+j) for j in range(n)] + [(r*n+j,r*n+j+1) for r in range(2) for j in range(n-1)]
            by_cell = [[] for _ in range(2*n)]
            for edge,(u,v) in enumerate(edges):
                by_cell[u].append((v,edge)); by_cell[v].append((u,edge))
            groups = {}
            def tilings(mask, chosen):
                if mask == (1<<(2*n))-1:
                    row=[int(i in chosen) for i in range(len(edges))]
                    h=sum(row[n:])
                    ck('4-TK003', h%2==0)
                    groups.setdefault(h//2,[]).append(row)
                    return
                u=next(j for j in range(2*n) if not mask>>j&1)
                for v,i in by_cell[u]:
                    if not mask>>v&1:
                        tilings(mask|(1<<u)|(1<<v),chosen+(i,))
            tilings(0,())
            for k in range(m+1):
                ck('4-TK003', Matrix(groups[k]).rank()==(1 if k in (0,m) else 2*m-1))
        normals=list(product((-1,1), repeat=4))
        for a in product((-3,-2,-1,1,2,3), repeat=4):
            h=sum(sum(u*v for u,v in zip(a,x))==0 for x in normals)
            counts=sorted([abs(u) for u in a])
            ck('4-XZ004', h<=6 and (h==6)==(counts[0]==counts[-1]))
            ck('4-XZ004', (h==4)==(counts[0]==counts[1]<counts[2]==counts[3]))
        ck('4-XZ004', len({tuple(v*a[0] for v in a) for a in normals})==8)
        def instrument(t):
            return Matrix([[1,0,1,1],[0,1,1,1],[1,1,t,1]])
        for t in range(-3,4):
            G=instrument(t)
            for k in range(-10,11):
                ck('4-JS015', (G.col_join(Matrix([[1,1,k,0]])).rank()==G.rank())==(k==2*(t-1)))
            for s in range(-3,4):
                # Two independently biased measurements: a five-column original system.
                A=G.row_join(zeros(3,1)).col_join(instrument(s)[:,:3].row_join(zeros(3,1)).row_join(eye(3)[:,0]+eye(3)[:,1]+eye(3)[:,2]))
                ck('4-JS015', (all(z[:3,0]==zeros(3,1) for z in A.nullspace()))==(s!=t))
                if s!=t:
                    f=A*Matrix([2*t-s,4-t,2*s+1,t*s,1-t])
                    u,v=2*f[2]-f[0]-f[1],2*f[5]-f[3]-f[4]
                    z=(v-u)/(2*(s-t)); S=u-2*(t-1)*z; D=f[0]-f[1]
                    ck('4-JS015', ((S+D)/2,(S-D)/2,z)==(2*t-s,4-t,2*s+1))
        E=eye(6); A=E[:,:2]; B=E[:,2:5]
        for p,q in product(range(-2,3),repeat=2):
            C=(E[:,2]+p*E[:,0]+q*E[:,1]).row_join(E[:,5])
            ck('4-PD007', [A.rank(),A.row_join(B).rank(),A.row_join(C).rank(),A.row_join(B).row_join(C).rank()]==[2,5,4,6])
            # Independent count of B coefficients representable using both A and C.
            relations=B.row_join(-A).row_join(-C).nullspace()
            match=Matrix.hstack(*(v[:3,0] for v in relations))
            ck('4-PD007', match.rank()==1 and (B.rank()+C.rank()-B.row_join(C).rank()==0)==bool(p or q))
    return run

def round11_checks():
    c=Counter()
    def ck(k, cond):
        assert k in rows and bool(cond), k
        c[k]+=1
    _r11_n11c16()(ck)
    _r11_n11c2()(ck)
    _r11_n11c35()(ck)
    _r11_n11c4()(ck)
    return c

def _r12_n12c12():
    def run(ck):
        from itertools import product
        from fractions import Fraction as F
        from sympy import Matrix, eye, diag, sqrt, symbols, factor, Poly, Rational, simplify
        def det2(t):
            return t[0]*t[3]-t[1]*t[2]
        tables=[t for t in product(range(-2,3),repeat=4) if det2(t)==1]
        # Direct componentwise midpoint determinant and actual displacement, with no sign assumption.
        for i,a in enumerate(tables):
            for j in sorted({i,(3*i+8)%len(tables),(9*i+12)%len(tables),len(tables)-1-i}):
                b=tables[j]
                energy=sum((x-y)**2 for x,y in zip(a,b))
                midpoint=det2(tuple(F(x+y,2) for x,y in zip(a,b)))
                ck('1-PD006',abs(midpoint-1)<=F(energy,8) and midpoint==1-F(det2(tuple(x-y for x,y in zip(a,b))),4))
        for f in (F(0),F(1,3),F(7,2),F(3)):
            for e in (-1,1):
                a=(f,1,-1,0); b=(0,1,-1,e*f)
                m=det2(tuple((F(x)+y)/2 for x,y in zip(a,b)))
                ck('1-PD006',det2(a)==det2(b)==1 and m==1+e*f*f/4)
        for x,z in product(range(-8,9),repeat=2):
            if x==z==0: continue
            y=x+z
            m=Matrix([[1,1,0],[0,1,1],[x,y,z]])
            val=m.applyfunc(abs).det()
            norm=x*x+y*y+z*z
            ck('1-PD008',m.det()==0 and (val!=0)==(x*z<0) and val**2<=2*norm and (val**2==2*norm)==(x==-z))
        r,v=symbols('r v',real=True)
        rp=(r-v*v)/4
        A=Matrix([[1,rp,4],[2,v,2],[4,rp,1]])
        J3=Matrix([[0,0,1],[0,1,0],[1,0,0]])
        o=A*A[:,1]
        ck('2-TK017',J3*A*J3==A and simplify(o[1]-r)==0 and o[0]==o[2] and simplify(4*o[0]-(r-v*v)*(v+5))==0)
        for w in [-25,-1,0,Rational(1,16),1,2,9,24,Rational(99,4),25,Rational(101,4),26,36,81]:
            roots=Poly(o[0].subs(r,w),v).real_roots(multiple=False)
            count=1 if w<0 else 2 if w in (0,25) else 3
            ck('2-TK017',len(roots)==count)
            for t,_ in roots:
                tab=A.subs({r:w,v:t})
                ck('2-TK017',(tab**2)[:,1].applyfunc(simplify)==Matrix([0,w,0]) and tab[:,0]==Matrix([1,2,4]) and J3*tab*J3==tab)
        J=Matrix([[0,-1],[1,0]]); I=eye(2)
        Ps=[Matrix(2,2,t) for t in product(range(-1,2),repeat=4) if det2(t)!=0]
        As=[]
        for p in Ps:
            a=p*J*p.inv()
            if a not in As: As.append(a)
        for a in As:
            for p in Ps:
                k=p.inv()*a*p
                crit=(p[:,1]==a*p[:,0] or p[:,1]==-a*p[:,0])
                ck('2-PD007', (k.T*k==I)==crit and k*k==-I)
            for b in As:
                v0=Matrix([1,3]); p=Matrix.hstack(v0,a*v0); k=p.inv()*b*p
                ck('2-PD007',(k.T*k==I)==(b==a or b==-a))
        a,b,x,y=symbols('a b x y',real=True)
        a0=Matrix([[a,b],[-(1+a*a)/b,-a]])
        v=Matrix([x,y])
        ck('2-PD007', simplify(Matrix.hstack(v,a0*v).det()+((b*y+a*x)**2+x*x)/b)==0)
        for aa, bb, xx in product([-2,0,3],[-4,-1,1,4],[-3,-2,-1,0,1,2,3]):
            aa,bb,xx=map(Rational,(aa,bb,xx))
            a0=Matrix([[aa,bb],[-(1+aa*aa)/bb,-aa]])
            ys=Poly((-1 if bb>0 else 1)*Matrix.hstack(Matrix([xx,y]),a0*Matrix([xx,y])).det()-1,y).real_roots(multiple=False)
            ck('2-PD007',len(ys)==(2 if xx*xx<abs(bb) else 1 if xx*xx==abs(bb) else 0))
            for yy,_ in ys:
                v=Matrix([xx,yy])
                p=Matrix.hstack(v,(-1 if bb>0 else 1)*a0*v)
                ck('2-PD007',simplify(p.det())==1)
        def reflect(w):
            return eye(3)-2*w*w.T/(w.dot(w))
        for a in product(range(-2,3),repeat=3):
            if a==(0,0,0): continue
            Q=reflect(Matrix(a))
            ck('2-PD014',Q.T*Q==eye(3) and Q.det()==-1 and min(Q[i,i]/(i+1) for i in range(3))<=Rational(1,6))
        opt=set()
        for signs in product([-1,1],repeat=3):
            w=Matrix([e*sqrt(q) for e,q in zip(signs,[Rational(5,12),Rational(1,3),Rational(1,4)])])
            Q=reflect(w)
            ck('2-PD014',Q.det()==-1 and list(Q.diagonal())==[Rational(1,6),Rational(1,3),Rational(1,2)])
            opt.add(tuple(Q))
        ck('2-PD014',len(opt)==4)
    return run

def _r12_n12c34():
    def run(ck):
        from itertools import product, combinations
        from fractions import Fraction as F
        from collections import Counter, defaultdict
        from sympy import Matrix, Rational
        # Start from unrestricted binary row pairs, exclude non-RREF pairs by
        # their leading ones, then check membership with ordinary real addition.
        for n in range(2,9):
            msk=(1<<n)-1
            rev=lambda w:int(f'{w:0{n}b}'[::-1],2)
            def first(w):
                return (w & -w).bit_length()-1
            stable=swapped=0
            for u in range(1,msk+1):
                i=first(u)
                for v in range(1,msk+1):
                    j=first(v)
                    if i>=j or ((u>>j)&1):
                        continue
                    def inspan(k):
                        a=(k>>i)&1
                        b=(k>>j)&1
                        return all(a*((u>>h)&1)+b*((v>>h)&1)==((k>>h)&1) for h in range(n))
                    if inspan(msk) and inspan(rev(u)) and inspan(rev(v)):
                        stable+=1
                        swapped+=(rev(u)==v and rev(v)==u)
            ck('3-TK018',stable==2**(n//2)-1)
            ck('3-TK018',swapped==(0 if n%2 else 2**(n//2-1)))
        # Enumerate affine equations accepting at least four observed points.
        pts=((1,2,0),(0,1,1),(3,1,2),(2,2,3),(5,0,4))
        def dot(a,b):
            return sum(i*j for i,j in zip(a,b))
        eqs=[]
        for a in product(range(-4,5),repeat=3):
            if not any(a):
                continue
            rr=Counter(dot(a,p) for p in pts)
            eqs.extend((a,b) for b,n in rr.items() if n>=4)
        ck('3-XZ011', Matrix([a for a,b in eqs]).rank()==2)
        for q in product(range(-4,7),repeat=3):
            line=q[0]-1==q[2] and q[2]==2*(2-q[1])
            ck('3-XZ011', all(dot(a,q)==b for a,b in eqs)==line)
        # Independently solve on every nonsingular three-column selection.
        for t in (Rational(-3,2),-1,0,Rational(1,3),2):
            A=Matrix([[1,1,2,0,1],[1,-1,0,0,1],[0,0,0,1,t]])
            bases=[(ix,A[:,ix].inv()) for ix in combinations(range(5),3) if A[:,ix].det()]
            for rhs in product(range(-2,3),repeat=3):
                b=Matrix(rhs)
                sol=set()
                for ix,M in bases:
                    s=[0]*5
                    for i,v in zip(ix, M*b):
                        s[i]=v
                    sol.add(tuple(s))
                common=(rhs==(0,0,0) or (t==0 and rhs[:2]==(0,0)))
                ck('3-PD016',(len(sol)==1)==common)
        # Enumerate all unlabelled partitions of the inputs. Test the shared
        # gain by ranks of the coefficient and augmented matrices, directly.
        inp=(1,2,3,4,6,12)
        def partitions(xs):
            if not xs:
                yield ()
            else:
                for p in partitions(xs[1:]):
                    yield ((xs[0],),)+p
                    for j in range(len(p)):
                        yield p[:j]+((xs[0],)+p[j],)+p[j+1:]
        successful=defaultdict(list)
        for p in partitions(inp):
            A=Matrix([[u*int(u in block) for block in p]+[u*u] for u in inp])
            B=A.row_join(Matrix.ones(6,1))
            if A.rank()==B.rank():
                successful[len(p)].append(p)
        ck('4-JS009',min(successful)==3)
        ck('4-JS009',[sorted(tuple(sorted(b)) for b in p) for p in successful[3]]==[[(1,12),(2,6),(3,4)]])
        cand={F(-1,u*v) for u,v in combinations(inp,2)}|{F(0),F(2),F(-3,11)}
        for t in cand:
            needed=len({F(1,u)-t*u for u in inp})
            ck('4-JS009',(needed<=4)==(t in (F(-1,6),F(-1,12),F(-1,24))))
            ck('4-JS009',(needed==3)==(t==F(-1,12)))
        # Construct all unordered distance multisets on a positive-gap grid,
        # test the stated inverse, and inspect their complete fibres.
        fibres=defaultdict(set)
        for a,b,c in product(range(1,10),repeat=3):
            x=(0,a,a+b,a+b+c)
            record=tuple(sorted(v-u for u,v in combinations(x,2)))
            fibres[record].add((a,b,c))
            rem=list(record); L=rem.pop(); a0=L-rem.pop(); rem.remove(a0)
            b0=sum(rem)-L
            ck('4-PD015',(a0,b0,L-a0-b0)==(min(a,c),b,max(a,c)))
        for fibre in fibres.values():
            a,b,c=next(iter(fibre))
            ck('4-PD015', fibre=={(a,b,c),(c,b,a)})
    return run

def _r12_n12c5():
    def run(ck):
        import sympy as S
        from itertools import product, permutations
        R=S.Rational
        # Independent substitution into the original hyperbola; exact square slack and unrestricted tails.
        u,t=S.symbols('u t', real=True, nonzero=True)
        x=(u+1/u)/2; y=(u-1/u)/2
        E=3*x*x+4*t*x*y+y*y
        ck('5-TK019', S.cancel(x*x-y*y-1)==0 and S.cancel(E-1-(1+t)*u*u-(1-t)/u**2)==0)
        for v in [R(k,5) for k in range(-9,10)]:
            e=E.subs(t,v)
            if abs(v)<1:
                ue=((1-v)/(1+v))**R(1,4)
                ck('5-TK019',S.simplify(e.subs(u,ue)-1-2*S.sqrt(1-v*v))==0)
                for z in (R(1,4),R(-2,3),R(7,3)):
                    ck('5-TK019', bool(S.simplify(e.subs(u,z)-e.subs(u,ue))>=0))
            else:
                zero=S.limit(e,u,0,dir='+'); inf=S.limit(e,u,S.oo)
                ck('5-TK019', min(zero,inf)==(1 if abs(v)==1 else -S.oo))
        # Exact positive real solutions to original outer-product constraints, then test all signs directly.
        a,b,c,d=S.symbols('a b c d', real=True)
        D=S.diag(6,-2,0)
        U=S.Matrix([a,b,0]);V=S.Matrix([c,d,0]);G=U*V.T+V*U.T-D
        sols=S.solve([G[0,0],G[1,1],G[0,1],a*a+b*b-3],(a,b,c,d))
        ck('5-XZ010',len(sols)==4 and len(set(sols))==4)
        for sol in sols:
            z=dict(zip((a,b,c,d),sol))
            ck('5-XZ010',G.subs(z)==S.zeros(3) and S.simplify((V.dot(V)).subs(z))==R(16,3))
        # Extreme allowed stochastic rows. Convex combinations of the corresponding vertex inequalities give the full upper bound.
        w=S.Matrix([[R(1,6),R(1,6),R(1,3)]])
        common=S.ones(3,1)*w
        for which in product(range(3),repeat=3):
            Q=S.Matrix([[int(j==which[i]) for j in range(3)] for i in range(3)])
            P=common+Q/3
            ck('5-XZ015',all(sum(P.row(i))==1 for i in range(3)) and all(P[i,j]>=w[j] for i in range(3) for j in range(3)))
            for xx in [(1,0,-1),(3,3,1),(-2,0,5),(4,4,4)]:
                z=P*S.Matrix(xx)
                ck('5-XZ015', max(z)-min(z)<=(max(xx)-min(xx))*R(1,3))
        P=common+S.Matrix([[0,1,0],[1,0,0],[0,0,1]])/3
        xx=S.Matrix([1,-1,0])
        ck('5-XZ015', P*xx==-xx/3 and P.charpoly().as_expr().subs(P.charpoly().gen,-R(1,3))==0)
        # Independent nullspaces of explicit calibrations under permutations and uniform non-unit scalings.
        for n in range(3,7):
            eye=S.eye(n)
            for perm in list(permutations(range(n)))[:8]:
                for sig in (-1,1):
                    A=2*S.Matrix.hstack(*([eye.col(i) for i in perm[:-1]]+[sig*eye.col(perm[0])]))
                    g=A.T*A
                    ck('5-PD004',A.rank()==n-1 and A.nullspace()[0] in [eye.col(n-1)-sig*eye.col(0),sig*eye.col(0)-eye.col(n-1)])
                    ck('5-PD004',len(set(g.diagonal()))==1 and all(g[i,j]==0 for i in range(n) for j in range(i+1,n) if (i,j)!=(0,n-1)))
        # Determinants and characteristic polynomial from direct matrix operations. Parameterize rational circle points, grouping actual measured values up to sign.
        z1,z2,h,k,lam=S.symbols('z1 z2 h k lam')
        A=S.Matrix([[0,0,z1],[0,0,z2],[z1,z2,3]]); ww=S.Matrix([h,k,0]); det=(A+ww*ww.T).det()
        ck('5-JS010',S.expand(A.charpoly(lam).as_expr()-lam*(lam**2-3*lam-z1**2-z2**2))==0 and S.expand(det+(h*z2-k*z1)**2)==0)
        rational={R(i,j) for i in range(-6,7) for j in range(1,5)}
        points={(2*(1-s*s)/(1+s*s),4*s/(1+s*s)) for s in rational}|{(2,0),(-2,0),(0,2),(0,-2)}
        points|={(-x,y) for x,y in points}; points|={(x,-y) for x,y in points}
        for direction in [(1,0),(0,1),(R(3,5),R(4,5)),(-R(4,5),R(3,5))]:
            groups={}
            for x,y in points:
                # A and -horizontal-couplings have the same raw readings.
                A1=A.subs({z1:x,z2:y}); W=S.Matrix([*direction,0])
                val=((A1+S.diag(1,0,0)).det(),(A1+W*W.T).det())
                groups.setdefault(val,set()).add(min((x,y),(-x,-y)))
            for (r,_),pairs in groups.items():
                ck('5-JS010',len(pairs)==(1 if direction[0]*direction[1] or r in (-4,0) else 2))
        for i,j in product((-1,1),repeat=2):
            A1=A.subs({z1:i,z2:j*S.sqrt(3)}); W=S.Matrix([1/S.sqrt(2),1/S.sqrt(2),0])
            ck('5-JS010',(A1+S.diag(1,0,0)).det()==-3 and (S.simplify((A1+W*W.T).det()+2-S.sqrt(3))==0)==(i==j))
    return run

def _r12_n12c6():
    def run(ck):
        from fractions import Fraction as Q
        from itertools import product, combinations
        from sympy import Matrix, eye, Rational, sqrt, zeros
        # Form the four corner measurements directly, solving the first three
        # independent equations for each of their eight possible signed outputs.
        corners=[(1,-1,-1),(1,-1,1),(1,1,-1),(1,1,1)]
        P=Matrix(corners[:3]); inv=P.inv()
        good=set()
        for signs in product((-1,1),repeat=3):
            coeff=inv*Matrix(signs)
            last=(Matrix([corners[3]])*coeff)[0]
            single=sum(a!=0 for a in coeff)==1 and sum(a*a for a in coeff)==1
            ck('6-PD008',(abs(last)==1)==single)
            if abs(last)==1: good.add(tuple(coeff))
        ck('6-PD008',len(good)==6)
        ck('6-PD008',list(Matrix(corners)*Matrix([1,1,1]))==[-1,1,1,3])

        # Direct Gram-matrix check for a linear norm-preserving right inverse.
        # A real row g with g^T g = R exists iff the 2x2 symmetric R is PSD
        # of rank <=1. Diagonal PSD matrices suffice here and can be tested exactly.
        for t in sorted({Rational(a,b) for a in range(1,9) for b in range(1,9)}):
            left=Matrix.diag(Rational(1,2),1/t)
            gram=eye(2)-left.T*left
            psd=all(gram[i,i]>=0 for i in range(2)) and gram.det()>=0
            ck('6-PD009',psd==(t>=1))
            ck('6-PD009',(gram.rank()<=1 and psd)==(t==1))
            if t!=1:
                y=Matrix([0,1])
                ck('6-PD009',((y.T*gram*y)[0]>0)==(t>1))
        S=Matrix([[Rational(1,2),0],[0,1],[sqrt(3)/2,0]])
        ck('6-PD009',S.T*S==eye(2) and Matrix([[2,0,0],[0,1,0]])*S==eye(2))

        # Squared norm aggregate on a nonorthogonal spanning calibration set.
        # Use a rational orthogonal mixing matrix, arbitrary shear of the axis
        # and an assortment of singular/full-rank axial maps.
        R=Matrix([[Rational(3,5),-Rational(4,5),0],[Rational(4,5),Rational(3,5),0],[0,0,1]])
        U=[Matrix([1,0,0]),Matrix([Rational(3,5),Rational(4,5),0]),Matrix([0,Rational(5,13),Rational(12,13)])]
        w=[1,2,3]
        E=Matrix([[1,0,2],[0,-1,1]])
        for weights in product((-1,0,Rational(1,2),1),repeat=3):
            A=R*Matrix.diag(*weights)*R.T
            aggregate=sum(wj*(A*u).dot(A*u) for wj,u in zip(w,U))
            ck('6-PD004',all(u.dot(u)==1 for u in U) and aggregate<=sum(w))
            ck('6-PD004',(aggregate==sum(w))==(A.T*A==eye(3)))
            if aggregate==sum(w):
                for D in (zeros(2),Matrix([[1,2],[2,4]]),Matrix([[2,1],[1,1]])):
                    T=A.row_join(zeros(3,2)).col_join(E.row_join(D))
                    ck('6-PD004',(T.rank()==5)==(D.rank()==2))
                    if D.rank()==2:
                        for h in U:
                            y=h.col_join(Matrix([2,-3]))
                            x=T.inv()*y
                            ck('6-PD004',x[:3,0].dot(x[:3,0])==1 and T*x==y)
        A=Matrix.diag(1,1,Rational(1,2))
        ck('6-PD004',all((A*u).dot(A*u)==1 for u in U[:2]) and (A.inv()*Matrix([0,0,1])).dot(A.inv()*Matrix([0,0,1]))==4)

        # Start separately from the three basis states and actually evolve one
        # step at a time; obtain each 3x3 determinant by its elementary expansion.
        states=[(1,0,0),(0,1,0),(0,0,1)]; sample=[]
        for tick in range(25):
            sample.append(tuple(x for x,y,z in states))
            states=[(x+y+z,y+z,z) for x,y,z in states]
        def det(stamps):
            (a,b,c),(d,e,f),(g,h,i)=(sample[k] for k in stamps)
            return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
        best={}
        for m,n in combinations(range(1,24),2):
            ds=[det(ts) for ts in combinations((0,m,n,24),3)]
            best[m,n]=min(abs(x) for x in ds)
            ck('6-TK006',all(x>0 for x in ds))
            ck('6-TK006',2*best[m,n]==(n-m)*min(m*n,(24-m)*(24-n)))
        ck('6-TK006',max(best.values())==665 and [k for k,v in best.items() if v==665]==[(5,19)])
    return run

def round12_checks():
    c=Counter()
    def ck(k, cond):
        assert k in rows and bool(cond), k
        c[k]+=1
    _r12_n12c12()(ck)
    _r12_n12c34()(ck)
    _r12_n12c5()(ck)
    _r12_n12c6()(ck)
    return c


def round13_proof_checks():
    from build_book import solution_parts
    c=Counter()
    def check(k, condition):
        assert k in rows and bool(condition), k
        c[k]+=1
    s,t,u,v=S.symbols('s t u v',real=True)
    rel=(s,t,s+t,s-t,2*s+t,s+2*t)
    choices=((rel[2],rel[3]),(rel[2],rel[4]+rel[5]),(rel[0],rel[1]),(rel[4],rel[5]))
    dets=[S.Matrix(z).jacobian([s,t]).det() for z in choices]
    check('4-XZ011',dets==[-2,0,1,3] and rows['4-XZ011'][6]=='B')
    check('4-XZ011',S.expand(choices[1][1]-3*choices[1][0])==0)
    check('4-XZ011',S.Matrix(choices[1]).subs({s:u,t:0})==S.Matrix([u,3*u]))
    x,y,z=S.symbols('x y z',real=True)
    f=(S.Rational(6,5)-t)*x+t*y+(S.Rational(7,10)-t)*z
    a,b=S.Rational(1,5),S.Rational(7,10)
    check('6-JS006',S.expand(f.subs(t,b)-f.subs(t,a)-(y-x-z)/2)==0)
    check('6-JS006',S.Matrix([x,y,z]).subs(y,x+z)==x*S.Matrix([1,1,0])+z*S.Matrix([0,1,1]))
    check('6-JS006',f.subs({x:2,y:0,z:1,t:a})==S.Rational(5,2) and f.subs({x:2,y:0,z:1,t:b})==1)
    for a in range(-12,13):
        M=S.zeros(5,6)
        for j in range(3):
            for row,z in enumerate((1,-2,1)):
                M[j+row,j]=z
            for row,z in enumerate((a*a,-2*a,1)):
                M[j+row,3+j]=z
        check('6-JS004',M.rank()==(3 if a==1 else 5))
    A=S.Matrix([[1,0,0,1],[0,1,0,2],[0,0,1,3]])
    for k in range(-4,5):
        B=S.eye(3).col_join(S.zeros(1,3))+S.Matrix([-1,-2,-3,1])*S.Matrix([[k,1-k,k*k]])
        P=S.eye(4)-B*A
        check('3-XZ018',A*B==S.eye(3) and A*P==S.zeros(3,4) and P.rank()==1)
    leads=[solution_parts(r[7])[0] for r in rows.values()]
    assert len(rows)==500 and len(set(leads))==500 and all(leads)
    return c


def round14_reader_checks():
    c=Counter()
    def ck(k,z):
        assert k in rows and bool(z),k
        c[k]+=1
    # Every option must stand on its own; verify witnesses that separate the distractors.
    e=S.eye(2)
    for a,have in ((S.zeros(2),True),(S.sqrt(3)*e,True),(e,False),(2*e,False)):
        can=(a-e).det()!=0 and (a+e).det()!=0
        actual=can and ((a-e).inv()+(a+e).inv()-a).applyfunc(S.simplify)==S.zeros(2)
        ck('2-XZ013',actual==have and (a**3-3*a).applyfunc(S.simplify).is_zero_matrix==have)
    for n in (3,5,7,9):
        A=S.Matrix(n,n,lambda i,j:0 if i==j else (2*i-2*j+1 if i<j else -(2*j-2*i+1)))
        ck('1-ZM014',A.det()==0)
        for i in range(n):
            for j in range(n):
                ck('1-ZM014',A.minor_submatrix(i,j).det()%2==1)
    for n in range(2,9):
        for seed in range(7):
            C={i:[j for j in range(i+1,n) if (i+2*j+seed)%4<2] for i in range(n-1)}
            budget={i:(i+seed)%3 for i in range(n-1)}
            U=S.eye(n)
            bound=[0]*n; bound[-1]=1
            for i in range(n-2,-1,-1):
                if C[i]:
                    j=max(C[i],key=bound.__getitem__)
                    U[i,j]=-budget[i]
                    bound[i]=budget[i]*bound[j]
            coeff=U.inv()*S.eye(n)[:,-1]
            ck('3-ZM019',list(map(abs,coeff))==bound)
    for n in range(2,8):
        for h in [S.Rational(1,4),S.Rational(n,2),S.Rational(4*n-1,4)]:
            c0=(n-h)/(n-1)
            A=S.diag(h,*([c0]*(n-1)))
            ck('5-PD003',S.trace(A)==n and A.det()==h*c0**(n-1) and c0>0)
    # Verify the proposed family really has two legal readouts and covers the signs.
    u=S.symbols('u',real=True)
    for sign in (-1,1):
        A=S.Matrix([[u,1],[-1,0]])
        B=S.Matrix([[0,1],[-1,sign*u]])
        D=A-B
        ck('1-PD006',A.det()==B.det()==1 and D.norm()**2==2*u**2)
        ck('1-PD006',S.expand(((A+B)/2).det()-(1+sign*u**2/4))==0)
    return c

if __name__=='__main__':
    data();round2_baseline_revisions();round2_new();round3_choice_contents();round3_revised();round4_revised()
    print(f'{sum(count.values())} 个独立符号/整数复算与选项断言，涉及 {len(count)} 个题号。未列题目以逐题审校表为准。')
    print('第三批分章另行复算断言：' + '、'.join(str(v) for v in [round3_chapter_1(), round3_chapter_2(), round3_chapter_3(), round3_chapter_4(), round3_chapter_5(), round3_chapter_6()]))
    print('第四批分章实跑断言：' + '、'.join(str(v) for v in [round4_chapter_1(), round4_chapter_2(), round4_chapter_3(), round4_chapter_4(), round4_chapter_5a(), round4_chapter_5b(), round4_chapter_6()]))
    print('第五批改题实跑断言：' + '、'.join(str(v) for v in [round5_chapter_1(), round5_chapter_2(), round5_chapter_3(), round5_chapter_4(), round5_chapter_5(), round5_chapter_6(), round5_chapter_root()]))
    print('第六批改题实跑断言：' + '、'.join(str(v) for v in [round6_chapter_1(), round6_chapter_2(), round6_chapter_3(), round6_chapter_4(), round6_chapter_5(), round6_chapter_6(), round6_chapter_extra1(), round6_chapter_extra2(), round6_chapter_root()]))
    print('第七批改题实跑断言：'+'、'.join(str(v) for v in round7_checks()))
    r8=round8_checks()
    print(f'第八批新增精确断言：{sum(r8.values())} 项，涉及 {len(r8)} 道')
    r9=round9_checks()
    print(f'第九批新增精确断言：{sum(r9.values())} 项，涉及 {len(r9)} 道')
    rz=round10_checks()
    print(f'第10批新增精确断言：{sum(rz.values())} 项，涉及 {len(rz)} 道')
    r11=round11_checks()
    print(f'第11批新增精确断言：{sum(r11.values())} 项，涉及 {len(r11)} 道')
    r12=round12_checks()
    print(f'第12批新增精确断言：{sum(r12.values())} 项，涉及 {len(r12)} 道')
    r13=round13_proof_checks()
    print(f'第13批新增精确断言：{sum(r13.values())} 项，涉及 {len(r13)} 道；500条解题切入点完整且无重复。')
    r14=round14_reader_checks()
    print(f'第14批新增精确断言：{sum(r14.values())} 项，涉及 {len(r14)} 道')
