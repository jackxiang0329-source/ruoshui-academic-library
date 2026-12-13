function audit(){
let checks=0;const counts={lambert:0,marion:0,tangent:0,weighted:0,median:0};const ok=(v,l)=>{if(!v)throw Error(l+" at "+checks);checks++};
for(let i=-12n;i<=12n;i++)for(let j=i+1n;j<=12n;j++)for(let k=j+1n;k<=12n;k++){
 const s=i+j+k,p=i*j+j*k+k*i,q=i*j*k,F=(x,y)=>x*x+y*y-(1n+p)*x+(q-s)*y+p;
 for(const [u,v] of [[i,j],[j,k],[k,i]])ok(F(u*v,u+v)===0n,"093 intersection");
 ok(F(1n,0n)===0n,"093 focus");counts.lambert++;
}
for(let n=1n;n<=30n;n++)for(let m=n+1n;m<=60n;m++){
 const d1=m+2n*n,d2=2n*m+n,D=d1*d2;
 const p=[[m*d2,n*d2],[m*d1,m*d1],[n*d2,m*d2],[n*d1,m*d1],[n*d2,n*d2],[m*d1,n*d1]];
 let twice=0n;
 for(let i=0;i<6;i++){const [x,y]=p[i],[u,v]=p[(i+1)%6];twice+=x*v-y*u;const z=D-x-y;ok(x>0n&&y>0n&&z>0n,"265 positivity");for(const [a,b] of [[x,y],[y,z],[z,x]])ok(n*a<=m*b&&n*b<=m*a,"265 ratio");}
 ok(twice===2n*(m-n)**2n*D,"265 shoelace");counts.marion++;
}
for(let u=1n;u<=100n;u++)for(let v=1n;v<=100n;v++){
 const den=u+v,N=u*v,x=2n*u*N,z=2n*u*v*den;
 ok(z-x===2n*v*N,"230 right tangency");
 ok(x>0n&&x<z,"230 order");
 ok(N<u*den&&N<v*den,"230 radius smaller");
 const R=u*u*den*den,r=N*N,S=v*v*den*den;
 ok((x*den)**2n+(R-r)**2n===(R+r)**2n,"230 left circle");
 ok(((z-x)*den)**2n+(S-r)**2n===(S+r)**2n,"230 right circle");counts.tangent++;
}
for(let a=1n;a<=10n;a++)for(let b=1n;b<=10n;b++)for(let c=1n;c<=10n;c++){
 if(a+b<=c||b+c<=a||c+a<=b)continue;
 for(let wa=1n;wa<=4n;wa++)for(let wb=1n;wb<=4n;wb++)for(let wc=1n;wc<=4n;wc++){
 const T=a*a*wb*wc+b*b*wa*wc+c*c*wa*wb;
 const A=a*wb*wc,B=b*wa*wc,C=c*wa*wb;
 ok(a*A+b*B+c*C===T,"140 constraint");
 ok(wa*A*A+wb*B*B+wc*C*C===wa*wb*wc*T,"140 min norm");
 for(const k of [-2n,1n,3n]){
 const x=A+k*b,y=B-k*a,z=C;
 ok(a*x+b*y+c*z===T,"140 feasible signed distance");
 ok(wa*x*x+wb*y*y+wc*z*z-wa*wb*wc*T===wa*(x-A)**2n+wb*(y-B)**2n+wc*(z-C)**2n,"140 exact remainder");}
 counts.weighted++;
 }
}
for(let u=0;u<=50;u++)for(let k=1;k<=40;k++){
 const x=u/100,y=k/100;const a=1,b=Math.hypot(x-1,y),c=Math.hypot(x,y);
 const m=Math.hypot(x-.5,y)+Math.hypot((x+1)/2,y/2)+Math.hypot(x/2-1,y/2);
 ok(m/(a+b+c)>.75&&m/(a+b+c)<1,"193 strict bounds");counts.median++;
}
return {checks,...counts}}
console.log(JSON.stringify(audit()));
