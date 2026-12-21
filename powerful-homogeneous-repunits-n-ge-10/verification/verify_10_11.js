// Exact finite exclusions for R_10 and R_11 under cutoffs in paper.md.
// Run with Node.js. No dependencies.
'use strict';
const assert = require('node:assert/strict');

{

function gcd(a,b){while(b){let t=a%b;a=b;b=t}return a}
function primes(N){let c=new Uint8Array(N+1),ps=[];for(let p=2;p<=N;p++)if(!c[p]){ps.push(p);for(let k=p*p;k<=N;k+=p)c[k]=1}return ps}
function square(n){let r=Math.round(Math.sqrt(n));return r*r===n}
function cube(n){let r=Math.round(Math.cbrt(n));return r*r*r===n}
function maybePowerful(n,ps){for(let p of ps){if(p*p>n)return n===1;if(n%p===0){n/=p;if(n%p!==0)return false;while(n%p===0)n/=p}}return n===1||square(n)||cube(n)}
function run10(){const ps=primes(1200);let pairs=0,first=0,both=0,survivors=[];for(let a=2;a<1000;a++)for(let b=1;b<a;b++)if(gcd(a,b)===1){pairs++;let R=a*a*a*a+a*a*a*b+a*a*b*b+a*b*b*b+b*b*b*b;if(!maybePowerful(R,ps))continue;first++;let T=a*a*a*a*a+b*b*b*b*b;if(maybePowerful(T,ps)){both++;survivors.push([a,b,R,T])}}return {pairs,first,both,survivors}}

const result = run10();
console.log(JSON.stringify(result));
assert.deepEqual(result, {"pairs":303791,"first":2,"both":0,"survivors":[]});
}

{

function ps(N){let c=new Uint8Array(N+1),a=[];for(let p=2;p<=N;p++)if(!c[p]){a.push(p);for(let k=p*p;k<=N;k+=p)c[k]=1}return a}
function gcd(a,b){while(b){let t=a%b;a=b;b=t}return a}
function R(n,a,b){a=BigInt(a);b=BigInt(b);return (a**BigInt(n)-b**BigInt(n))/(a-b)}
function isqrt(n){if(n===0n)return 0n;let r=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let t=(r+n/r)>>1n;if(t>=r)return r;r=t}}
function squareSieve(n,A,P=331){
const maxword=Math.ceil(A/32), data=[];
for(const p of ps(P)){
let sq=new Uint8Array(p), good=new Uint8Array(p);for(let x=0;x<p;x++)sq[x*x%p]=1;
for(let x=0;x<p;x++){let r=1;for(let i=1;i<n;i++)r=(r*x+1)%p;good[x]=sq[r]}
let total=good.reduce((a,b)=>a+b,0);if(total===p)continue;
let masks=new Uint32Array(p*p), res=new Uint16Array(maxword);for(let j=0;j<maxword;j++)res[j]=(32*j)%p;
for(let v=0;v<p;v++){
let row=new Uint8Array(p);if(v===0){row.fill(1);row[0]=0}else{for(let k=0;k<p;k++)row[(v*k)%p]=good[k]}
let m=0;for(let j=0;j<32;j++)m|=row[j%p]<<j;
for(let j=0;j<p;j++){masks[v*p+j]=m;m=(m>>>1)|(row[(j+32)%p]<<31)}
}
data.push({p,masks,res,rate:total/p})
}
data.sort((a,b)=>a.rate-b.rate);
let words=new Uint32Array(maxword), idx=new Uint16Array(maxword), rem=0, coprime=0, hits=[];
for(let a=2;a<A;a++){
let nw=Math.ceil(a/32);for(let i=0;i<nw;i++){idx[i]=i;words[i]=0xffffffff}words[0]&=0xfffffffe;if(a%32)words[nw-1]&=(2**(a%32)-1)>>>0;
let k=nw;
for(const d of data){let v=(a%d.p)*d.p, j=0;for(let q=0;q<k;q++){let i=idx[q];let u=words[i]&d.masks[v+d.res[i]];if(u){words[i]=u;idx[j++]=i}}k=j;if(!k)break}
for(let q=0;q<k;q++){let i=idx[q],w=words[i]>>>0;while(w){let bit=31-Math.clz32(w&(-w)),b=32*i+bit;w=(w&(w-1))>>>0;rem++;if(gcd(a,b)!==1)continue;coprime++;let N=R(n,a,b);let y=isqrt(N);if(y*y===N)hits.push([a,b]);}}
}
return {n,A,P,activePrimes:data.length,rem,coprime,hits}
}

const result = squareSieve(11,35000);
console.log(JSON.stringify(result));
assert.deepEqual(result, {"n":11,"A":35000,"P":331,"activePrimes":65,"rem":0,"coprime":0,"hits":[]});
}

{

function primes(N){let c=new Uint8Array(N+1),ps=[];for(let p=2;p<=N;p++)if(!c[p]){ps.push(p);for(let k=p*p;k<=N;k+=p)c[k]=1}return ps}
function gcd(a,b){while(b){let t=a%b;a=b;b=t}return a}
function powmod(a,n,p){let r=1;while(n){if(n%2)r=r*a%p;a=a*a%p;n=Math.floor(n/2)}return r}
function mod(x,M){return (x%M+M)%M}
function isqrt(n){let r=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){let t=(r+n/r)>>1n;if(t>=r)return r;r=t}}
function cubeSearch(A=9810,P=5000000){
let map=new Map(), eligible=0, roots=0, incidences=0;
function add(a,b,p){if(a<=1||a>=A||b<=0||b>=a||gcd(a,b)!==1)return;incidences++;let k=a*A+b;if(!map.has(k)) map.set(k,[]);map.get(k).push(p)}
for(let p of primes(P)){if(p%11!==1)continue;eligible++;let g=2,r=1;while(r===1){r=powmod(g,(p-1)/11,p);g++}let P0=BigInt(p),M=P0**3n,x=BigInt(r);let di=BigInt(powmod((11*powmod(r,10,p))%p,p-2,p));
for(let k=1;k<=2;k++){let m=P0**BigInt(k);x+=m*mod(-((x**11n-1n)/m)*di,P0)}
let z=1n;
for(let j=1;j<=10;j++){z=z*x%M;roots++;if(M>2n*BigInt(A)**2n){
let u=z,v=M,den0=1n,den1=0n;while(v){let q=u/v;[u,v]=[v,u%v];let den=q*den1+den0;den0=den1;den1=den;if(den>=BigInt(A))break;if(den>=2n){let b=Number((den*z)%M);if(b<Number(den))add(Number(den),b,p)}}
}else{let m=Number(M),zz=Number(z);for(let a=2;a<A;a++){let b=(a*zz)%m;if(b===0)b+=m;for(;b<a;b+=m)add(a,b,p)}}}
}
let hits=[],after11=0;for(let [k,pp] of map){let a=Math.floor(k/A),b=k%A;if((a-b)%11===0)continue;after11++;let a0=BigInt(a),b0=BigInt(b),N=(a0**11n-b0**11n)/(a0-b0);for(let p of new Set(pp)){let q=BigInt(p),e=0;while(N%q===0n){N/=q;e++}if(e<3)throw Error("invalid cube root");}let rt=isqrt(N);if(rt*rt===N)hits.push([a,b,pp])}return {A,P,eligible,roots,incidences,unique:map.size,after11,hits}
}

const result = cubeSearch();
console.log(JSON.stringify(result));
assert.deepEqual(result, {"A":9810,"P":5000000,"eligible":34867,"roots":348670,"incidences":24560,"unique":24557,"after11":22512,"hits":[]});
}
