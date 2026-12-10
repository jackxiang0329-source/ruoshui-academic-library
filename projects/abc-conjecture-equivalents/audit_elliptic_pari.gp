\\ PARI/GP完整局部约化：与Python部分Tate分支逐项比较的机器可读输出。
\\ 每行 ABC_ROW 后为整数向量；Python入口负责覆盖率、退出状态及一致性验收。
audit(a,b)={
  my(E=ellinit([0,b-a,0,-a*b,0]),M=ellminimalmodel(E),N=ellglobalred(E)[1],P=factor(2*abs(M.disc))[,1],L);
  L=vector(#P,i,my(R=elllocalred(M,P[i])); [P[i],R[1],R[2],R[4]]);
  print("ABC_ROW ",[a,b,M.disc,N,L]);
};
for(c=2,80,for(a=1,c-1,if(gcd(a,c-a)==1,audit(a,c-a))));
audit(-1,32);
print("ABC_END");
quit;
