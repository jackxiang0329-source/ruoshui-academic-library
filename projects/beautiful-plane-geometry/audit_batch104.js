function audit(){let checks=0,triples=0,boundaries=0;const ok=v=>{if(!v)throw Error("assertion "+checks);checks++};for(let x=1n;x<=24n;x++)for(let y=1n;y<=24n;y++)for(let z=1n;z<=24n;z++){const s=x+y+z,a=y+z,b=z+x,c=x+y;const D=(x-y)**2n+(y-z)**2n+(z-x)**2n,T=x*(y-z)**2n+y*(z-x)**2n+z*(x-y)**2n;ok(2n*(s**3n-27n*x*y*z)===s*D+6n*T);ok((T===0n)===(x===y&&y===z));const hA=(z-x)*c+(y-x)*b,hB=(z-y)*c+(x-y)*a,hC=(y-z)*b+(x-z)*a;
ok(hA*a+hB*b+hC*c===0n);ok((hA===0n&&hB===0n&&hC===0n)===(x===y&&y===z));triples++}
for(let R=1n;R<=30n;R++)for(let j=-2n*R;j<=2n*R;j++)for(let y=1n;y<R;y++){const v=2n*(j-R)*y+R*R-j*j;ok(v===(R-y)**2n-(y-j)**2n);if(j>=R||j<=-R)ok((v===0n)===(j===R)&&v<=0n);boundaries++}return {checks,triples,boundaries}}
console.log(JSON.stringify(audit()));
