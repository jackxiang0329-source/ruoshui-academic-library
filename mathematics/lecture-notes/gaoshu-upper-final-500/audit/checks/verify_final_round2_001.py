from fractions import Fraction as F
count=0
for ys, ds in [([F(1,3)],[F(1,4)]),([F(1,4),F(3,4)],[F(1,5),F(1,3)]),([F(1,8),F(1,2),F(7,8)],[F(1,10),F(1,5),F(1,4)])]:
    c=1-sum(ds); knots=[(F(0),F(0))]; left=[]; right=[]
    for i,(y,d) in enumerate(zip(ys,ds)):
        a=c*y+sum(ds[:i]); b=a+d; left.append(a); right.append(b); knots.extend([(a,y),(b,y)])
    knots.append((F(1),F(1)))
    assert all(a[0]<b[0] and a[1]<=b[1] for a,b in zip(knots,knots[1:])); count+=1
    assert all(b-a==d for a,b,d in zip(left,right,ds)); count+=1
    for (x0,y0),(x1,y1) in zip(knots,knots[1:]):
        if y1>y0: assert (x1-x0)/(y1-y0)==c; count+=1
    for y,a,b in zip(ys,left,right):
        assert min(x for x,z in knots if z==y)==a; count+=1
        assert max(x for x,z in knots if z==y)==b; count+=1
    assert sum(b-a for a,b in zip(left,right))<1; count+=1
print(f'{count} exact finite assertions passed; general result requires proof.')
