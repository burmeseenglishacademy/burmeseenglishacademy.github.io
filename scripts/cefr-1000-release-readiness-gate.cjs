#!/usr/bin/env node
'use strict';
// Fail-closed release gate. This is a staging-only readiness checker; it never deploys.
// All evidence files must be independently produced and traceable, not self-attested.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
// The root override is used only by the synthetic adversarial test fixture.
const root=process.env.CEFR1000_GATE_ROOT?path.resolve(process.env.CEFR1000_GATE_ROOT):path.resolve(__dirname,'..');
const read=p=>JSON.parse(fs.readFileSync(path.join(root,p),'utf8'));
const levels=['A1','A2','B1','B2','C1'];
const errors=[];
const check=(condition,message)=>{if(!condition)errors.push(message)};
// Synthetic URLs/identities are allowed only inside the isolated negative-test fixture.
// The actual release workflow never sets CEFR1000_TEST_MODE.
const fixtureMode=process.env.CEFR1000_TEST_MODE==='1';
const isRealEvidenceUrl=value=>{
 if(typeof value!=='string')return false;
 try{
  const u=new URL(value);
  if(u.protocol!=='https:'||!u.hostname)return false;
  if(fixtureMode)return true;
  const host=u.hostname.toLowerCase();
  if(host==='localhost'||host.endsWith('.localhost')||host.endsWith('.invalid')||
     host.endsWith('.example')||host.endsWith('.test')||
     host==='example.com'||host.endsWith('.example.com')||
     host==='example.org'||host.endsWith('.example.org')||
     host==='example.net'||host.endsWith('.example.net'))return false;
  const marker=(host+u.pathname+u.search).toLowerCase();
  if(/(^|[/.?&=_-])(?:fixture|mock|synthetic|placeholder|test-only)(?=$|[/.?&=_-])/i.test(marker))return false;
  return true;
 }catch{return false;}
};
const isHumanIdentity=value=>{
 if(typeof value!=='string'||!value.trim())return false;
 if(fixtureMode)return true;
 const id=value.trim();
 return id.length>=3&&!/(^|[-_.:\s])(?:gpt|chatgpt|openai|ai|bot|fixture|test|mock|synthetic|unknown|automation|system|assistant)(?=$|[-_.:\s])/i.test(id);
};
const manifestPath='draft/CEFR-1000-APPROVED-RELEASE-MANIFEST.json';
const evidencePath='draft/CEFR-1000-INDEPENDENT-RELEASE-EVIDENCE.json';
const shortlist=read('draft/CEFR-1000-PROVISIONAL-SHORTLIST.json');
const tasks=read('draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json');
const exists=p=>fs.existsSync(path.join(root,p));
check(shortlist.entries.length===1000,'provisional inventory must contain 1000');
check(tasks.tasks.length===1000,'independent task inventory must contain 1000');
for(const level of levels){
 check(shortlist.entries.filter(e=>e.level===level).length===200,level+' provisional inventory != 200');
 check(tasks.tasks.filter(t=>t.level===level).length===200,level+' review task inventory != 200');
}
check(exists(manifestPath),'missing independently approved release manifest');
check(exists(evidencePath),'missing independent evidence register');
if(exists(manifestPath)&&exists(evidencePath)){
 try{
  const m=read(manifestPath),ev=read(evidencePath);
  const entries=Array.isArray(m.entries)?m.entries:[];
  check(m.scope==='CEFR-1000 ONLY','approved manifest scope mismatch');
  check(entries.length===1000,'approved manifest must contain exactly 1000 entries');
  const unique=new Set(),tasksById=new Map(tasks.tasks.map(t=>[t.task_id,t]));
  const manifestIds=new Set(),sourceByHeadword=new Map(shortlist.entries.map(e=>[String(e.word).normalize('NFKC').trim().toLocaleLowerCase('en'),e]));
  check(sourceByHeadword.size===1000,'source shortlist contains duplicate or empty headwords');
  check(tasksById.size===1000,'duplicate review task IDs in source inventory');
  for(const e of entries){
   const key=String(e.headword||'').normalize('NFKC').trim().toLocaleLowerCase('en');
   check(key.length>0,'empty approved headword');
   check(!unique.has(key),'duplicate approved headword '+key);unique.add(key);
   check(levels.includes(e.level),'invalid approved level '+e.level);
   check(typeof e.task_id==='string'&&!manifestIds.has(e.task_id),'duplicate or missing manifest task ID '+e.task_id);
   manifestIds.add(e.task_id);
   const t=tasksById.get(e.task_id);
   check(!!t&&t.level===e.level&&t.headword===e.headword,'missing/mismatched original review task '+e.task_id);
   const original=sourceByHeadword.get(key);
   check(!!original&&original.level===e.level&&original.part_of_speech===e.part_of_speech,'approved entry does not match original shortlist identity '+e.task_id);
   check(!!t&&!!original&&t.source_path===original.source_path&&t.source_index===original.source_index&&t.source_blob_sha===original.source_blob_sha,'original task provenance mismatch '+e.task_id);
   check(!!original&&original.editorial_hold===true&&original.release_approved===false,'source shortlist editorial hold unexpectedly changed '+e.task_id);
   check(e.editorial_hold===false&&e.release_approved===true,'approved manifest entry must explicitly lift its hold and carry release approval '+e.task_id);
   for(const field of ['part_of_speech','english_definition','myanmar_meaning','example_sentence','exact_sense','reviewer_id','reviewer_signed_at','source_observed_on','source_url','source_excerpt_reference','source_cefr_level','source_cefr_evidence_excerpt','source_cefr_url','source_cefr_excerpt_reference','source_cefr_observed_on']){
    check(typeof e[field]==='string'&&e[field].trim().length>0,'missing '+field+' for '+e.task_id);
   }
   check(isRealEvidenceUrl(e.source_url),'missing or placeholder HTTPS exact-sense source URL '+e.task_id);
   check(e.source_cefr_level===e.level,'source-backed CEFR label does not match approved level '+e.task_id);
   check(isRealEvidenceUrl(e.source_cefr_url),'missing or placeholder HTTPS CEFR label source URL '+e.task_id);
   const cefrExcerpt=typeof e.source_cefr_evidence_excerpt==='string'?e.source_cefr_evidence_excerpt:'';
   check(cefrExcerpt.toLocaleLowerCase().includes(String(e.headword).toLocaleLowerCase())&&new RegExp('(^|[^A-Z0-9])'+e.level+'([^A-Z0-9]|$)','i').test(cefrExcerpt),'CEFR evidence excerpt must identify the headword and exact approved level '+e.task_id);
   check(typeof e.source_cefr_observed_on==='string'&&!Number.isNaN(Date.parse(e.source_cefr_observed_on)),'invalid CEFR source observation date '+e.task_id);
   check(e.independent_english_review===true&&e.independent_myanmar_review===true&&e.independent_example_review===true&&e.independent_cefr_review===true,'incomplete independent review '+e.task_id);
   check(typeof e.author_id==='string'&&!!e.author_id.trim(),'missing original author identity '+e.task_id);
   check(e.reviewer_id!==e.author_id&&!!e.author_id,'reviewer must differ from author '+e.task_id);
   // Each review dimension must have its own traceable human signoff bound to
   // the exact content reviewed. A generic boolean or one legacy reviewer field
   // cannot stand in for four independent decisions.
   const cefrReviewPayload=JSON.stringify({
    headword:e.headword,level:e.source_cefr_level,url:e.source_cefr_url,
    excerpt:e.source_cefr_evidence_excerpt,reference:e.source_cefr_excerpt_reference,
    observed_on:e.source_cefr_observed_on
   });
   const reviewPayloads={
    english:String(e.english_definition||''),
    myanmar:String(e.myanmar_meaning||''),
    example:String(e.example_sentence||''),
    cefr:cefrReviewPayload
   };
   for(const [dimension,payload] of Object.entries(reviewPayloads)){
    const signoff=e.independent_review_signoffs&&e.independent_review_signoffs[dimension];
    check(!!signoff&&signoff.decision==='APPROVED','missing independent '+dimension+' approval '+e.task_id);
    check(!!signoff&&isHumanIdentity(signoff.reviewer_id)&&signoff.reviewer_id!==e.author_id,'independent '+dimension+' reviewer must be a non-automated human identity different from author '+e.task_id);
    for(const urlField of ['reviewer_profile_url','qualification_evidence_url','evidence_url']){
     check(!!signoff&&isRealEvidenceUrl(signoff[urlField]),'missing or placeholder external '+dimension+' '+urlField+' '+e.task_id);
    }
    check(!!signoff&&typeof signoff.signed_at==='string'&&!Number.isNaN(Date.parse(signoff.signed_at)),'invalid independent '+dimension+' signoff date '+e.task_id);
    const expectedReviewHash=crypto.createHash('sha256').update(payload).digest('hex');
    check(!!signoff&&signoff.reviewed_content_sha256===expectedReviewHash,'stale or mismatched independent '+dimension+' content hash '+e.task_id);
   }
  }
  for(const level of levels)check(entries.filter(e=>e.level===level).length===200,'approved '+level+' != 200');
  check(manifestIds.size===tasksById.size&&[...tasksById.keys()].every(id=>manifestIds.has(id)),'approved manifest must cover each original task exactly once');
  const required=['george_headword','emma_headword','george_example','emma_example'];
  const audio=ev.audio||{};
  const manifestByTask=new Map(entries.map(e=>[e.task_id,e]));
  // Every manifest slot still needs a record. Exact duplicate spoken text may share one
  // recording only within the same voice; different text or cross-voice reuse is rejected.
  const audioPaths=new Map(); // path -> {voice,text,digest}
  const audioDigests=new Map(); // digest -> {voice,text}
  const supportedFormats=new Set(['mp3','wav','ogg','flac']);
  const hasAudioSignature=(buffer,format)=>{
   if(format==='mp3')return buffer.length>=3&&(buffer.subarray(0,3).toString()==='ID3'||(buffer[0]===0xff&&(buffer[1]&0xe0)===0xe0));
   if(format==='wav')return buffer.length>=12&&buffer.subarray(0,4).toString()==='RIFF'&&buffer.subarray(8,12).toString()==='WAVE';
   if(format==='ogg')return buffer.length>=4&&buffer.subarray(0,4).toString()==='OggS';
   if(format==='flac')return buffer.length>=4&&buffer.subarray(0,4).toString()==='fLaC';
   return false;
  };
  for(const kind of required){
   const records=Array.isArray(audio[kind])?audio[kind]:[];
   check(records.length===1000,kind+' must contain 1000 audio records');
   const ids=new Set();
   for(const r of records){
    check(!!r.task_id&&!ids.has(r.task_id)&&manifestIds.has(r.task_id),'duplicate/unknown/missing audio task id '+kind+' '+r.task_id);ids.add(r.task_id);
    const approved=manifestByTask.get(r.task_id);
    const expectedText=approved?(kind.endsWith('_headword')?approved.headword:approved.example_sentence):null;
    check(typeof r.spoken_text==='string'&&r.spoken_text===expectedText,'audio spoken text mismatch '+kind+' '+r.task_id);
    const safePath=typeof r.path==='string'&&/^draft\/[a-zA-Z0-9_./-]+$/.test(r.path)&&!r.path.split('/').includes('..')&&path.resolve(root,r.path).startsWith(path.resolve(root,'draft')+path.sep);
    check(safePath&&exists(r.path),'missing or unsafe staging audio file '+kind+' '+r.task_id);
    const voice=kind.startsWith('george')?'George':'Emma';
    if(safePath){
     const previous=audioPaths.get(r.path);
     check(!previous||(previous.voice===voice&&previous.text===r.spoken_text&&previous.digest===r.sha256),
       'audio file reused across different voice/utterance content '+r.path);
     if(!previous)audioPaths.set(r.path,{voice,text:r.spoken_text,digest:r.sha256});
    }
    if(safePath&&exists(r.path)&&typeof r.sha256==='string'&&/^[a-f0-9]{64}$/.test(r.sha256)){
     const stat=fs.lstatSync(path.join(root,r.path));
     check(stat.isFile()&&!stat.isSymbolicLink()&&stat.size>0,'empty, non-regular or symlinked audio '+kind+' '+r.task_id);
     if(stat.isFile()&&!stat.isSymbolicLink()){
      const bytes=fs.readFileSync(path.join(root,r.path));
      const digest=crypto.createHash('sha256').update(bytes).digest('hex');
      check(digest===r.sha256,'audio checksum mismatch '+kind+' '+r.task_id);
      const previousDigest=audioDigests.get(digest);
      check(!previousDigest||(previousDigest.voice===voice&&previousDigest.text===r.spoken_text),
        'audio content digest reused across different spoken text or voice '+kind+' '+r.task_id);
      if(!previousDigest)audioDigests.set(digest,{voice,text:r.spoken_text});
      const format=typeof r.format==='string'?r.format.toLowerCase():'';
      const extension=path.extname(r.path).slice(1).toLowerCase();
      check(supportedFormats.has(format)&&format===extension&&hasAudioSignature(bytes,format),'unrecognised audio format/signature '+kind+' '+r.task_id);
     }
    }else check(false,'missing audio checksum '+kind+' '+r.task_id);
    check(r.listened===true&&isHumanIdentity(r.listener_id)&&!!approved&&r.listener_id!==approved.author_id&&typeof r.listened_at==='string'&&!Number.isNaN(Date.parse(r.listened_at))&&isRealEvidenceUrl(r.listening_evidence_url),'traceable human listening signoff missing or listener is not independent of author '+kind+' '+r.task_id);
    check(isRealEvidenceUrl(r.generator_provenance_url)&&r.voice_id===(kind.startsWith('george')?'George':'Emma')&&r.locale==='en-GB','British voice and non-placeholder generation provenance missing '+kind+' '+r.task_id);
    check(r.listening_evidence_url!==r.generator_provenance_url,'listening evidence must be separate from generation provenance '+kind+' '+r.task_id);
   }
   check(ids.size===manifestIds.size&&[...manifestIds].every(id=>ids.has(id)),kind+' audio must cover each approved task exactly once');
  }
  for(const gate of ['desktop_browser_regression','mobile_browser_regression','physical_iphone_safari','github_pages_limits','protected_54_lessons','protected_ielts_bank','protected_production_audio','privacy','production_deployment']){
   const g=ev[gate];
   check(!!g&&g.passed===true&&isRealEvidenceUrl(g.evidence_url)&&typeof g.checked_at==='string'&&!!g.checked_at&&isHumanIdentity(g.reviewer_id),'missing externally evidenced human-reviewed '+gate);
  }
  // Preservation receipts and the live deployment must be bound to the exact
  // production commit. A generic passed flag or unrelated URL cannot prove this.
  for(const gate of ['protected_54_lessons','protected_ielts_bank','protected_production_audio']){
   const g=ev[gate]||{};
   check(g.checked_commit_sha===ev.production_commit_sha,gate+' preservation evidence must be bound to production commit');
   check(typeof g.baseline_sha256==='string'&&/^[a-f0-9]{64}$/.test(g.baseline_sha256)&&
     typeof g.current_sha256==='string'&&/^[a-f0-9]{64}$/.test(g.current_sha256),
     gate+' preservation evidence must include baseline and current SHA-256');
   check(g.baseline_sha256===g.current_sha256,gate+' baseline/current SHA-256 must match');
  }
  const privacy=ev.privacy||{};
  check(privacy.checked_commit_sha===ev.production_commit_sha,'privacy evidence must be bound to production commit');
  check(typeof privacy.policy_version==='string'&&!!privacy.policy_version.trim(),'privacy evidence missing policy version');
  check(typeof privacy.audit_scope==='string'&&!!privacy.audit_scope.trim(),'privacy evidence missing audit scope');
  const deployment=ev.production_deployment||{};
  check(deployment.commit_sha===ev.production_commit_sha,'production deployment commit does not match verified production commit');
  check(typeof deployment.deployment_id==='string'&&!!deployment.deployment_id.trim(),'production deployment missing deployment ID');
  check(isRealEvidenceUrl(deployment.live_url),'production deployment must include a non-placeholder verified live URL');
  check(typeof deployment.deployed_at==='string'&&!Number.isNaN(Date.parse(deployment.deployed_at)),'production deployment missing valid deployed_at timestamp');
  check(typeof deployment.verified_live_at==='string'&&!Number.isNaN(Date.parse(deployment.verified_live_at))&&
    Date.parse(deployment.verified_live_at)>=Date.parse(deployment.deployed_at||''),'production live verification must occur at or after deployment');
  // Browser QA must be bound to the exact release candidate, not a previous build
  // or an unrelated vocabulary manifest. This includes the real-device review.
  const approvedManifestSha256=crypto.createHash('sha256').update(fs.readFileSync(path.join(root,manifestPath))).digest('hex');
  for(const gate of ['desktop_browser_regression','mobile_browser_regression','physical_iphone_safari']){
   const g=ev[gate]||{};
   check(g.tested_commit_sha===ev.production_commit_sha,gate+' evidence must be bound to production commit');
   check(g.tested_manifest_sha256===approvedManifestSha256,gate+' evidence must be bound to exact approved manifest SHA-256');
   check(typeof g.test_plan_version==='string'&&!!g.test_plan_version.trim(),gate+' missing test plan version');
  }
  const iphone=ev.physical_iphone_safari||{};
  check(iphone.device_type==='physical'&&typeof iphone.device_model==='string'&&/iphone/i.test(iphone.device_model),
    'physical_iphone_safari must identify a physical iPhone device');
  check(typeof iphone.ios_version==='string'&&!!iphone.ios_version.trim(),
    'physical_iphone_safari missing iOS version');
  check(typeof iphone.safari_version==='string'&&!!iphone.safari_version.trim(),
    'physical_iphone_safari missing Safari version');
  check(isRealEvidenceUrl(iphone.screen_evidence_url),
    'physical_iphone_safari missing screen evidence URL');
  // A generic "Pages passed" boolean is insufficient. Require measured evidence
  // against GitHub's published limits, bound to the exact deployment commit.
  const pages=ev.github_pages_limits||{};
  const MAX_GB=1_000_000_000;       // published-site cap; source repo recommendation
  const MAX_ARTIFACT=10_000_000_000; // upload-pages-artifact tar limit
  const MAX_DEPLOY_SECONDS=600;      // Pages deployment timeout
  const SOFT_BANDWIDTH=100_000_000_000; // monthly soft limit
  check(Number.isSafeInteger(pages.source_repository_size_bytes)&&pages.source_repository_size_bytes>=0&&pages.source_repository_size_bytes<=MAX_GB,
    'GitHub Pages source repository must be measured and remain within the 1 GB recommended limit');
  check(Number.isSafeInteger(pages.published_site_size_bytes)&&pages.published_site_size_bytes>=0&&pages.published_site_size_bytes<=MAX_GB,
    'published GitHub Pages site must be measured and remain at or below 1 GB');
  check(Number.isSafeInteger(pages.pages_artifact_size_bytes)&&pages.pages_artifact_size_bytes>=0&&pages.pages_artifact_size_bytes<=MAX_ARTIFACT,
    'GitHub Pages deployment artifact must be measured and remain below 10 GB');
  check(Number.isFinite(pages.deployment_duration_seconds)&&pages.deployment_duration_seconds>=0&&pages.deployment_duration_seconds<MAX_DEPLOY_SECONDS,
    'GitHub Pages deployment must be measured and complete in under 10 minutes');
  check(Number.isFinite(pages.monthly_bandwidth_estimate_bytes)&&pages.monthly_bandwidth_estimate_bytes>=0,
    'missing measured monthly GitHub Pages bandwidth estimate');
  check(typeof pages.bandwidth_estimate_method==='string'&&!!pages.bandwidth_estimate_method.trim(),
    'missing GitHub Pages bandwidth estimate method');
  check(pages.monthly_bandwidth_estimate_bytes<=SOFT_BANDWIDTH||
    (typeof pages.mitigation_plan_url==='string'&&/^https:\/\//.test(pages.mitigation_plan_url)),
    'monthly bandwidth exceeds the 100 GB soft limit without a mitigation plan');
  check(typeof pages.custom_actions_workflow==='boolean'&&Number.isFinite(pages.builds_per_hour)&&pages.builds_per_hour>=0,
    'missing GitHub Pages publishing method/build-frequency evidence');
  check(pages.custom_actions_workflow===true||pages.builds_per_hour<=10,
    'GitHub Pages build frequency exceeds 10/hour for non-custom workflow publishing');
  check(typeof pages.artifact_sha256==='string'&&/^[a-f0-9]{64}$/.test(pages.artifact_sha256),
    'missing SHA-256 for measured GitHub Pages artifact');
  check(typeof pages.measurement_commit_sha==='string'&&/^[a-f0-9]{40}$/.test(pages.measurement_commit_sha)&&pages.measurement_commit_sha===ev.production_commit_sha,
    'GitHub Pages size/deployment evidence is not bound to the production commit');
  check(typeof pages.limits_reference_url==='string'&&pages.limits_reference_url==='https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits',
    'missing official GitHub Pages limits reference');
  check(typeof pages.measured_at==='string'&&!Number.isNaN(Date.parse(pages.measured_at)),
    'invalid GitHub Pages measurement date');
  check(typeof ev.production_commit_sha==='string'&&/^[a-f0-9]{40}$/.test(ev.production_commit_sha),'missing verified production commit');
 }catch(err){errors.push('cannot validate release evidence: '+err.message)}
}
const report={scope:'CEFR-1000 ONLY',release:errors.length?'BLOCKED':'EVIDENCE_SCHEMA_CHECK_PASSED_NOT_DEPLOYMENT_AUTHORIZATION',provisional_by_level:Object.fromEntries(levels.map(l=>[l,shortlist.entries.filter(e=>e.level===l).length])),independent_approvals_claimed_by_provisional:Object.fromEntries(levels.map(l=>[l,shortlist.independently_approved_by_level[l]])),blockers:errors};
console.log(JSON.stringify(report,null,2));
if(errors.length)process.exitCode=1;
