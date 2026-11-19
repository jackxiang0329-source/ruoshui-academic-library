#!/usr/bin/env node
/**
 * Post-eight-pass mathematics gate 01:
 * Reproducible balanced-integer-Bernstein construction for §2.6 Exercise 7.
 * Run from the Aksoy source directory:
 *   node qa_post8_math_gate01.js
 *
 * Complements the LaTeX proof; finite samples alone cannot prove convergence.
 * Also inspects recursively reachable TeX input files and prints actionable
 * unresolved duplicate-label / duplicate-newcommand diagnostics.
 */
"use strict";
require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
const fs=require("node:fs"),path=require("node:path");
function source(name){
 const p=path.join(__dirname, '../..',name);
 if(!fs.existsSync(p))throw Error("Missing \\input: "+name);
 return fs.readFileSync(p,"utf8");
}
function withoutComments(s){
 return s.split(/\r?\n/).map(line=>{
  for(let i=0;i<line.length;i++)if(line[i]==="%"){
   let j=i-1,n=0;while(j>=0&&line[j]==="\\"){n++;j--;}
   if(n%2===0)return line.slice(0,i);
  }
  return line;
 }).join("\n");
}
const graph=new Map(),cycles=[],duplicates=new Set();
function visit(name,parents=[]){
 if(parents.includes(name)){cycles.push([...parents,name]);return;}
 if(graph.has(name)){duplicates.add(name);return;}
 const txt=withoutComments(source(name));
 graph.set(name,txt);
 for(const m of txt.matchAll(/\\input\s*\{([^}]+)\}/g))
  visit(m[1].endsWith(".tex")?m[1]:m[1]+".tex",[...parents,name]);
}
visit("aksoy_main.tex");
const labelOwners=new Map(),macroOwners=new Map(),environments=[];
for(const [name,txt] of graph){
 for(const m of txt.matchAll(/\\label\s*\{([^}]+)\}/g)){
  const xs=labelOwners.get(m[1])||[];xs.push(name);labelOwners.set(m[1],xs);
 }
 for(const m of txt.matchAll(/\\newcommand\s*(?:\[[^\]]+\])?\s*\{\\([A-Za-z@]+)\}/g)){
  const xs=macroOwners.get(m[1])||[];xs.push(name);macroOwners.set(m[1],xs);
 }
 const stack=[];
 for(const m of txt.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(m[1]==="begin")stack.push(m[2]);
  else if(stack.pop()!==m[2])environments.push(name+": unexpected "+m[2]);
 }
 if(stack.length)environments.push(name+": unclosed "+stack.join(", "));
}
const dupLabels=[...labelOwners].filter(([,owners])=>owners.length>1);
const dupMacros=[...macroOwners].filter(([,owners])=>owners.length>1);
const hardFailures=[...cycles.map(x=>"\\input cycle: "+x.join(" -> ")),
 ...environments,...dupLabels.map(([x,o])=>"Duplicate label "+x+": "+o.join(", ")),
 ...dupMacros.map(([x,o])=>"Repeated \\newcommand "+x+": "+o.join(", "))];
const stageNames=["aksoy_p211_214.tex","aksoy_solutions_211_ex1_6_8_10_eightpass.tex",
"aksoy_solutions_211_ex7_integer_bernstein_post8.tex"];
for(const name of stageNames)if(!graph.has(name))hardFailures.push("Required stage source unreachable: "+name);
let checks=0;const assert=(p,why)=>{checks++;if(!p)throw Error(why)};
const samples={
sin:x=>Math.sin(Math.PI*x),
sqrt:x=>Math.sqrt(x*(1-x)),
cubic:x=>2*x*(1-x)*(2*x-1),
cusp:x=>Math.sqrt(x*(1-x))*Math.sin(6*Math.PI*x)
};
const round=t=>Math.floor(t+.5);
function coeffs(fn,n){
 const f=Array.from({length:n+1},(_,k)=>fn(k/n)),a=Array(n+1);
 const m=Math.floor(n/2);let s=0,previous=0;
 for(let k=0;k<=m;k++){
  s+=f[k];const now=round(s);a[k]=now-previous;previous=now;
  assert(Math.abs(now-s)<=.500000000001,"left cumulative rounding");
 }
 let t=0,next=0;
 for(let k=n;k>m;k--){
  t+=f[k];const now=round(t);a[k]=now-next;next=now;
  assert(Math.abs(now-t)<=.500000000001,"right cumulative rounding");
 }
 assert(a[0]===0&&a[n]===0,"both endpoints must vanish");
 for(const v of a)assert(Number.isInteger(v),"nonintegral Bernstein coefficient");
 return {f,a};
}
function weights(n,x){
 const w=new Float64Array(n+1);
 if(x===0){w[0]=1;return w}
 if(x===1){w[n]=1;return w}
 if(x<=.5){
  w[0]=(1-x)**n;
  for(let k=0;k<n;k++)w[k+1]=w[k]*(n-k)/(k+1)*x/(1-x);
 }else{
  w[n]=x**n;
  for(let k=n;k>0;k--)w[k-1]=w[k]*k/(n-k+1)*(1-x)/x;
 }
 return w;
}
const results=[];
for(const [name,fn] of Object.entries(samples))for(const n of [40,160,640]){
 const {f,a}=coeffs(fn,n);let maxError=0,maxRounding=0;
 for(let j=0;j<=1000;j++){
  const x=j/1000,w=weights(n,x);
  let P=0,B=0,mx=0;
  for(let k=0;k<=n;k++){
   P+=a[k]*w[k];B+=f[k]*w[k];mx=Math.max(mx,w[k]);
  }
  const delta=Math.abs(P-B);
  assert(delta<=2*mx+1e-10,"Abel summation bound "+name+" "+n+" "+x);
  maxError=Math.max(maxError,Math.abs(P-fn(x)));
  maxRounding=Math.max(maxRounding,delta);
 }
 results.push({function:name,n,maxError:+maxError.toFixed(6),
               maxRounding:+maxRounding.toFixed(6),
               leftEndpoint:a[0],rightEndpoint:a[n]});
}
const last=Object.fromEntries(results.filter(r=>r.n===640).map(r=>[r.function,r.maxError]));
assert(last.sin<.07&&last.sqrt<.08&&last.cubic<.065&&last.cusp<.06,
  "Numerical approximation regression at n=640");
const summary={pass:hardFailures.length===0,checks,
 sourcesReachable:graph.size,repeatedInputTargets:[...duplicates],
 structuralProblems:hardFailures,mathExercise:"§2.6 No.7",results,
 documentation:"finite checks; formal proof in aksoy_solutions_211_ex7_integer_bernstein_post8.tex"};
console.log(JSON.stringify(summary,null,2));
if(hardFailures.length)process.exitCode=1;
