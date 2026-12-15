"use strict";
const count=(()=>{
// Finite independent numerical checks, not proofs.
let checks=0;function ok(c,m){if(!c)throw Error(m);checks++;}
const r=Math.exp(-1),C=1/(1-r),D=-r*(1+r)/(2*(1-r)**3);
for(const n of [10,20,50,100,500,1000,5000]){
 let s=0;
 for(let j=0;j<n;j++){const z=Math.exp(n*Math.log1p(-j/n));s+=z;ok(z<=Math.exp(-j)+1e-14,"geometric majorant");if(j<=n/2)ok(n*(Math.exp(-j)-z)<=j*j*Math.exp(-j)+1e-12,"uniform tail");}
 ok(Math.abs(n*(s-C)-D)<3/n,"endpoint coefficient");
}
function root(a,side){let l=0,h=Math.PI/2;for(let j=0;j<65;j++){let m=(l+h)/2;if((a+side*m)*Math.sin(m)>1)h=m;else l=m;}return(l+h)/2;}
for(const k of [1,2,4,8,16,32,64,100]){
 const a=2*k*Math.PI,b=(2*k+1)*Math.PI,h=root(a,1),d=root(b,-1);
 ok(Math.abs((a+h)*Math.sin(h)-1)<1e-12,"left root");ok(Math.abs((b-d)*Math.sin(d)-1)<1e-12,"right root");
 ok(Math.abs(a**3*(h-1/a)+5/6)<10/a**2,"left correction");ok(Math.abs(b**3*(d-1/b)-7/6)<15/b**2,"right correction");
}
for(const e of [.1,.03,.01,.003,.001])for(const T of [.1,.5,1,2,Math.PI,4,8]){
 const w=1+e/2,star=Math.min(T,Math.PI),target=Math.sin(star/2);
 const z=s=>[Math.sin(w*s/e)*Math.sin(s/2)/w,Math.cos(w*s/e)*Math.sin(s/2)+e/(2*w)*Math.sin(w*s/e)*Math.cos(s/2)];
 for(let k=0;k<=20;k++){const s=T*k/20,[y,p]=z(s);ok(Math.abs(Math.hypot(y,p)-Math.abs(Math.sin(s/2)))<=e,"energy envelope");}
 const j=Math.floor((w*star/e-Math.PI/2)/Math.PI);
 if(j>=0){const s=e/w*(Math.PI/2+j*Math.PI),[y]=z(s);ok(s<=star+1e-12&&star-s<=Math.PI*e/w+1e-12,"phase selection");ok(Math.abs(Math.abs(y)-target)<=2*e,"max limit");}
}
return checks;
})();
console.log(count+' finite checks passed');
