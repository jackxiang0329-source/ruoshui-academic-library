#!/usr/bin/env python3
"""解析几何逐题复算集中入口；按书目、题号追加，不按轮次拆文件。

执行：python scripts/verify_math.py
依赖：SymPy。数值断言用于独立核算现存题面，不替代原件比对、
一般性数学证明、正式整书编译与图形验收。
"""
import sympy as s

M = s.Matrix
R = s.Rational
checks = {}


def check(q, condition):
    if not bool(condition):
        raise AssertionError((q, condition))
    checks[q] = checks.get(q, 0) + 1


def norm2(a):
    return a.dot(a)


def m(*a):
    return M(a)


def yang_1_2():
    """杨文茂、李全英，习题1.2第1—20题，现存题面。"""
    def ck(q, condition):
        check(f"YANG:1.2-{q}", condition)

    A, B, C, D = map(M, [(1,-2,-3), (2,-3,0), (3,1,-9), (-1,1,-12)])
    for v, val in [(C-A,49), (D-B,169), (D-C,25)]:
        ck(1, norm2(v) == val)
    for p, val in [((4,-2,-4),36), ((-4,12,6),196), ((12,-4,3),169), ((12,16,-15),625)]:
        ck(2, norm2(M(p)) == val)
    t = s.symbols("t", real=True)
    ck(3, set(s.solve(norm2(m(t,0,0)-m(-3,4,8))-144,t)) == {5,-11})
    ck(4, s.solve(norm2(m(0,t,0)-m(1,-3,7))-norm2(m(0,t,0)-m(5,7,-5)),t) == [2])
    rad = s.symbols("r", positive=True)
    P = m(4,-1,-1)
    ck(5, s.factor(norm2(P-m(rad,-rad,-rad))-rad**2) == 2*(rad-3)**2)
    ck(5, s.solve(norm2(P-m(rad,-rad,-rad))-rad**2,rad) == [3])
    for a,b,c in [(m(3,2,-5),m(1,-4,3),m(2,-1,-1)),(m(1,-4,3),m(-3,0,1),m(-1,-2,2)),(m(-3,0,1),m(3,2,-5),m(0,1,-2))]:
        ck(6,a+b==2*c)
    ck(7,norm2((m(3,2,-6)+m(-5,0,2))/2-m(2,-1,4))==49)
    a,b,c=s.symbols("a b c",real=True)
    X=m(a,b,c)
    for i,v in enumerate([b*b+c*c,c*c+a*a,a*a+b*b]):
        E=s.eye(3)[:,i]
        ck(8,s.expand(norm2(X-X.dot(E)*E)-v)==0)
    P=m(0,1,-2)
    A,B,C=m(3,1,2),m(4,-2,-2),m(0,5,1)
    for X in [A,B,C]:
        ck(9,norm2(P-X)==25)
    N=s.Matrix.vstack(2*(B-A).T,2*(C-A).T)
    rhs=m(norm2(B)-norm2(A),norm2(C)-norm2(A))
    u,v=s.symbols("u v")
    ck(9,s.solve(N*m(0,u,v)-rhs,[u,v])=={u:1,v:-2})
    S=m(2,1,-2)
    for p in [m(0,0,0),m(4,0,0),m(1,3,0),m(0,0,-4)]:
        ck(10,norm2(S-p)==9)
    ck(10,M([[4,0,0],[1,3,0],[0,0,-4]]).det()!=0)
    ck(11,(m(-2,-1,7)+m(4,-1,3))/2==m(1,-1,5))
    A,B,C=m(3,-1,2),m(1,2,-4),m(-1,1,2)
    ck(12,(B-A).cross(C-A)!=s.zeros(3,1))
    for opp,other,third,D in [(A,B,C,m(-3,4,-4)),(B,A,C,m(1,-2,8)),(C,A,B,m(5,0,-4))]:
        ck(12,opp+D==other+third)
    A,B=m(-1,8,3),m(9,-7,-2)
    for j,p in enumerate([m(1,5,2),m(3,2,1),m(5,-1,0),m(7,-4,-1)],1):
        ck(13,A+R(j,5)*(B-A)==p)
    A,C,D,B=m(-1,2,4),m(2,0,2),m(5,-2,0),m(8,-4,-2)
    ck(14,C-A==D-C==B-D)
    # 一般n的证明见正文；此处四点符号实例独立检查一阶矩与平方分解。
    xs=s.symbols("x0:4")
    G=sum(xs)/4
    ck(15,s.expand(sum(x-G for x in xs))==0)
    w=s.symbols("w0:4",positive=True)
    W=sum(w)
    G=sum(x*y for x,y in zip(xs,w))/W
    ck(16,s.simplify(sum(y*(x-G) for x,y in zip(xs,w)))==0)
    z=s.symbols("z")
    ck(16,s.simplify(sum(y*(x-z)**2 for x,y in zip(xs,w))-sum(y*(x-G)**2 for x,y in zip(xs,w))-W*(z-G)**2)==0)
    A,B=m(-1,6,6),m(3,-6,-2)
    for axis,t0,pt in [(2,R(3,4),m(2,-3,0)),(1,R(1,2),m(1,0,2)),(0,R(1,4),m(0,3,4))]:
        ck(17,A+t0*(B-A)==pt)
        ck(17,pt[axis]==0 and (B-A)[axis]!=0)
    A,B,C=m(1,-2,1),m(3,-3,-1),m(4,0,3)
    ck(18,(B-A).dot(C-A)==0)
    ck(18,[norm2(B-A),norm2(C-A),norm2(C-B)]==[9,17,26])
    A,B,C=m(a,b,c),m(b,c,a),m(c,a,b)
    T=(a-b)**2+(b-c)**2+(c-a)**2
    for v in [B-A,C-B,A-C]:
        ck(19,s.expand(norm2(v)-T)==0)
    ck(19,all(s.expand(e)==0 for e in (B-A).cross(C-A)+T*m(1,1,1)/2))
    ck(19,s.expand(norm2(A-(A+B+C)/3)-T/3)==0)
    A,B,E=m(2,-3,-5),m(-1,3,2),m(4,-1,7)
    C,D=m(6,1,19),m(9,-5,12)
    ck(20,(A+C)/2==E)
    ck(20,(B+D)/2==E)
    ck(20,(A-E).cross(B-E)!=s.zeros(3,1))


