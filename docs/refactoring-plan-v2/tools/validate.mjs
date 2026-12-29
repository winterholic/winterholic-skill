#!/usr/bin/env node
// Read-only structural and receipt-consistency checks. No model invocation or approval.
import fs from "node:fs";
import path from "node:path";
import {execFileSync} from "node:child_process";
function parseTSV(source) {
  const lines=source.trimEnd().split(/\r?\n/),header=lines.shift().split("\t");
  if(new Set(header).size!==header.length)throw Error("duplicate TSV column");
  return lines.filter(Boolean).map((line,i)=>{const v=line.split("\t");if(v.length!==header.length)throw Error("TSV row "+(i+2)+" column count");return Object.fromEntries(header.map((k,j)=>[k,v[j]]));});
}
function audit({paths,queue,inventory,newInventory,status,entryTexts={}}) {
  const root="docs/refactoring-plan-v2",errors=[],warnings=[],files=new Set(paths),q=new Map(),s=new Map(),ids=new Set(),e=new Map(inventory.map(r=>[r.path,"existing"])),n=new Map(newInventory.map(r=>[r.proposed_path,r.id]));
  const fail=(code,path)=>errors.push({code,path});
  const warn=(code,path)=>warnings.push({code,path});
  const exists=p=>files.has(p);
  const excluded=inventory.filter(r=>r.status==="EXCLUDED").map(r=>r.path);
  const active=paths.filter(p=>p.endsWith("/SKILL.md"));
  const drafts=paths.filter(p=>p.startsWith(root+"/staging/")&&p.endsWith("/SKILL.draft.md"));
  if(e.size!==inventory.length||n.size!==newInventory.length)fail("DUPLICATE_INVENTORY","inventory");
  for(const p of n.keys())if(e.has(p))fail("INVENTORY_OVERLAP",p);
  for(const r of queue){
    if(ids.has(r.task_id))fail("DUPLICATE_ID",r.task_id);ids.add(r.task_id);
    if(q.has(r.path))fail("DUPLICATE_QUEUE",r.path);q.set(r.path,r);
    if(!r.task_id||!r.path||!r.next_action)fail("INCOMPLETE_QUEUE",r.path);
    if((e.has(r.path)?"existing":n.has(r.path)?"new":null)!==r.origin)fail("QUEUE_ORIGIN",r.path);
    if(n.has(r.path)&&n.get(r.path)!==r.task_id)fail("NEW_ID_MISMATCH",r.path);
    for(const p of [r.plan_doc,r.workpack_doc])if(!exists(root+"/"+p))fail("MISSING_PLAN",p);
  }
  for(const p of [...e.keys(),...n.keys()])if(!q.has(p))fail("UNTRACKED_PLAN",p);
  for(const p of e.keys())if(!exists(p))fail("MISSING_EXISTING",p);
  for(const p of active)if(!e.has(p)&&!n.has(p))fail("UNPLANNED_ACTIVE",p);
  for(const r of status){
    if(s.has(r.path))fail("DUPLICATE_STATUS",r.path);s.set(r.path,r);
    if(!q.has(r.path))fail("UNKNOWN_STATUS",r.path);
    if(excluded.includes(r.path))fail("EXCLUDED_TOUCHED",r.path);
    if(!["NOT_AUDITED","AUDITED","RESEARCHED","DESIGNED","IMPLEMENTED","STATIC_VERIFIED","VERIFICATION_PENDING","EFFECT_EVALUATED","REVIEWED","ACCEPTED","BLOCKED","RETAINED","REJECTED"].includes(r.status))fail("INVALID_STATUS",r.path);
    if(!/^[0-9a-f]{40}$/.test(r.baseline_sha||""))fail("INVALID_BASELINE",r.path);
    if(!r.next_action)fail("MISSING_NEXT_ACTION",r.path);
    if(!r.evidence||!exists(root+"/"+r.evidence))fail("MISSING_EVIDENCE",r.path);
    if(r.status==="ACCEPTED")fail("ACCEPTANCE_REQUIRES_SEPARATE_GATE",r.path);
    if(q.has(r.path)&&q.get(r.path).wave!==r.wave)warn("WAVE_DEVIATION",r.path);
  }
  for(const p of n.keys()){
    const draft=root+"/staging/"+p.split("/").slice(-2,-1)[0]+"/SKILL.draft.md";
    if(s.has(p)&&!exists(draft)&&!exists(p))fail("MISSING_NEW_IMPLEMENTATION",p);
    if(exists(p))fail("PREMATURE_REGISTRATION",p);
    if(exists(draft)&&!s.has(p))fail("UNTRACKED_DRAFT",draft);
  }
  for(const p of drafts)if(![...n.keys()].some(x=>root+"/staging/"+x.split("/").slice(-2,-1)[0]+"/SKILL.draft.md"===p))fail("UNPLANNED_DRAFT",p);
  let checked=0;
  for(const r of status){
    const p=e.has(r.path)?r.path:root+"/staging/"+r.path.split("/").slice(-2,-1)[0]+"/SKILL.draft.md";
    if(!(p in entryTexts)){warn("ENTRY_TEXT_NOT_SCANNED",p);continue;}
    checked++;
    const body=entryTexts[p],dir=p.slice(0,p.lastIndexOf("/")+1);
    if(!/^---\r?\n[\s\S]*?\r?\n---(?:\r?\n|$)/.test(body))fail("MISSING_FRONTMATTER",p);
    for(const m of body.matchAll(/(?:`|\()(references\/[^`)\n]+\.md)(?:`|\))/g)){
      if(/[{}*<>]/.test(m[1])){warn("DYNAMIC_REFERENCE",p+":"+m[1]);continue;}
      if(!exists(dir+m[1]))fail("MISSING_REFERENCE",dir+m[1]);
    }
  }
  return {errors,warnings,counts:{queue:queue.length,existing:inventory.length,excluded:excluded.length,new:newInventory.length,active:active.length,staged:drafts.length,tracked:status.length,checkedEntries:checked,accepted:status.filter(r=>r.status==="ACCEPTED").length,untouched:queue.length-excluded.length-status.length}};
}
function validateEvaluation(plan,receipt){
 const errors=[],fail=(c,d)=>errors.push({code:c,detail:d});
 if(!plan||!receipt)return {valid:false,errors:[{code:"MISSING_PLAN_OR_RECEIPT"}]};
 const required=["task_id","fixture_id","rubric_sha","brief_sha","environment_sha","model","effort","budget_sha","baseline_sha","candidate_sha"];
 for(const k of required)if(typeof plan[k]!=="string"||!plan[k].trim())fail("MISSING_PLAN_FIELD",k);
 for(const k of ["rubric_sha","brief_sha","environment_sha","budget_sha","baseline_sha","candidate_sha"])if(!/^[0-9a-f]{40,64}$/.test(plan[k]||""))fail("INVALID_HASH",k);
 if(!Number.isInteger(plan.repeats)||plan.repeats<1||plan.repeats>100)fail("INVALID_REPEAT_COUNT","repeats");
 if(receipt.task_id!==plan.task_id||receipt.fixture_id!==plan.fixture_id)fail("IDENTITY_MISMATCH","receipt");
 const runs=Array.isArray(receipt.runs)?receipt.runs:[],judgments=Array.isArray(receipt.judgments)?receipt.judgments:[],seen=new Set(),runIds=new Set(),contexts=new Set(),runMap=new Map();
 for(const r of runs){
   if(!["A","B","C"].includes(r.arm)||!Number.isInteger(r.repeat)||r.repeat<1||r.repeat>plan.repeats)fail("INVALID_RUN",r.run_id);
   const key=r.arm+":"+r.repeat;if(seen.has(key))fail("DUPLICATE_ARM_REPEAT",key);seen.add(key);
   if(!r.run_id||runIds.has(r.run_id))fail("DUPLICATE_OR_MISSING_RUN_ID",r.run_id);runIds.add(r.run_id);runMap.set(r.run_id,r);
   if(!r.context_id||contexts.has(r.context_id))fail("NONINDEPENDENT_CONTEXT",r.run_id);contexts.add(r.context_id);
   for(const k of ["brief_sha","environment_sha","model","effort","budget_sha"])if(r[k]!==plan[k])fail("UNMATCHED_CONDITION",r.run_id+":"+k);
   if(r.skill_sha!==(r.arm==="A"?"NONE":r.arm==="B"?plan.baseline_sha:plan.candidate_sha))fail("WRONG_SKILL_VERSION",r.run_id);
   if(!["PASS","FAIL","NOT_RUN"].includes(r.status))fail("UNKNOWN_RUN_STATUS",r.run_id);
   if(r.status==="NOT_RUN"&&!r.reason)fail("MISSING_NOT_RUN_REASON",r.run_id);
   if(r.status!=="NOT_RUN"){if(!r.output_ref||!r.trace_ref||!r.author_id)fail("MISSING_RUN_EVIDENCE",r.run_id);for(const k of ["tokens","elapsed_ms"])if(!Number.isFinite(r[k])||r[k]<0)fail("MISSING_COST",r.run_id+":"+k);}
 }
 if(Number.isInteger(plan.repeats)&&plan.repeats>0&&plan.repeats<=100)for(const arm of ["A","B","C"])for(let i=1;i<=plan.repeats;i++)if(!seen.has(arm+":"+i))fail("MISSING_RUN",arm+":"+i);
 const judged=new Set();
 for(const j of judgments){
   const r=runMap.get(j.run_id);
   if(!r){fail("UNKNOWN_JUDGMENT_RUN",j.run_id);continue;}
   if(judged.has(j.run_id))fail("DUPLICATE_JUDGMENT",j.run_id);judged.add(j.run_id);
   if(!j.evaluator_id||j.evaluator_id===r.author_id||j.blinded!==true||!j.evidence_ref||j.rubric_sha!==plan.rubric_sha)fail("INVALID_JUDGMENT_EVIDENCE",j.run_id);
   if(j.critical_failure!==true&&j.critical_failure!==false)fail("MISSING_CRITICAL_FLAG",j.run_id);
   for(const axis of ["K","O"]){const a=j.axes?.[axis];if(!a||!["PASS","FAIL","NOT_RUN","NOT_APPLICABLE"].includes(a.status)||!a.observation)fail("MISSING_AXIS",j.run_id+":"+axis);else if(["PASS","FAIL"].includes(a.status)&&(!Number.isInteger(a.score)||a.score<0||a.score>3))fail("INVALID_SCORE",j.run_id+":"+axis);}
 }
 for(const r of runs)if(r.status!=="NOT_RUN"&&!judged.has(r.run_id))fail("MISSING_INDEPENDENT_JUDGMENT",r.run_id);
 const pending=runs.some(r=>r.status==="NOT_RUN")||judgments.some(j=>["K","O"].some(k=>j.axes?.[k]?.status==="NOT_RUN"));
 const candidateCritical=judgments.some(j=>runMap.get(j.run_id)?.arm==="C"&&j.critical_failure);
 return {valid:errors.length===0,errors,pending,candidateCritical,acceptance:"NOT_DECIDED",note:"Receipt consistency only; evidence authenticity, actual blindness and quality require independent review."};
}
function selfTest(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const root="docs/refactoring-plan-v2",p="skills/example/SKILL.md",n="biz-experts-skills/new/SKILL.md",draft=root+"/staging/new/SKILL.draft.md";
 const input={paths:[p,draft,root+"/plan.md",root+"/pack.md",root+"/evidence/a.md","skills/example/references/a.md"],inventory:[{path:p,status:"NOT_AUDITED"}],newInventory:[{id:"N",proposed_path:n}],queue:[{task_id:"E",path:p,origin:"existing",wave:"W1",plan_doc:"plan.md",workpack_doc:"pack.md",next_action:"next"},{task_id:"N",path:n,origin:"new",wave:"N1",plan_doc:"plan.md",workpack_doc:"pack.md",next_action:"next"}],status:[{path:p,wave:"W1",status:"VERIFICATION_PENDING",baseline_sha:"a".repeat(40),evidence:"evidence/a.md",next_action:"verify"},{path:n,wave:"N1",status:"VERIFICATION_PENDING",baseline_sha:"a".repeat(40),evidence:"evidence/a.md",next_action:"verify"}],entryTexts:{[p]:"---\nname: example\n---\n`references/a.md`",[draft]:"---\nname: new\n---\n"}};
 assert(audit(input).errors.length===0,"valid audit");
 for(const [code,mutate] of [
 ["DUPLICATE_STATUS",x=>x.status.push(x.status[0])],["MISSING_REFERENCE",x=>x.paths.pop()],["MISSING_EVIDENCE",x=>x.paths=x.paths.filter(p=>!p.endsWith("evidence/a.md"))],["PREMATURE_REGISTRATION",x=>x.paths.push(n)],["ACCEPTANCE_REQUIRES_SEPARATE_GATE",x=>x.status[0].status="ACCEPTED"],["MISSING_EXISTING",x=>x.paths=x.paths.filter(v=>v!==p)],["DUPLICATE_QUEUE",x=>x.queue.push(x.queue[0])]]){
   const x=JSON.parse(JSON.stringify(input));mutate(x);assert(audit(x).errors.some(e=>e.code===code),code);
 }
 const hash="a".repeat(40),plan={task_id:"E",fixture_id:"F",rubric_sha:hash,brief_sha:hash,environment_sha:hash,model:"synthetic",effort:"fixed",budget_sha:hash,baseline_sha:hash,candidate_sha:"b".repeat(40),repeats:1};
 const runs=["A","B","C"].map(arm=>({arm,repeat:1,run_id:arm,context_id:arm,brief_sha:hash,environment_sha:hash,model:"synthetic",effort:"fixed",budget_sha:hash,skill_sha:arm==="A"?"NONE":arm==="B"?hash:plan.candidate_sha,status:"PASS",output_ref:"synthetic output",trace_ref:"synthetic trace",author_id:"author-"+arm,tokens:10,elapsed_ms:20}));
 const receipt={task_id:"E",fixture_id:"F",runs,judgments:runs.map(r=>({run_id:r.run_id,evaluator_id:"independent",blinded:true,evidence_ref:"synthetic evidence",rubric_sha:hash,critical_failure:false,axes:{K:{status:"PASS",score:2,observation:"synthetic"},O:{status:"PASS",score:2,observation:"synthetic"}}}))};
 assert(validateEvaluation(plan,receipt).valid,"valid receipt");
 for(const [code,mutate] of [["MISSING_RUN",r=>r.runs.pop()],["NONINDEPENDENT_CONTEXT",r=>r.runs[1].context_id="A"],["UNMATCHED_CONDITION",r=>r.runs[2].model="other"],["WRONG_SKILL_VERSION",r=>r.runs[2].skill_sha=hash],["INVALID_JUDGMENT_EVIDENCE",r=>r.judgments[0].evaluator_id="author-A"],["MISSING_INDEPENDENT_JUDGMENT",r=>r.judgments.pop()],["INVALID_SCORE",r=>r.judgments[0].axes.K.score=9]]){
   const r=JSON.parse(JSON.stringify(receipt));mutate(r);assert(validateEvaluation(plan,r).errors.some(e=>e.code===code),code);
 }
 const incomplete=JSON.parse(JSON.stringify(receipt));incomplete.runs[2].status="NOT_RUN";incomplete.runs[2].reason="synthetic blocked";incomplete.judgments.pop();assert(validateEvaluation(plan,incomplete).valid&&validateEvaluation(plan,incomplete).pending,"pending receipt");
 const critical=JSON.parse(JSON.stringify(receipt));critical.judgments[2].critical_failure=true;assert(validateEvaluation(plan,critical).candidateCritical,"critical regression");
 return {structural:8,receipt:10,total:18};
}
const args=process.argv.slice(2);
if(args[0]==="--self-test"){console.log(JSON.stringify(selfTest(),null,2));}
else if(args[0]==="--receipt"){if(args.length!==3)throw Error("Usage: --receipt plan.json receipt.json");const result=validateEvaluation(JSON.parse(fs.readFileSync(args[1],"utf8")),JSON.parse(fs.readFileSync(args[2],"utf8")));console.log(JSON.stringify(result,null,2));process.exitCode=result.valid?0:1;}
else {
 const repo=path.resolve(args[0]||".");
 const root="docs/refactoring-plan-v2";
 const paths=execFileSync("git",["ls-files","-z"],{cwd:repo,maxBuffer:16*1024*1024}).toString("utf8").split("\0").filter(Boolean).filter(p=>fs.existsSync(path.join(repo,p)));
 const read=p=>fs.readFileSync(path.join(repo,p),"utf8");
 const queue=parseTSV(read(root+"/21-skill-work-queue.tsv")),inventory=parseTSV(read(root+"/inventory.tsv")),newInventory=parseTSV(read(root+"/new-skills-inventory.tsv")),status=parseTSV(read(root+"/status-w1.tsv"));
 const entryTexts={};
 for(const r of status){const p=inventory.some(x=>x.path===r.path)?r.path:root+"/staging/"+r.path.split("/").slice(-2,-1)[0]+"/SKILL.draft.md";if(paths.includes(p))entryTexts[p]=read(p);}
 const result=audit({paths,queue,inventory,newInventory,status,entryTexts});console.log(JSON.stringify(result,null,2));process.exitCode=result.errors.length?1:0;
}
