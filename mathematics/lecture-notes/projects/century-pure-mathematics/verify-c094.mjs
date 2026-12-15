// C094：原刊394页表1，独立整数枚举；不依赖外部凸包库。
// Node.js Number 在本程序中仅用于绝对值 < 2^53 的整数运算。
export function verify(){
const V=[];
for(let i=0;i<4;i++)for(const s of [1,-1]){const a=[0,0,0,0,1];a[i]=s*(i<2?18:45);V.push(a);}
for(const [i,j,n] of [[0,1,15],[2,3,30],[1,2,0],[0,3,0]])for(const t of [1,-1])for(const s of [1,-1]){const a=[0,0,0,0,1];a[i]=s*(n||10);a[j]=t*(n||40);V.push(a);}
for(const a of V.slice())V.push([a[3],a[2],a[0],a[1],-1]);
const d3=(a,b,c,d,e,f,g,h,i)=>a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g);
function d4(a,b,c,d,i,j,k,l){return a[i]*d3(b[j],b[k],b[l],c[j],c[k],c[l],d[j],d[k],d[l])-a[j]*d3(b[i],b[k],b[l],c[i],c[k],c[l],d[i],d[k],d[l])+a[k]*d3(b[i],b[j],b[l],c[i],c[j],c[l],d[i],d[j],d[l])-a[l]*d3(b[i],b[j],b[k],c[i],c[j],c[k],d[i],d[j],d[k]);}
const sub=(x,y)=>x.map((v,i)=>v-y[i]);const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const F=new Map();let tested=0;
for(let i=0;i<44;i++){const D=V.map(x=>sub(x,V[i]));
for(let j=i+1;j<45;j++)for(let k=j+1;k<46;k++)for(let l=k+1;l<47;l++)for(let m=l+1;m<48;m++){
tested++;const a=D[j],b=D[k],c=D[l],d=D[m];const n=[d4(a,b,c,d,1,2,3,4),-d4(a,b,c,d,0,2,3,4),d4(a,b,c,d,0,1,3,4),-d4(a,b,c,d,0,1,2,4),d4(a,b,c,d,0,1,2,3)];if(n.every(x=>x===0))continue;let pos=false,neg=false;const eq=[];for(let t=0;t<48;t++){const v=dot(n,D[t]);if(v>0)pos=true;else if(v<0)neg=true;else eq.push(t);if(pos&&neg)break;}if(!(pos&&neg)){F.set(eq.join(","),eq);}}}
const faces=[...F.values()]; const top=faces.findIndex(f=>f.length===24&&f.every(x=>x<24)),bottom=faces.findIndex(f=>f.length===24&&f.every(x=>x>=24));
const actual=V.every((_,i)=>{const inc=faces.filter(f=>f.includes(i));return inc.length&&V.every((_,j)=>j===i||inc.some(f=>!f.includes(j)));});
function ridge(inter){if(inter.length<4)return false;const D=inter.slice(1).map(i=>sub(V[i],V[inter[0]]));for(let a=0;a<D.length-2;a++)for(let b=a+1;b<D.length-1;b++)for(let c=b+1;c<D.length;c++)for(let i=0;i<3;i++)for(let j=i+1;j<4;j++)for(let k=j+1;k<5;k++)if(d3(D[a][i],D[a][j],D[a][k],D[b][i],D[b][j],D[b][k],D[c][i],D[c][j],D[c][k])!==0)return true;return false;}
const adj=faces.map(()=>[]);let edges=0;for(let i=0;i<faces.length;i++)for(let j=i+1;j<faces.length;j++){const inter=faces[i].filter(x=>faces[j].includes(x));if(ridge(inter)){adj[i].push(j);adj[j].push(i);edges++;}}
if(top<0||bottom<0)throw Error("底面缺失");
const dist=faces.map(()=>-1),queue=[top];dist[top]=0;for(let i=0;i<queue.length;i++)for(const j of adj[queue[i]])if(dist[j]===-1){dist[j]=dist[queue[i]]+1;queue.push(j);}
return {tested,vertices:V.length,allVerticesExtreme:actual,facets:faces.length,edges,width:dist[bottom],layers:Array.from({length:Math.max(...dist)+1},(_,i)=>dist.filter(x=>x===i).length),connected:queue.length===faces.length};
}
const result=verify();
if(result.tested!==1712304||result.vertices!==48||!result.allVerticesExtreme||result.facets!==322||result.edges!==896||result.width!==6||!result.connected||result.layers.join(",")!=="1,32,64,96,96,32,1")throw Error("C094证书不匹配");
console.log(JSON.stringify(result,null,2));