def gao_15_1():
    """高红铸教材及精解共有的习题十五第1题，三种曲面参数回代。"""
    key="GAO-T+GAO-S:习题十五-1"
    u,v=s.symbols("u v",real=True)
    x,y,z=s.cos(u),2*s.sin(u)*s.cos(v),2*s.sin(u)*s.sin(v)
    check(key,s.trigsimp(x*x+y*y/4+z*z/4-1)==0)
    x,y,z=s.cosh(u)*s.cos(v),2*s.cosh(u)*s.sin(v),2*s.sinh(u)
    check(key,s.trigsimp(x*x+y*y/4-z*z/4-1)==0)
    x,y,z=u,v,u*u-v*v/4
    check(key,s.simplify(x*x-y*y/4-z)==0)


def yang_1_3():
    """杨文茂、李全英，习题1.3第1—8题：柱面与球面坐标。"""
    def ck(q, condition):
        check(f"YANG:1.3-{q}", condition)

    pts = [
        ((4*s.cos(s.pi/4), 4*s.sin(s.pi/4), 3), (2*s.sqrt(2), 2*s.sqrt(2), 3)),
        ((4*s.cos(s.pi/4), 4*s.sin(s.pi/4), -3), (2*s.sqrt(2), 2*s.sqrt(2), -3)),
        ((3*s.cos(3*s.pi/2), 3*s.sin(3*s.pi/2), 5), (0, -3, 5)),
        ((5*s.cos(2*s.pi/3), 5*s.sin(2*s.pi/3), -2), (-s.Rational(5,2), 5*s.sqrt(3)/2, -2)),
        ((6*s.cos(s.pi), 6*s.sin(s.pi), 2), (-6, 0, 2)),
    ]
    for actual, expected in pts:
        ck(1, tuple(s.simplify(v) for v in actual) == expected)

    r = s.symbols("r", nonnegative=True, real=True)
    t, z = s.symbols("t z", real=True)
    ck(2, s.trigsimp((2*s.cos(t))**2 + (2*s.sin(t))**2 - 4) == 0)
    ck(2, s.simplify(r*s.sin(s.pi/4) - r*s.cos(s.pi/4)) == 0
       and s.simplify(r/s.sqrt(2) >= 0) == True)
    ck(2, s.simplify(s.Integer(-1) + 1) == 0)
    ck(2, s.simplify(5*s.cos(s.pi/2)) == 0
       and s.simplify(5*s.sin(s.pi/2) - 5) == 0)
    ck(2, s.trigsimp((4*s.cos(t))**2 + (4*s.sin(t))**2 - 16) == 0)
    ck(2, s.simplify(0*t) == 0)
    ck(2, s.simplify(r*s.sin(0)) == 0
       and s.simplify(r*s.cos(0) - r) == 0
       and s.simplify(r >= 0) == True)

    pts = [
        ((3*s.sin(s.pi/3)*s.cos(s.pi/4),
          3*s.sin(s.pi/3)*s.sin(s.pi/4),
          3*s.cos(s.pi/3)),
         (3*s.sqrt(6)/4, 3*s.sqrt(6)/4, s.Rational(3,2))),
        ((4*s.sin(s.pi/2)*s.cos(s.pi),
          4*s.sin(s.pi/2)*s.sin(s.pi),
          4*s.cos(s.pi/2)), (-4, 0, 0)),
        ((5*s.sin(2*s.pi/3)*s.cos(3*s.pi/2),
          5*s.sin(2*s.pi/3)*s.sin(3*s.pi/2),
          5*s.cos(2*s.pi/3)),
         (0, -5*s.sqrt(3)/2, s.Rational(-5,2))),
    ]
    for actual, expected in pts:
        ck(3, tuple(s.simplify(v) for v in actual) == expected)

    ck(4, s.trigsimp((3*s.sin(t)*s.cos(z))**2
       + (3*s.sin(t)*s.sin(z))**2 + (3*s.cos(t))**2 - 9) == 0)
    ck(4, s.simplify((r*s.sin(s.pi/3))**2
       - 3*(r*s.cos(s.pi/3))**2) == 0)
    ck(4, s.simplify(r*s.cos(s.pi/3) - r/2) == 0)
    ck(4, s.simplify(r*s.cos(s.pi/2)) == 0)
    ck(4, s.simplify(r*s.sin(t)*s.cos(3*s.pi/2)) == 0
       and s.simplify(r*s.sin(t)*s.sin(3*s.pi/2) + r*s.sin(t)) == 0)
    ck(4, s.simplify(4*s.cos(3*s.pi/4) + 2*s.sqrt(2)) == 0
       and s.simplify((4*s.sin(3*s.pi/4))**2 - 8) == 0)
    ck(4, s.simplify(5*s.sin(t)*s.sin(s.pi)) == 0
       and s.trigsimp((5*s.sin(t)*s.cos(s.pi))**2
                      + (5*s.cos(t))**2 - 25) == 0)
    ray = (s.sin(s.pi/4)*s.cos(s.pi/3),
           s.sin(s.pi/4)*s.sin(s.pi/3), s.cos(s.pi/4))
    ck(4, tuple(s.simplify(v/(s.sqrt(2)/4)) for v in ray)
       == (1, s.sqrt(3), 2))

    x0, y0, z0 = -s.sqrt(3)/4, s.Rational(-3,4), s.Rational(1,2)
    rc = s.simplify(s.sqrt(x0**2 + y0**2))
    rho = s.simplify(s.sqrt(x0**2 + y0**2 + z0**2))
    theta, phi = 4*s.pi/3, s.pi/3
    ck(5, rc == s.sqrt(3)/2)
    ck(5, rho == 1)
    ck(5, s.simplify(x0 - rc*s.cos(theta)) == 0
       and s.simplify(y0 - rc*s.sin(theta)) == 0)
    ck(5, s.simplify(x0 - rho*s.sin(phi)*s.cos(theta)) == 0
       and s.simplify(y0 - rho*s.sin(phi)*s.sin(theta)) == 0
       and s.simplify(z0 - rho*s.cos(phi)) == 0)

    r1, r2, th1, th2, z1, z2 = s.symbols(
        "r1 r2 th1 th2 z1 z2", real=True)
    p1 = s.Matrix([r1*s.cos(th1), r1*s.sin(th1), z1])
    p2 = s.Matrix([r2*s.cos(th2), r2*s.sin(th2), z2])
    d2 = s.expand(sum(v**2 for v in (p2-p1)))
    target = r1**2 + r2**2 - 2*r1*r2*s.cos(th2-th1) + (z2-z1)**2
    ck(6, s.trigsimp(d2-target) == 0)

    rho1, rho2, ph1, ph2, az1, az2 = s.symbols(
        "rho1 rho2 ph1 ph2 az1 az2", real=True)
    u1 = s.Matrix([s.sin(ph1)*s.cos(az1),
                   s.sin(ph1)*s.sin(az1), s.cos(ph1)])
    u2 = s.Matrix([s.sin(ph2)*s.cos(az2),
                   s.sin(ph2)*s.sin(az2), s.cos(ph2)])
    d2 = s.expand(sum(v**2 for v in (rho2*u2-rho1*u1)))
    target = rho1**2 + rho2**2 - 2*rho1*rho2*(
        s.sin(ph1)*s.sin(ph2)*s.cos(az2-az1)
        + s.cos(ph1)*s.cos(ph2))
    ck(7, s.trigsimp(d2-target) == 0)
    ck(7, s.trigsimp(u1.dot(u1)-1) == 0
       and s.trigsimp(u2.dot(u2)-1) == 0)

    th1 = s.Rational(201,5)*s.pi/180
    th2 = s.Rational(51,5)*s.pi/180
    ph1, ph2 = s.pi/4, s.pi/6
    cos_angle = s.trigsimp(
        s.sin(ph1)*s.sin(ph2)*s.cos(th2-th1)
        + s.cos(ph1)*s.cos(ph2))
    displacement2 = s.simplify(3**2 + 4**2 - 2*3*4*cos_angle)
    speed_mps = s.simplify(200*s.sqrt(displacement2))
    ck(8, cos_angle == 3*s.sqrt(6)/8)
    ck(8, displacement2 == 25 - 9*s.sqrt(6))
    ck(8, s.N(speed_mps, 12) > 343.7 and s.N(speed_mps, 12) < 343.9)


if __name__=="__main__":
    yang_1_2()
    yang_1_3()
    gao_15_1()
    for k,v in checks.items():
        print(f"{k}: {v}项通过")
    print(f"合计：{sum(checks.values())}项精确断言通过")
