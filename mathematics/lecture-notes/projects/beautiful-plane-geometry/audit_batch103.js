function audit(){
let checks=0;const counts={hyperbola:0,asymptote:0,apollonius:0};function ok(v){if(!v)throw Error("assertion "+checks);checks++;}
function positiveRoots(a,b,c){
 if(a===0n){if(b===0n)throw Error("constant polynomial");return -c*b>0n?1:0}
 if(c===0n)return -b*a>0n?1:0;
 const disc=b*b-4n*a*c;if(disc<0n)return 0;
 if(disc===0n)return -b*a>0n?1:0;
 // Independent sign/vertex criterion: normalize upward-opening parabola.
 if(a<0n){a=-a;b=-b;c=-c}
 if(c<0n)return 1;
 return b<0n?2:0;
}
for(let A=-12n;A<=12n;A++)for(let B=-12n;B<=12n;B++){
 if(!A&&!B)continue;const K=A*A-B*B;
 for(let h=-18n;h<=18n;h++){
  if(h===0n||h*h<=K)continue;
  const plus=positiveRoots(A+B,-2n*h,A-B),minus=positiveRoots(-A+B,-2n*h,-A-B);
  ok(plus+minus===(K===0n?1:2));
  if(K>0n){ok(plus===(h*A>0n?2:0));ok(minus===(h*A<0n?2:0))}
  if(K<0n){ok(plus===1);ok(minus===1)}
  counts.hyperbola++;
 }
}
for(let m=-12n;m<=12n;m++)for(let n=-12n;n<=12n;n++)for(let k=-12n;k<=12n;k++){
 if(!m||!n||!k)continue;
 const disc=(m*n)**2n-4n*m*n*k;
 ok((disc===0n)===(m*n===4n*k));
 if(m*n===-4n*k)ok(disc>0n);
 counts.asymptote++;
}
for(let r=1n;r<=30n;r++)for(let s=1n;s<=30n;s++)for(let d=1n;d<=8n;d++){
 const Q=r*r-s*s,C=r*r*d,L=r*s*d;
 if(Q===0n){ok(-2n*r*r*d*d+2n*r*r*d*d===0n);counts.apollonius++;continue;}
 const Pn=r*d,Pd=r+s,En=r*d,Ed=r-s;
 ok(Q*Pn*Pn-2n*r*r*d*Pn*Pd+r*r*d*d*Pd*Pd===0n);
 ok(Q*En*En-2n*r*r*d*En*Ed+r*r*d*d*Ed*Ed===0n);
 ok(Q*(Pn*Ed+En*Pd)===2n*C*Pd*Ed);
 ok((Q*(En*Pd-Pn*Ed))**2n===4n*L*L*(Pd*Ed)**2n);
 counts.apollonius++;
}
return {checks,...counts};
}
console.log(JSON.stringify(audit()));
