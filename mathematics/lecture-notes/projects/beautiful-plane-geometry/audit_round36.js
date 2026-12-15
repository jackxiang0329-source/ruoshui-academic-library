function audit(){
 let count=0,max=0;
 const check=(a,b)=>{const z=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(z>1e-9)throw Error("residual "+z);count++;max=Math.max(max,z);};
 const dot=(u,v)=>u[0]*v[0]+u[1]*v[1],sq=u=>dot(u,u),sub=(u,v)=>u.map((x,i)=>x-v[i]);
 for(let i=1;i<=240;i++){
  const b=0.5+(i%19)*.23,a=b+.3+(i%17)*.17,A=a*a,B=b*b,c=A-B;
  const lam=B-.2-(i%13)*.34,mu=B+c*(.1+(i%9)*.1);
  const X=(l,m)=>[Math.sqrt((A-l)*(A-m)/c),Math.sqrt((B-l)*(m-B)/c)];
  const P=X(lam,mu),[x,y]=P;
  check(x*x/(A-lam)+y*y/(B-lam),1);check(x*x/(A-mu)+y*y/(B-mu),1);
  const coeff=x*x+y*y-A-B,constant=A*B-B*x*x-A*y*y;
  check(lam*lam+coeff*lam+constant,0);check(mu*mu+coeff*mu+constant,0);
  const L=[-x/(2*(A-lam)),-y/(2*(B-lam))],M=[-x/(2*(A-mu)),y/(2*(mu-B))];
  check(dot(L,M),0);check(sq(L),(mu-lam)/(4*(A-lam)*(B-lam)));check(sq(M),(mu-lam)/(4*(A-mu)*(mu-B)));
  const l2=lam-.7,m2=B+c*.55,Q=X(lam,m2),LP=X(l2,mu),LQ=X(l2,m2);
  check(sq(sub(P,LQ)),sq(sub(Q,LP)));check(sq(LP)-sq(P),lam-l2);
  const yy=.2+(i%11)*.2,xx=Math.sqrt(c)+.3,inside=Math.sqrt(c)*.5;
  check(yy*yy/(B-(B-yy*yy)),1);check(xx*xx/(A-(A-xx*xx)),1);check(inside*inside/(A-(A-inside*inside)),1);
  for(const t of [.1,.6,1.3,2.2]){
   const u=[a*Math.cos(t),b*Math.sin(t)],v=[-a*Math.sin(t),b*Math.cos(t)];
   check(sq(u)+sq(v),A+B);check(u[0]*v[1]-u[1]*v[0],a*b);
   const area=4*a*b/Math.abs(Math.sin(t));if(area<4*a*b-1e-9)throw Error("area bound");
  }
 }
 const x=Math.sqrt(5.4),y=Math.sqrt(1.6);
 check(x*x/9+y*y/4,1);check(x*x/3-y*y/2,1);
 const e=-4*x/(9*y),h=9*y/(4*x);check(e*h,-1);
 return {count,max};
}
console.log(audit());
