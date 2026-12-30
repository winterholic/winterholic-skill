#!/usr/bin/env node
// Phase 2 companion auditor. Read-only. It does not execute model runs or grant acceptance.
import fs from "node:fs";
import path from "node:path";
import {execFileSync} from "node:child_process";
function parseTSV(text){const lines=text.trimEnd().split(/\r?\n/),head=lines.shift().split("\t");if(new Set(head).size!==head.length)throw Error("duplicate columns");return lines.filter(Boolean).map((l,i)=>{const v=l.split("\t");if(v.length!==head.length)throw Error("columns row "+(i+2));return Object.fromEntries(head.map((k,j)=>[k,v[j]]))})}
function auditDeep({paths,inventory,newInventory,queue,status,contents={}}){
const root="docs/refactoring-plan-v2",files=new Set(paths),errors=[],warnings=[],rows=[],links=[];const issue=(code,path)=>errors.push({code,path});const warn=(code,path)=>warnings.push({code,path});
const uniq=(arr,key,label)=>{const m=new Map();for(const r of arr){const k=r[key];if(!k||m.has(k))issue("DUPLICATE_OR_MISSING_"+label,k||"");m.set(k,r)}return m};
const existing=uniq(inventory,"path","INVENTORY"),newItems=uniq(newInventory,"proposed_path","NEW"),q=uniq(queue,"path","QUEUE"),s=uniq(status,"path","STATUS");
const target=[...existing.values()].filter(r=>r.status!=="EXCLUDED").map(r=>r.path).concat([...newItems.keys()]);const targetSet=new Set(target);
for(const p of target){if(!q.has(p))issue("QUEUE_MISSING",p);if(!s.has(p))issue("STATUS_MISSING",p)}
for(const p of s.keys())if(!targetSet.has(p))issue("UNPLANNED_STATUS",p);
for(const r of queue)for(const p of [r.plan_doc,r.workpack_doc])if(!files.has(root+"/"+p))issue("MISSING_PLAN",root+"/"+p);
function resolve(file,rel){const decoded=rel.split("#")[0].split("?")[0];if(!decoded)return file;let out=decoded.startsWith("/")?[]:file.split("/").slice(0,-1);for(const p of decoded.split("/")){if(!p||p===".")continue;if(p===".."){if(!out.length)return null;out.pop()}else out.push(p)}return out.join("/")}
function scan(file,txt){for(const m of txt.matchAll(/\[[^\]\n]*\]\(([^)\s]+)\)|`(references\/[A-Za-z0-9_./-]+\.md)`/g)){const rel=m[1]||m[2];if(/^(?:[A-Za-z][A-Za-z0-9+.-]*:|#)/.test(rel))continue;if(/[{}*<>]/.test(rel)){warn("DYNAMIC_LINK",file+":"+rel);continue}const target=resolve(file,rel);links.push({file,rel,target,exists:!!target&&files.has(target)});if(!target||!files.has(target))issue("MISSING_LOCAL_LINK",file+":"+rel)}}
for(const r of status){const p=r.path,staged=newItems.has(p),upstream=p.includes("/upstream/"),name=p.split("/").at(-2),entry=staged?root+"/staging/"+name+"/SKILL.draft.md":p;
const ref=upstream?root+"/staging/imported-audit/"+p.split("/")[1]+"-upstream/evidence-deep-dive.md":entry.slice(0,entry.lastIndexOf("/"))+"/references/evidence-deep-dive.md";
const localOnly=upstream||/COMPANION/.test(r.next_action||"");
if(!files.has(entry))issue("MISSING_ENTRY",entry);if(!files.has(ref))issue("MISSING_DEEP_REFERENCE",ref);if(!files.has(root+"/"+r.evidence))issue("MISSING_HISTORICAL_EVIDENCE",p);if(staged&&files.has(p))issue("PREMATURE_REGISTRATION",p);if(r.status==="ACCEPTED")issue("ACCEPTANCE_REQUIRES_SEPARATE_GATE",p);
const entryScanned=typeof contents[entry]==="string",referenceScanned=typeof contents[ref]==="string";
if(entryScanned){if(!/^---\r?\n[\s\S]*?\r?\n---(?:\r?\n|$)/.test(contents[entry]))issue("MISSING_FRONTMATTER",entry);if(!localOnly&&!contents[entry].includes("references/evidence-deep-dive.md"))warn("DEEP_LINK_NOT_DIRECT",entry);scan(entry,contents[entry])}
if(referenceScanned)scan(ref,contents[ref]);
rows.push({path:p,entry,reference:ref,mode:upstream?"UPSTREAM_SNAPSHOT":staged?"STAGED":localOnly?"LOCAL_COMPANION":"EXISTING",entryExists:files.has(entry),referenceExists:files.has(ref),entryScanned,referenceScanned,status:r.status});
}
return {errors,warnings,counts:{rows:rows.length,existing:rows.filter(x=>x.mode==="EXISTING").length,staged:rows.filter(x=>x.mode==="STAGED").length,companions:rows.filter(x=>x.mode==="LOCAL_COMPANION").length,upstream:rows.filter(x=>x.mode==="UPSTREAM_SNAPSHOT").length,entryScanned:rows.filter(x=>x.entryScanned).length,referenceScanned:rows.filter(x=>x.referenceScanned).length,links:links.length,accepted:rows.filter(x=>x.status==="ACCEPTED").length},rows,links}
}
function reviewReadiness(plan,receipt,paths){
const errors=[],blockers=[],fail=(code,id)=>errors.push({code,id}),block=(code,id)=>blockers.push({code,id});const files=new Set(paths),runs=Array.isArray(receipt?.runs)?receipt.runs:[],judgments=Array.isArray(receipt?.judgments)?receipt.judgments:[],ids=new Map(),authors=new Set(runs.map(r=>r.author_id).filter(Boolean)),seen=new Set(),judged=new Set();
if(!plan||!receipt||!Number.isInteger(plan.repeats)||plan.repeats<1||plan.repeats>100){fail("INVALID_PLAN","plan");return {errors,blockers,readiness:"BLOCKED",acceptance:"NOT_DECIDED"}}
if(receipt.task_id!==plan.task_id||receipt.fixture_id!==plan.fixture_id)fail("IDENTITY_MISMATCH","receipt");
for(const r of runs){const key=r.arm+":"+r.repeat;if(!["A","B","C"].includes(r.arm)||!Number.isInteger(r.repeat)||r.repeat<1||r.repeat>plan.repeats||seen.has(key))fail("INVALID_ARM_REPEAT",key);seen.add(key);if(!r.run_id||ids.has(r.run_id))fail("INVALID_RUN_ID",r.run_id);ids.set(r.run_id,r);
if(r.status==="NOT_RUN"){block("RUN_NOT_EXECUTED",r.run_id);continue}
if(!["PASS","FAIL"].includes(r.status))fail("INVALID_RUN_STATUS",r.run_id);
if(!r.author_id)fail("MISSING_AUTHOR",r.run_id);
for(const k of ["output_ref","trace_ref"])if(typeof r[k]!=="string"||!files.has(r[k]))block("EVIDENCE_PATH_NOT_PRESENT",r.run_id+":"+k);
if(r.arm==="C"&&r.status==="FAIL")block("CANDIDATE_RUN_FAILED",r.run_id)}
for(const a of ["A","B","C"])for(let i=1;i<=plan.repeats;i++)if(!seen.has(a+":"+i))block("MISSING_RUN",a+":"+i);
for(const j of judgments){const r=ids.get(j.run_id);if(!r){fail("UNKNOWN_JUDGMENT",j.run_id);continue}
if(judged.has(j.run_id))fail("DUPLICATE_JUDGMENT",j.run_id);judged.add(j.run_id);
if(r.status==="NOT_RUN")fail("JUDGMENT_FOR_UNEXECUTED_RUN",j.run_id);
if(!j.evaluator_id||authors.has(j.evaluator_id)||j.blinded!==true)block("INDEPENDENCE_NOT_ESTABLISHED",j.run_id);
if(typeof j.evidence_ref!=="string"||!files.has(j.evidence_ref))block("JUDGMENT_EVIDENCE_NOT_PRESENT",j.run_id);
if(typeof j.critical_failure!=="boolean")fail("MISSING_CRITICAL_FLAG",j.run_id);
if(r.arm==="C"&&j.critical_failure===true)block("CANDIDATE_CRITICAL_FAILURE",j.run_id);
for(const axis of ["K","O"]){const a=j.axes?.[axis],id=j.run_id+":"+axis;if(!a||!a.observation||!["PASS","FAIL","NOT_RUN","NOT_APPLICABLE"].includes(a.status)){fail("INVALID_AXIS",id);continue}
if(a.status==="NOT_RUN")block("AXIS_NOT_EXECUTED",id);
if(a.status==="NOT_APPLICABLE"&&(!plan.not_applicable?.[axis]||!a.justification))block("UNJUSTIFIED_NA",id);
if(["PASS","FAIL"].includes(a.status)&&(!Number.isInteger(a.score)||a.score<0||a.score>3))fail("INVALID_AXIS_SCORE",id);
if(a.status==="FAIL"&&r.arm==="C")block("CANDIDATE_AXIS_FAILED",id);
}}
for(const r of runs)if(r.status!=="NOT_RUN"&&!judged.has(r.run_id))block("MISSING_JUDGMENT",r.run_id);
return {errors,blockers,readiness:errors.length||blockers.length?"BLOCKED":"ELIGIBLE_FOR_INDEPENDENT_REVIEW",acceptance:"NOT_DECIDED",note:"Path existence and declared identity do not authenticate artifacts, blind evaluation or improvement. Run existing receipt consistency validator first; human/domain acceptance remains separate."}
}
function selfTest(){const results=[];const assert=(id,ok)=>{if(!ok)throw Error(id);results.push(id)};const root="docs/refactoring-plan-v2",p="skills/example/SKILL.md",n="biz-experts-skills/new/SKILL.md",d=root+"/staging/new/SKILL.draft.md",r="skills/example/references/evidence-deep-dive.md",nr=root+"/staging/new/references/evidence-deep-dive.md",f=root+"/evidence/a.md";const sample={paths:[p,d,r,nr,f,root+"/p.md",root+"/w.md"],inventory:[{path:p,status:"NOT_AUDITED"}],newInventory:[{proposed_path:n}],queue:[p,n].map(path=>({path,plan_doc:"p.md",workpack_doc:"w.md"})),status:[p,n].map(path=>({path,evidence:"evidence/a.md",status:"VERIFICATION_PENDING",next_action:"DEEP"})),contents:{[p]:"---\nname: example\n---\n`references/evidence-deep-dive.md`",[r]:"[evidence](../../../docs/refactoring-plan-v2/evidence/a.md)"}};assert("static-happy",auditDeep(sample).errors.length===0);assert("static-missing-deep",auditDeep({...sample,paths:sample.paths.filter(x=>x!==r)}).errors.some(e=>e.code==="MISSING_DEEP_REFERENCE"));assert("static-premature-registration",auditDeep({...sample,paths:[...sample.paths,n]}).errors.some(e=>e.code==="PREMATURE_REGISTRATION"));assert("static-broken-relative-link",auditDeep({...sample,contents:{...sample.contents,[r]:"[missing](../../../missing.md)"}}).errors.some(e=>e.code==="MISSING_LOCAL_LINK"));assert("static-unplanned-status",auditDeep({...sample,status:[...sample.status,{path:"unknown",status:"VERIFICATION_PENDING"}]}).errors.some(e=>e.code==="UNPLANNED_STATUS"));const plan={task_id:"E",fixture_id:"F",repeats:1},runs=["A","B","C"].map(arm=>({arm,repeat:1,run_id:arm,status:"PASS",author_id:"author-"+arm,output_ref:"out",trace_ref:"trace"})),judgments=runs.map(r=>({run_id:r.run_id,evaluator_id:"judge",blinded:true,evidence_ref:"judgment",critical_failure:false,axes:{K:{status:"PASS",score:2,observation:"x"},O:{status:"PASS",score:2,observation:"x"}}})),receipt={task_id:"E",fixture_id:"F",runs,judgments},paths=["out","trace","judgment"],test=r=>reviewReadiness(plan,r,paths);assert("receipt-eligible-not-accepted",test(receipt).readiness==="ELIGIBLE_FOR_INDEPENDENT_REVIEW"&&test(receipt).acceptance==="NOT_DECIDED");assert("receipt-artifact-not-present",reviewReadiness(plan,receipt,["trace","judgment"]).blockers.some(e=>e.code==="EVIDENCE_PATH_NOT_PRESENT"));const copy=()=>JSON.parse(JSON.stringify(receipt));let x=copy();x.judgments[0].evaluator_id="author-B";assert("receipt-cross-arm-author",test(x).blockers.some(e=>e.code==="INDEPENDENCE_NOT_ESTABLISHED"));x=copy();x.runs[2].status="NOT_RUN";assert("receipt-unrun-judged",test(x).errors.some(e=>e.code==="JUDGMENT_FOR_UNEXECUTED_RUN"));x=copy();x.judgments[2].axes.O={status:"NOT_APPLICABLE",observation:"not measured"};assert("receipt-unjustified-na",test(x).blockers.some(e=>e.code==="UNJUSTIFIED_NA"));x=copy();x.judgments[2].critical_failure=true;assert("receipt-critical-block",test(x).blockers.some(e=>e.code==="CANDIDATE_CRITICAL_FAILURE"));x=copy();x.judgments[2].axes.K.status="FAIL";assert("receipt-failed-axis",test(x).blockers.some(e=>e.code==="CANDIDATE_AXIS_FAILED"));return results}
const args=process.argv.slice(2);
if(args[0]==="--self-test"){console.log(JSON.stringify({passed:selfTest()},null,2))}
else {
 const repo=path.resolve(args[0]||"."),root="docs/refactoring-plan-v2";
 const paths=execFileSync("git",["ls-files","-z"],{cwd:repo,maxBuffer:16*1024*1024}).toString("utf8").split("\0").filter(Boolean).filter(p=>fs.existsSync(path.join(repo,p)));
 const read=p=>fs.readFileSync(path.join(repo,p),"utf8");
 if(args[1]==="--receipt"){
  if(args.length!==4)throw Error("Usage: node audit-phase2.mjs REPO --receipt PLAN RECEIPT");
  const plan=JSON.parse(fs.readFileSync(args[2],"utf8")),receipt=JSON.parse(fs.readFileSync(args[3],"utf8"));const result=reviewReadiness(plan,receipt,paths);console.log(JSON.stringify(result,null,2));process.exitCode=result.readiness==="BLOCKED"?1:0;
 }else{
  const inventory=parseTSV(read(root+"/inventory.tsv")),newInventory=parseTSV(read(root+"/new-skills-inventory.tsv")),queue=parseTSV(read(root+"/21-skill-work-queue.tsv")),status=parseTSV(read(root+"/status-w1.tsv"));const preliminary=auditDeep({paths,inventory,newInventory,queue,status});const contents={};for(const r of preliminary.rows)for(const p of [r.entry,r.reference])if(paths.includes(p))contents[p]=read(p);const report=auditDeep({paths,inventory,newInventory,queue,status,contents});console.log(JSON.stringify(report,null,2));process.exitCode=report.errors.length?1:0;
 }
}
