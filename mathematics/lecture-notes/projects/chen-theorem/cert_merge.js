'use strict';
// 输入为 cert_double_sieve.js 与 cert_fouvry.js 已验证的整数端点。
function mergeCertificate(){const J=10n**15n,n=3344156871878262n;const half=[5172402827876880n,23624309912510n,184946203423020n],strong=[5161956935944999n,23309818845844n,182859411930934n];const d=half.reduce((v,x,i)=>v+x-strong[i],0n);if(d!==12847174490633n)throw Error("端点差");const a=n-d,b=4n*n-d;if(a!==3331309697387629n||b!==13363780313022415n||1000n*a<=832n*4n*J||1000n*b<=835n*16n*J)throw Error("严格比较");return {half:{numerator:String(a),denominator:String(4n*J)},mixed:{numerator:String(b),denominator:String(16n*J),conditional:true}}}
console.log(JSON.stringify(mergeCertificate(),null,2));
