'use strict';
function tests(){let n=0;const t=(v,m)=>{if(!v)throw Error(m);n++};function integ(f,l,h,N=20000){let s=0;for(let k=0;k<N;k++)s+=f(l+(h-l)*(k+.5)/N);return s*(h-l)/N}
for(const al of [.1,.3,.5,.7,.9])for(const x of [-1e-5,1e-5,-1e-6,1e-6]){const hp=z=>-al/(al+1)*(1-z)**(al+1)-(1+z)*(1-z)**al;const val=(hp(x)-hp(0))/x+Math.abs(x)**al/(al+1);t(Math.abs(val-(2*al-1))<.4*Math.abs(x)**al+0.4,"078 smooth correction");t(Math.abs((hp(x)-hp(0))/x-(2*al-1))<.0001,"078 smooth derivative")}
const fac=j=>{let f=1;for(let k=1;k<=j;k++)f*=k;return f};const coeff=[1];for(let j=1;j<=4;j++){let v=1/fac(2*j);for(let k=1;k<=j;k++)v-=coeff[j-k]/fac(2*k+1);coeff.push(v)}t(Math.abs(coeff[4]+1/4725)<1e-15,"079 series");
for(const N of [100,200,500,1000]){let mu=(N+.5)/(3*N+1),v=mu*(1-mu)/(3*N+2);t(Math.abs(N*N*(v-2/(27*N))+7/162)<.001,"080 variance")}
for(const h of [.5,1,2,3])for(const z of [.001,.002,.004,.008]){const a=h/z,A=h*(1-(1+z)*(Math.log1p(z)/z)**2)/2;const v=a**3*(A-h**3/(24*a*a));t(Math.abs(v+h**4/24)<.02*(1+h**4),"081 area")}
for(let j=0;j<=40;j++){const d=j/20,b=Math.max(d,2-d),f=x=>x>=0&&x<=2?x*(2-x):0;const V=2*Math.PI*integ(r=>r*Math.max(f(d+r),f(d-r)),0,b);t(Math.abs(V-Math.PI*b**3*(4-b)/6)<1e-6,"082 volume")}
for(const a of [.5,1,2,3]){for(const k of [0,1]){const m=integ(v=>{const x=v/(1-v),X=3*a*x/(1+x**3);return X**4*x**k/(4*(1-v)**2)},0,1);const target=k===0?2*Math.PI*a**4/(3*Math.sqrt(3)):9*a**4/8;t(Math.abs(m-target)<1e-8*(1+target),"083 moments")}}
return n}
console.log('通过：'+tests());
