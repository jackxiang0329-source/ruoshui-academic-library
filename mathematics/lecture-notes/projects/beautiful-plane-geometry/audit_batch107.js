function audit(){
 let checks=0;const counts={circle:0,median:0,segment:0,arrangement:0};const ok=(p,m)=>{if(!p)throw Error(m+" "+checks);checks++};
 const sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],conj=a=>[a[0],-a[1]],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],norm=a=>a[0]**2n+a[1]**2n;
 const pts=[];for(let x=-2n;x<=2n;x++)for(let y=-2n;y<=2n;y++)pts.push([x,y]);
 for(let i=0;i<pts.length;i++)for(let j=i+1;j<pts.length;j++)for(let k=j+1;k<pts.length;k++)for(let h=k+1;h<pts.length;h++){
 const [a,b,c,d]=[pts[i],pts[j],pts[k],pts[h]],N=mul(sub(d,a),sub(b,c)),D=mul(sub(d,c),sub(b,a));
 const B=sub(b,a),C=sub(c,a),E=sub(d,a);
 const det=cross(B,C)*norm(E)-cross(B,E)*norm(C)+cross(C,E)*norm(B);
 ok((mul(N,conj(D))[1]===0n)===(det===0n),"120 circle/line determinant");counts.circle++;}
 for(let a=1n;a<=40n;a++)for(let b=1n;b<=40n;b++)for(let c=1n;c<=40n;c++){
 if(a+b<=c||b+c<=a||c+a<=b)continue;
 const A=a*a,B=b*b,C=c*c,u=2n*B+2n*C-A,v=2n*C+2n*A-B,w=2n*A+2n*B-C;
 ok(u>0n&&v>0n&&w>0n,"192 positive");
 for(const [x,y,z,target] of [[u,v,w,A],[v,w,u,B],[w,u,v,C]])ok(2n*y+2n*z-x===9n*target,"192 twice median");
 ok(u+v+w===3n*(A+B+C),"191 sum");
 // Heron 16 area² is homogeneous in squared lengths: 4m²=u, etc.
 const heron=(x,y,z)=>2n*(x*y+y*z+z*x)-x*x-y*y-z*z;
 ok(heron(u,v,w)===9n*heron(A,B,C),"192 area");
 counts.median++;}
 const hull=(p)=>{const a=[...new Map(p.map(v=>[v.join(","),v])).values()].sort((a,b)=>a[0]<b[0]?-1:a[0]>b[0]?1:a[1]<b[1]?-1:a[1]>b[1]?1:0);const half=xs=>{const h=[];for(const v of xs){while(h.length>=2&&cross(sub(h.at(-1),h.at(-2)),sub(v,h.at(-1)))<=0n)h.pop();h.push(v)}return h};return [...half(a).slice(0,-1),...half(a.reverse()).slice(0,-1)]};
 const area2=p=>p.reduce((sum,v,i)=>sum+cross(v,p[(i+1)%p.length]),0n);
 for(let a=1n;a<=8n;a++)for(let b=1n;b<=8n;b++)for(let x=-6n;x<=6n;x++)for(let y=-6n;y<=6n;y++){
 if(x===0n&&y===0n)continue;
 const p=[[0n,0n],[a,0n],[a,b],[0n,b]],q=p.map(v=>[v[0]+x,v[1]+y]);
 const abs=v=>v<0n?-v:v;
 ok(area2(hull([...p,...q]))===2n*(a*b+a*abs(y)+b*abs(x)),"166 segment area");counts.segment++;}
 const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
 const norm3=p=>{const g=gcd(gcd(p[0],p[1]),p[2]);let q=p.map(x=>x/g);if(q.find(x=>x!==0)<0)q=q.map(x=>-x);return q.join(",")};
 const c3=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
 const checkArrangement=(lines,sharp)=>{const points=new Map;for(let i=0;i<lines.length;i++)for(let j=i+1;j<lines.length;j++){const key=norm3(c3(lines[i],lines[j]));if(!points.has(key))points.set(key,new Set);points.get(key).add(i);points.get(key).add(j);}
 let t2=0, rhs=3;for(const v of points.values()){const k=v.size;if(k===2)t2++;if(k>=4)rhs+=k-3}ok(t2>=rhs,"281 inequality");if(sharp)ok(t2===rhs,"281 equality family");counts.arrangement++;};
 for(let n=3;n<=50;n++)checkArrangement([...Array.from({length:n},(_,i)=>[1,i,0]),[0,0,1]],true);
 let seed=107;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed;};
 for(let z=0;z<600;z++){const lines=[[1,0,0],[0,1,0],[0,0,1]];const set=new Set(lines.map(norm3));while(lines.length<3+z%12){const v=Array.from({length:3},()=>Number(rand()%15)-7);if(v.every(x=>x===0))continue;const key=norm3(v);if(set.has(key))continue;set.add(key);lines.push(v)}checkArrangement(lines,false);}
 return {checks,...counts};
}
console.log(JSON.stringify(audit()));
