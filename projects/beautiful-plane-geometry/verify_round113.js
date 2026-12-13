let count=0;
const ck=(a,b)=>{if(!Number.isFinite(a)||!Number.isFinite(b)||Math.abs(a-b)>1e-8*Math.max(1,Math.abs(a),Math.abs(b)))throw Error(a+" != "+b);count++};
const ok=x=>ck(x?1:0,1);
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],norm=a=>Math.hypot(...a),gcd=(a,b)=>b?gcd(b,a%b):a;
for(let n=3;n<=35;n++)for(let m=1;m<n/2;m++)if(gcd(m,n)===1){const r=Math.cos(m*Math.PI/n),step=2*Math.acos(r);ck(n*step,2*m*Math.PI);for(let k=1;k<n;k++)ok(k*m%n!==0)}
for(let i=1;i<=24;i++)for(let j=1;j<=20;j++){
 const R=1+i/8,d=R*j/23,r=(R*R-d*d)/(2*R),f=(R*R-d*d)/Math.sqrt(2*(R*R+d*d));
 ok(r>0&&r+d<R);ck(d*d,R*(R-2*r));ok(f>0&&f+d<R);ck(1/(R-d)**2+1/(R+d)**2,1/f**2);ck(R*R+f*f-f*Math.sqrt(4*R*R+f*f),d*d);
 const theta=j*Math.PI/10,P=[R*Math.cos(theta),R*Math.sin(theta)],I=[d,0],v=sub(I,P),dist=norm(v),tangent=[-Math.sin(theta),Math.cos(theta)],inward=[-Math.cos(theta),-Math.sin(theta)],gamma=Math.atan2(dot(v,inward),dot(v,tangent)),r1=(R-d)/4,r2=(R-d)/2,g1=gamma-Math.asin(r1/dist),g2=gamma-Math.asin(r2/dist);
 ok(g2>0&&g1>g2&&g1<Math.PI);for(const [g,rho] of [[g1,r1],[g2,r2]]){const q=[R*Math.cos(theta+2*g),R*Math.sin(theta+2*g)],l=sub(q,P);ck(Math.abs(l[0]*v[1]-l[1]*v[0])/norm(l),rho)}
 const a=1+i/7,b=.5+j/30,eta=a*a*b*b/(a*a+b*b),s1=1-eta/(a*a),s2=1-eta/(b*b);ck(s1+s2,1);
 const N=[Math.cos(theta),Math.sin(theta)],V=[-N[1],N[0]],h=Math.sqrt(s1*N[0]**2+s2*N[1]**2),L=Math.sqrt(1-h*h),p=[h*N[0]-L*V[0],h*N[1]-L*V[1]],q=[h*N[0]+L*V[0],h*N[1]+L*V[1]];ck(norm(p),1);ck(norm(q),1);ck(L*L,s1*V[0]**2+s2*V[1]**2);
 const points=[p,q,p.map(x=>-x),q.map(x=>-x)].map(x=>[a*x[0],b*x[1]]);
 for(let k=0;k<4;k++){const X=points[k],prev=points[(k+3)%4],next=points[(k+1)%4],vin=sub(X,prev),vout=sub(next,X),u=vin.map(x=>x/norm(vin)),w=vout.map(x=>x/norm(vout)),n=[X[0]/(a*a),X[1]/(b*b)],coef=2*dot(u,n)/dot(n,n);ck(u[0]-coef*n[0],w[0]);ck(u[1]-coef*n[1],w[1])}
}
console.log(`round113: ${count} checks passed`);