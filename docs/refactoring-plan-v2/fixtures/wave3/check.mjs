import { readFileSync } from "node:fs";
function verify(f){
 const reach=(start)=>{const seen=new Set([start]),q=[start];while(q.length){const n=q.shift();for(const [from,to] of f.game.edges){if(from===n&&!seen.has(to)){seen.add(to);q.push(to)}}}return seen};
 const checks={
 gameReachability:f.game.required.every(n=>reach("start").has(n)),
 gameRecovery:f.game.nodes.every(n=>reach(n).has(f.game.recovery)),
 videoContiguous:f.video.shots[0].in===0&&f.video.shots.every((s,i)=>Number.isInteger(s.in)&&Number.isInteger(s.out)&&s.out>s.in&&(i===0||s.in===f.video.shots[i-1].out))&&f.video.shots.at(-1).out===f.video.totalFrames,
 videoDuration:f.video.totalFrames/f.video.fps===20,
 soundStateSeparation:f.sound.events.find(e=>e.id==="request")?.meaning!==f.sound.events.find(e=>e.id==="success")?.meaning&&f.sound.events.every(e=>e.visual&&e.limit>0),
 educationOracle:f.education.cases.every(c=>c.rows.filter(r=>r.state==="done").reduce((s,r)=>s+r.amount,0)===c.expected),
 educationHardcodeRejected:!f.education.cases.every(c=>c.expected===f.education.cases[0].expected),
 rubricTotal:f.education.rubric.reduce((s,n)=>s+n,0)===100
 };return checks
}
const fixture=JSON.parse(readFileSync(new URL("./cases.json",import.meta.url),"utf8"));
const checks=verify(fixture);
console.log(checks);
if(!Object.values(checks).every(Boolean))process.exitCode=1;
const bad=JSON.parse(JSON.stringify(fixture));bad.game.edges=bad.game.edges.filter(e=>e[0]!=="view");bad.video.shots[1].in++;bad.sound.events[1].meaning=bad.sound.events[0].meaning;bad.education.cases[1].expected++;bad.education.rubric[0]++;
const negative=verify(bad);for(const k of ["gameRecovery","videoContiguous","soundStateSeparation","educationOracle","rubricTotal"]){if(negative[k]!==false)process.exitCode=1;}console.log("negative controls",negative);
