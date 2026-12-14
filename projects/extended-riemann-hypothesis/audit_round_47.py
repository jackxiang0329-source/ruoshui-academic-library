from functools import lru_cache
from itertools import product
from math import comb

# Twice the energy is integral. Enumerate by increasing mode.
@lru_cache(None)
def states(B):
    if B < 0: return ()
    out=[]
    def rec(i,left,I):
        out.append(I)
        for j in range(i,(left+1)//2):
            rec(j+1,left-2*j-1,I+(j,))
    rec(0,B,())
    return tuple(out)
def energy(I): return sum(2*i+1 for i in I)
def binom(n,k):
    return comb(n,k) if n>=0 else (-1)**k*comb(k-n-1,k)
@lru_cache(None)
def field(I,A,B):
    # Matrix element between fixed states; the exponent is determined by energy.
    d=energy(A)-energy(B)-energy(I)
    if d%2: return 0
    target=d//2
    opts=[[(0,i,i-j,binom(i,j)) for i in A if i>=j]+[(1,i,-i-1-j,binom(-i-1,j)) for i in B] for j in I]
    ans=0
    for ops in product(*opts):
        if sum(x[2] for x in ops)!=target: continue
        sign=(-1)**sum(x[0]>y[0] for k,x in enumerate(ops) for y in ops[k+1:])
        state=list(B); value=sign
        for typ,i,_,coef in reversed(sorted(ops,key=lambda x:x[0])):
            if (i in state)!=(typ==1): value=0; break
            value*=coef*(-1)**sum(j<i for j in state)
            if typ: state.remove(i)
            else: state.append(i); state.sort()
        if tuple(state)==A: ans+=value
    return ans
@lru_cache(None)
def det(M):
    if not M: return 1
    return sum((-1)**j*v*det(tuple(row[:j]+row[j+1:] for row in M[1:])) for j,v in enumerate(M[0]) if v)
def pairing(I,J):
    return (-1)**(len(I)*(len(I)-1)//2+sum(I))*det(tuple(tuple(comb(i+j,i) for j in J) for i in I))
c=dict(crossing=0,pascal=0,states=0,energy=0,precision=0)
for I,J in product(states(8),repeat=2):
    if not I or len(I)!=len(J): continue
    h,hp=energy(I),energy(J); L=(h+hp)//2-1
    C=pairing(I,J)
    for A,B,s in product(states(4),states(4),range(-3,4)):
        total=0
        for a in range(L+1):
            e1=energy(B)+hp+2*(s-a)
            e2=energy(B)+h+2*(-s-1-L+a)
            first=sum(field(I,A,U)*field(J,U,B) for U in states(e1) if energy(U)==e1 and energy(A)-e1-h==2*(-s-1-L+a))
            second=sum(field(J,A,U)*field(I,U,B) for U in states(e2) if energy(U)==e2 and energy(A)-e2-hp==2*(s-a))
            total+=(-1)**a*comb(L,a)*(first-(-1)**(len(I)*len(J))*second)
        assert total==C*int(A==B),(I,J,A,B,s,total,C)
        c['crossing']+=1
for H in range(1,17):
    for m in range(1,5):
        S=tuple(sorted(I for I in states(H) if len(I)==m))
        if not S: continue
        P=[[det(tuple(tuple(comb(i,j) if j<=i else 0 for j in J) for i in I)) for J in S] for I in S]
        assert all(P[i][i]==1 and all(P[i][j]==0 for j in range(i+1,len(S))) for i in range(len(S)))
        for i,j in product(range(len(S)),repeat=2):
            assert sum(a*b for a,b in zip(P[i],P[j]))==det(tuple(tuple(comb(x+y,x) for y in S[j]) for x in S[i]))
            c['pascal']+=1
# Independent 0/1 knapsack count of energy states.
for B in range(31):
    dp=[1]+[0]*B
    for w in range(1,B+1,2):
        for k in range(B,w-1,-1): dp[k]+=dp[k-w]
    assert sum(dp)==len(states(B))
    c['states']+=1
for h,hp,E,s in product(range(1,9),range(1,9),range(1,5),range(-5,6)):
    L=h+hp-1
    for a in range(L+1):
        assert E+hp+s-a<=E+max(h,hp)+s
        assert E-s-hp+a<=E+max(h,hp)-s
        c['energy']+=1
for B in range(1,17):
    for widths in product(range(1,5),repeat=3):
        if sum(widths)>B: continue
        for tags in product(range(3),repeat=3): # normal, high, low
            high=sum(w for w,t in zip(widths,tags) if t==1)
            low=sum(w for w,t in zip(widths,tags) if t==2)
            if 4*high>B and 4*low<=B:
                # high precision 20, denominator budget 3 per width
                assert 20*high-3*(sum(widths)-high)>=-(-((20-12)*B)//4)
                c['precision']+=1
print(c,'total:',sum(c.values()))
