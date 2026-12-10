\\ 完整PARI/GP交叉校验入口；本轮环境未安装GP，尚未运行。
\\ 运行：gp -q audit_elliptic_pari.gp
audit(a,b)={
  my(c=a+b,E=ellinit([0,b-a,0,-a*b,0]),M=ellminimalmodel(E),N=ellglobalred(E)[1],P=factor(2*abs(M.disc))[,1]);
  print([a,b,c,M.disc,N]);
  for(i=1,#P,print([P[i],elllocalred(E,P[i])]));
};
audit(1,1);
audit(1,2);
audit(1,3);
audit(1,8);
audit(3,16);
audit(3,32);
audit(-1,32);
quit;
