#!/usr/bin/env node
'use strict';
// Synthetic schema/adversarial tests only. These fixture bytes and reviewer URLs
// are never written to the repository's release evidence or production assets.
const assert=require('node:assert/strict');
const crypto=require('node:crypto');
const fs=require('node:fs');
const os=require('node:os');
const path=require('node:path');
const {spawnSync}=require('node:child_process');

const repoRoot=path.resolve(__dirname,'..');
const gatePath=path.join(__dirname,'cefr-1000-release-readiness-gate.cjs');
const tempRoot=fs.mkdtempSync(path.join(os.tmpdir(),'cefr1000-release-gate-'));
const draft=path.join(tempRoot,'draft');
fs.mkdirSync(draft,{recursive:true});
const shortlist=JSON.parse(fs.readFileSync(path.join(repoRoot,'draft/CEFR-1000-PROVISIONAL-SHORTLIST.json'),'utf8'));
const tasks=JSON.parse(fs.readFileSync(path.join(repoRoot,'draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json'),'utf8'));
fs.writeFileSync(path.join(draft,'CEFR-1000-PROVISIONAL-SHORTLIST.json'),JSON.stringify(shortlist));
fs.writeFileSync(path.join(draft,'CEFR-1000-INDEPENDENT-REVIEW-TASKS.json'),JSON.stringify(tasks));

const digest=value=>crypto.createHash('sha256').update(value).digest('hex');
const signoff=(dimension,authorId,payload)=>({
 decision:'APPROVED',
 reviewer_id:'fixture-independent-reviewer-'+dimension,
 reviewer_profile_url:'https://fixture.invalid/reviewer/'+dimension,
 qualification_evidence_url:'https://fixture.invalid/qualification/'+dimension,
 evidence_url:'https://fixture.invalid/review/'+dimension,
 signed_at:'2026-11-28T08:00:00Z',
 reviewed_content_sha256:digest(payload)
});
const manifest={
 scope:'CEFR-1000 ONLY',
 entries:shortlist.entries.map((source,index)=>{
  const task=tasks.tasks[index];
  const authorId='fixture-original-author';
  const cefrPayload=JSON.stringify({
   headword:source.word,level:source.level,
   url:'https://fixture.invalid/cefr/'+encodeURIComponent(source.word),
   excerpt:source.word+': CEFR '+source.level+' synthetic exact-sense label',
   reference:'synthetic CEFR excerpt '+index,observed_on:'2026-11-28'
  });
  return {
   headword:source.word,level:source.level,task_id:task.task_id,part_of_speech:source.part_of_speech,
   editorial_hold:false,release_approved:true,
   english_definition:source.english_definition,myanmar_meaning:source.burmese_meaning,
   example_sentence:source.example_sentence,exact_sense:'Synthetic fixture sense for '+source.word,
   reviewer_id:'fixture-independent-reviewer',author_id:authorId,
   reviewer_signed_at:'2026-11-28T08:00:00Z',source_observed_on:'2026-11-28',
   source_url:'https://fixture.invalid/source/'+encodeURIComponent(source.word),
   source_excerpt_reference:'synthetic fixture excerpt '+index,
   source_cefr_level:source.level,
   source_cefr_evidence_excerpt:source.word+': CEFR '+source.level+' synthetic exact-sense label',
   source_cefr_url:'https://fixture.invalid/cefr/'+encodeURIComponent(source.word),
   source_cefr_excerpt_reference:'synthetic CEFR excerpt '+index,
   source_cefr_observed_on:'2026-11-28',
   independent_english_review:true,independent_myanmar_review:true,
   independent_example_review:true,independent_cefr_review:true,
   independent_review_signoffs:{
    english:signoff('english',authorId,source.english_definition),
    myanmar:signoff('myanmar',authorId,source.burmese_meaning),
    example:signoff('example',authorId,source.example_sentence),
    cefr:signoff('cefr',authorId,cefrPayload)
   }
  };
 })
};
const manifestPath=path.join(draft,'CEFR-1000-APPROVED-RELEASE-MANIFEST.json');
const writeManifest=()=>fs.writeFileSync(manifestPath,JSON.stringify(manifest));
writeManifest();

const kinds=['george_headword','emma_headword','george_example','emma_example'];
const audio={};
for(const kind of kinds){
 const voice=kind.startsWith('george')?'George':'Emma';
 const textField=kind.endsWith('_headword')?'headword':'example_sentence';
 audio[kind]=manifest.entries.map(entry=>{
  const relative='draft/audio/'+kind+'/'+entry.task_id+'.mp3';
  const absolute=path.join(tempRoot,relative);
  fs.mkdirSync(path.dirname(absolute),{recursive:true});
  const bytes=Buffer.from('ID3 synthetic fixture only '+kind+' '+entry.task_id);
  fs.writeFileSync(absolute,bytes);
  return {
   task_id:entry.task_id,path:relative,format:'mp3',sha256:crypto.createHash('sha256').update(bytes).digest('hex'),
   spoken_text:entry[textField],listened:true,listener_id:'fixture-listener',
   listened_at:'2026-11-28T08:00:00Z',listening_evidence_url:'https://fixture.invalid/listening/'+kind+'/'+entry.task_id,
   generator_provenance_url:'https://fixture.invalid/generation/'+kind+'/'+entry.task_id,
   voice_id:voice,locale:'en-GB'
  };
 });
}
const gates=['desktop_browser_regression','mobile_browser_regression','physical_iphone_safari',
 'github_pages_limits','protected_54_lessons','protected_ielts_bank',
 'protected_production_audio','privacy','production_deployment'];
const evidence={audio,production_commit_sha:'a'.repeat(40)};
for(const gate of gates)evidence[gate]={
 passed:true,evidence_url:'https://fixture.invalid/evidence/'+gate,
 checked_at:'2026-11-28T08:00:00Z',reviewer_id:'fixture-independent-reviewer'
};
for(const gate of ['protected_54_lessons','protected_ielts_bank','protected_production_audio']){
 Object.assign(evidence[gate],{
  checked_commit_sha:evidence.production_commit_sha,
  baseline_sha256:'c'.repeat(64),
  current_sha256:'c'.repeat(64)
 });
}
Object.assign(evidence.privacy,{
 checked_commit_sha:evidence.production_commit_sha,
 policy_version:'fixture-privacy-policy-v1',
 audit_scope:'Synthetic fixture only: learner data and analytics handling'
});
Object.assign(evidence.production_deployment,{
 commit_sha:evidence.production_commit_sha,
 deployment_id:'fixture-github-pages-deployment-123',
 live_url:'https://fixture.invalid/production/',
 deployed_at:'2026-11-28T08:00:00Z',
 verified_live_at:'2026-11-28T08:05:00Z'
});
evidence.github_pages_limits={
 passed:true,
 evidence_url:'https://fixture.invalid/evidence/github_pages_limits',
 checked_at:'2026-11-28T08:00:00Z',
 reviewer_id:'fixture-independent-reviewer',
 source_repository_size_bytes:129078272,
 published_site_size_bytes:650000000,
 pages_artifact_size_bytes:500000000,
 deployment_duration_seconds:240,
 monthly_bandwidth_estimate_bytes:20000000000,
 bandwidth_estimate_method:'Synthetic fixture only: documented traffic estimate',
 custom_actions_workflow:true,
 builds_per_hour:12,
 artifact_sha256:'b'.repeat(64),
 measurement_commit_sha:evidence.production_commit_sha,
 limits_reference_url:'https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits',
 measured_at:'2026-11-28T08:00:00Z'
};
const approvedManifestSha256=digest(fs.readFileSync(manifestPath));
for(const gate of ['desktop_browser_regression','mobile_browser_regression','physical_iphone_safari']){
 Object.assign(evidence[gate],{
  tested_commit_sha:evidence.production_commit_sha,
  tested_manifest_sha256:approvedManifestSha256,
  test_plan_version:'cefr1000-browser-qa-v1'
 });
}
Object.assign(evidence.physical_iphone_safari,{
 device_type:'physical',
 device_model:'iPhone 16 (synthetic fixture)',
 ios_version:'18.1 (synthetic fixture)',
 safari_version:'18.1 (synthetic fixture)',
 screen_evidence_url:'https://fixture.invalid/evidence/physical-iphone-screen'
});
const evidencePath=path.join(draft,'CEFR-1000-INDEPENDENT-RELEASE-EVIDENCE.json');
const writeEvidence=()=>fs.writeFileSync(evidencePath,JSON.stringify(evidence));
writeEvidence();

function runGate({testMode=true}={}){
 const result=spawnSync(process.execPath,[gatePath],{
  cwd:repoRoot,encoding:'utf8',maxBuffer:32*1024*1024,
  env:{...process.env,CEFR1000_GATE_ROOT:tempRoot,CEFR1000_TEST_MODE:testMode?'1':'0'}
 });
 assert.equal(result.stderr,'','Release gate emitted unexpected stderr');
 const report=JSON.parse(result.stdout);
 return {status:result.status,report};
}
try{
 const baseline=runGate();
 assert.equal(baseline.status,0,'Synthetic complete schema fixture should pass schema validation');
 assert.equal(baseline.report.release,'EVIDENCE_SCHEMA_CHECK_PASSED_NOT_DEPLOYMENT_AUTHORIZATION');
 console.log('PASS: complete synthetic fixture satisfies evidence schema only (not deployment authorization)');

 const productionMode=runGate({testMode:false});
 assert.equal(productionMode.status,1,'Production mode must reject the synthetic fixture');
 assert.ok(productionMode.report.blockers.some(x=>x.includes('non-automated human identity')),'Synthetic reviewer/listener identities must not pass production mode');
 assert.ok(productionMode.report.blockers.some(x=>x.includes('placeholder HTTPS')),'Fixture URLs must not pass production mode');
 assert.ok(productionMode.report.blockers.some(x=>x.includes('human listening signoff')),'Synthetic listening receipts must not pass production mode');
 console.log('PASS: production mode rejects fixture URLs, automated identities and synthetic listening receipts');

 const deployment=evidence.production_deployment;
 const originalDeploymentCommit=deployment.commit_sha;
 deployment.commit_sha='f'.repeat(40);
 writeEvidence();
 const wrongDeploymentCommit=runGate();
 assert.equal(wrongDeploymentCommit.status,1,'Production deployment for a different commit must be rejected');
 assert.ok(wrongDeploymentCommit.report.blockers.some(x=>x.includes('production deployment commit does not match verified production commit')));
 deployment.commit_sha=originalDeploymentCommit;
 writeEvidence();
 console.log('PASS: production deployment evidence bound to a different commit is rejected');

 const originalLiveUrl=deployment.live_url;
 deployment.live_url='';
 writeEvidence();
 const missingLiveUrl=runGate();
 assert.equal(missingLiveUrl.status,1,'A deployment without a verified live URL must be rejected');
 assert.ok(missingLiveUrl.report.blockers.some(x=>x.includes('production deployment must include') && x.includes('verified live URL')));
 deployment.live_url=originalLiveUrl;
 writeEvidence();
 console.log('PASS: missing live production URL is rejected');

 const protectedLessons=evidence.protected_54_lessons;
 const originalCurrentHash=protectedLessons.current_sha256;
 protectedLessons.current_sha256='d'.repeat(64);
 writeEvidence();
 const changedProtectedAsset=runGate();
 assert.equal(changedProtectedAsset.status,1,'Changed protected production assets must be rejected');
 assert.ok(changedProtectedAsset.report.blockers.some(x=>x.includes('protected_54_lessons baseline/current SHA-256 must match')));
 protectedLessons.current_sha256=originalCurrentHash;
 writeEvidence();
 console.log('PASS: changed 54-lesson preservation hash is rejected');

 const privacy=evidence.privacy;
 const originalPrivacyCommit=privacy.checked_commit_sha;
 privacy.checked_commit_sha='e'.repeat(40);
 writeEvidence();
 const stalePrivacy=runGate();
 assert.equal(stalePrivacy.status,1,'Privacy evidence for another commit must be rejected');
 assert.ok(stalePrivacy.report.blockers.some(x=>x.includes('privacy evidence must be bound to production commit')));
 privacy.checked_commit_sha=originalPrivacyCommit;
 writeEvidence();
 console.log('PASS: privacy evidence bound to a different production commit is rejected');

 const desktop=evidence.desktop_browser_regression;
 const originalDesktopCommit=desktop.tested_commit_sha;
 desktop.tested_commit_sha='f'.repeat(40);
 writeEvidence();
 const staleDesktopCommit=runGate();
 assert.equal(staleDesktopCommit.status,1,'Desktop QA against another commit must be rejected');
 assert.ok(staleDesktopCommit.report.blockers.some(x=>x.includes('desktop_browser_regression evidence must be bound to production commit')));
 desktop.tested_commit_sha=originalDesktopCommit;
 writeEvidence();
 console.log('PASS: browser regression evidence bound to the wrong commit is rejected');

 const mobile=evidence.mobile_browser_regression;
 const originalMobileManifest=mobile.tested_manifest_sha256;
 mobile.tested_manifest_sha256='0'.repeat(64);
 writeEvidence();
 const staleMobileManifest=runGate();
 assert.equal(staleMobileManifest.status,1,'Mobile QA against another approved manifest must be rejected');
 assert.ok(staleMobileManifest.report.blockers.some(x=>x.includes('mobile_browser_regression evidence must be bound to exact approved manifest SHA-256')));
 mobile.tested_manifest_sha256=originalMobileManifest;
 writeEvidence();
 console.log('PASS: mobile regression evidence bound to another manifest is rejected');

 const iphone=evidence.physical_iphone_safari;
 const originalDeviceType=iphone.device_type;
 iphone.device_type='simulator';
 writeEvidence();
 const simulatedIphone=runGate();
 assert.equal(simulatedIphone.status,1,'An iPhone simulator must not satisfy physical-device QA');
 assert.ok(simulatedIphone.report.blockers.some(x=>x.includes('physical_iphone_safari must identify a physical iPhone device')));
 iphone.device_type=originalDeviceType;
 writeEvidence();
 console.log('PASS: simulated iPhone evidence cannot satisfy physical iPhone Safari QA');

 const pages=evidence.github_pages_limits;
 pages.published_site_size_bytes=1_000_000_001;
 writeEvidence();
 const oversizedSite=runGate();
 assert.equal(oversizedSite.status,1,'A published Pages site above 1 GB must be rejected');
 assert.ok(oversizedSite.report.blockers.some(x=>x.includes('published GitHub Pages site must be measured')));
 console.log('PASS: published site above 1 GB is rejected');
 pages.published_site_size_bytes=650000000;
 writeEvidence();

 pages.source_repository_size_bytes=1_000_000_001;
 writeEvidence();
 const oversizedRepo=runGate();
 assert.equal(oversizedRepo.status,1,'A Pages source repository above the recommended 1 GB must be rejected');
 assert.ok(oversizedRepo.report.blockers.some(x=>x.includes('source repository must be measured')));
 console.log('PASS: source repository above the recommended 1 GB is rejected');
 pages.source_repository_size_bytes=129078272;
 writeEvidence();

 pages.pages_artifact_size_bytes=10_000_000_001;
 writeEvidence();
 const oversizedArtifact=runGate();
 assert.equal(oversizedArtifact.status,1,'A Pages artifact above 10 GB must be rejected');
 assert.ok(oversizedArtifact.report.blockers.some(x=>x.includes('deployment artifact must be measured')));
 console.log('PASS: Pages artifact above 10 GB is rejected');
 pages.pages_artifact_size_bytes=500000000;
 writeEvidence();

 pages.deployment_duration_seconds=600;
 writeEvidence();
 const slowDeployment=runGate();
 assert.equal(slowDeployment.status,1,'A Pages deployment taking 10 minutes or longer must be rejected');
 assert.ok(slowDeployment.report.blockers.some(x=>x.includes('complete in under 10 minutes')));
 console.log('PASS: Pages deployment timeout threshold is enforced');
 pages.deployment_duration_seconds=240;
 writeEvidence();

 pages.monthly_bandwidth_estimate_bytes=100_000_000_001;
 writeEvidence();
 const bandwidth=runGate();
 assert.equal(bandwidth.status,1,'Bandwidth above the soft limit requires a mitigation plan');
 assert.ok(bandwidth.report.blockers.some(x=>x.includes('100 GB soft limit without a mitigation plan')));
 console.log('PASS: bandwidth above the 100 GB soft limit requires mitigation evidence');
 pages.monthly_bandwidth_estimate_bytes=20000000000;
 writeEvidence();

 pages.custom_actions_workflow=false;
 pages.builds_per_hour=11;
 writeEvidence();
 const buildRate=runGate();
 assert.equal(buildRate.status,1,'More than ten branch-source builds per hour must be rejected');
 assert.ok(buildRate.report.blockers.some(x=>x.includes('build frequency exceeds 10/hour')));
 console.log('PASS: non-custom Pages build-rate limit is enforced');
 pages.custom_actions_workflow=true;
 pages.builds_per_hour=12;
 writeEvidence();

 pages.artifact_sha256='';
 writeEvidence();
 const missingHash=runGate();
 assert.equal(missingHash.status,1,'A missing Pages artifact hash must be rejected');
 assert.ok(missingHash.report.blockers.some(x=>x.includes('missing SHA-256 for measured GitHub Pages artifact')));
 console.log('PASS: Pages artifact checksum is mandatory');
 pages.artifact_sha256='b'.repeat(64);
 writeEvidence();

 const firstManifestEntry=manifest.entries[0];
 const myanmarSignoff=firstManifestEntry.independent_review_signoffs.myanmar;
 const originalMyanmarReviewer=myanmarSignoff.reviewer_id;
 myanmarSignoff.reviewer_id=firstManifestEntry.author_id;
 writeManifest();writeEvidence();
 const selfMyanmar=runGate();
 assert.equal(selfMyanmar.status,1,'A Myanmar reviewer who is also the author must be rejected');
 assert.ok(selfMyanmar.report.blockers.some(x=>x.includes('independent myanmar reviewer must be') && x.includes('different from author')));
 console.log('PASS: author self-review is rejected for a review dimension');
 myanmarSignoff.reviewer_id=originalMyanmarReviewer;

 const originalListener=evidence.audio.george_headword[0].listener_id;
 evidence.audio.george_headword[0].listener_id=firstManifestEntry.author_id;
 writeEvidence();
 const selfListener=runGate();
 assert.equal(selfListener.status,1,'An author cannot provide their own listening receipt');
 assert.ok(selfListener.report.blockers.some(x=>x.includes('listener is not independent of author')));
 console.log('PASS: author self-listening cannot satisfy the real listening gate');
 evidence.audio.george_headword[0].listener_id=originalListener;
 const originalListenUrl=evidence.audio.george_headword[0].listening_evidence_url;
 evidence.audio.george_headword[0].listening_evidence_url=evidence.audio.george_headword[0].generator_provenance_url;
 writeEvidence();
 const reusedGenerationUrl=runGate();
 assert.equal(reusedGenerationUrl.status,1,'Generation provenance cannot double as listening evidence');
 assert.ok(reusedGenerationUrl.report.blockers.some(x=>x.includes('listening evidence must be separate from generation provenance')));
 console.log('PASS: generation provenance cannot masquerade as listening evidence');
 evidence.audio.george_headword[0].listening_evidence_url=originalListenUrl;
 writeEvidence();

 const originalAiReviewer=firstManifestEntry.independent_review_signoffs.english.reviewer_id;
 firstManifestEntry.independent_review_signoffs.english.reviewer_id='ChatGPT';
 writeManifest();
 const aiReviewer=runGate({testMode:false});
 assert.equal(aiReviewer.status,1,'AI reviewer identities must be rejected in production mode');
 assert.ok(aiReviewer.report.blockers.some(x=>x.includes('non-automated human identity')));
 console.log('PASS: AI/assistant reviewer identities are rejected in production mode');
 firstManifestEntry.independent_review_signoffs.english.reviewer_id='AI Reviewer';
 writeManifest();
 const spacedAiReviewer=runGate({testMode:false});
 assert.equal(spacedAiReviewer.status,1,'AI reviewer identities with spaces must be rejected');
 assert.ok(spacedAiReviewer.report.blockers.some(x=>x.includes('non-automated human identity')));
 firstManifestEntry.independent_review_signoffs.english.reviewer_id=originalAiReviewer;
 writeManifest();
 writeManifest();

 const exampleSignoff=firstManifestEntry.independent_review_signoffs.example;
 const originalExampleHash=exampleSignoff.reviewed_content_sha256;
 exampleSignoff.reviewed_content_sha256='0'.repeat(64);
 writeManifest();writeEvidence();
 const staleExample=runGate();
 assert.equal(staleExample.status,1,'An independent example signoff bound to stale text must be rejected');
 assert.ok(staleExample.report.blockers.some(x=>x.includes('stale or mismatched independent example content hash')));
 console.log('PASS: review signoff is invalidated when reviewed example text changes');
 exampleSignoff.reviewed_content_sha256=originalExampleHash;
 writeManifest();

 const cefrSignoff=firstManifestEntry.independent_review_signoffs.cefr;
 const originalCefrDecision=cefrSignoff.decision;
 cefrSignoff.decision='PENDING';
 writeManifest();writeEvidence();
 const pendingCefr=runGate();
 assert.equal(pendingCefr.status,1,'A pending CEFR review must be rejected');
 assert.ok(pendingCefr.report.blockers.some(x=>x.includes('missing independent cefr approval')));
 console.log('PASS: pending exact-sense CEFR signoff is rejected');
 cefrSignoff.decision=originalCefrDecision;
 writeManifest();writeEvidence();

 const originalCefrLevel=firstManifestEntry.source_cefr_level;
 firstManifestEntry.source_cefr_level='C2';
 writeManifest();
 writeEvidence();
 const wrongCefrLevel=runGate();
 assert.equal(wrongCefrLevel.status,1,'A CEFR label that differs from the approved level must be rejected');
 assert.ok(wrongCefrLevel.report.blockers.some(x=>x.includes('source-backed CEFR label does not match approved level')));
 console.log('PASS: a source CEFR label that conflicts with the manifest level is rejected');

 firstManifestEntry.source_cefr_level=originalCefrLevel;
 writeManifest();
 const originalCefrExcerpt=firstManifestEntry.source_cefr_evidence_excerpt;
 firstManifestEntry.source_cefr_evidence_excerpt='Generic Oxford word-list landing page; no individual headword level is shown';
 writeManifest();
 writeEvidence();
 const genericCefrSource=runGate();
 assert.equal(genericCefrSource.status,1,'A generic word-list URL without a headword-level excerpt must be rejected');
 assert.ok(genericCefrSource.report.blockers.some(x=>x.includes('CEFR evidence excerpt must identify the headword and exact approved level')));
 console.log('PASS: a generic list reference without an exact headword/level excerpt is rejected');

 firstManifestEntry.source_cefr_evidence_excerpt=originalCefrExcerpt;
 writeManifest();
 writeEvidence();

 const first=evidence.audio.george_headword[0];
 first.spoken_text='wrong spoken item';
 writeEvidence();
 const wrongText=runGate();
 assert.equal(wrongText.status,1,'Wrong audio transcript must be rejected');
 assert.ok(wrongText.report.blockers.some(x=>x.includes('audio spoken text mismatch george_headword')));
 console.log('PASS: audio that does not speak the approved headword is rejected');

 evidence.audio.george_headword[0].spoken_text=manifest.entries[0].headword;

 // The shortlist contains repeated example strings. The same exact text may
 // share one file within one voice, but every task still has its own audio record.
 const duplicateExamples=new Map();
 let duplicateExamplePair=null;
 for(let i=0;i<manifest.entries.length;i++){
  const text=manifest.entries[i].example_sentence;
  if(duplicateExamples.has(text)){duplicateExamplePair=[duplicateExamples.get(text),i];break;}
  duplicateExamples.set(text,i);
 }
 assert.ok(duplicateExamplePair,'The source shortlist should contain repeated example text for reuse testing');
 const [reuseIndexA,reuseIndexB]=duplicateExamplePair;
 const reuseA=evidence.audio.george_example[reuseIndexA];
 const reuseB=evidence.audio.george_example[reuseIndexB];
 const reuseBOriginal={path:reuseB.path,sha256:reuseB.sha256};
 reuseB.path=reuseA.path;
 reuseB.sha256=reuseA.sha256;
 writeEvidence();
 const exactReuse=runGate();
 assert.equal(exactReuse.status,0,'Exact same text and same voice may share one audio asset');
 console.log('PASS: exact same text + same voice may reuse one recording across duplicate slots');
 reuseB.path=reuseBOriginal.path;
 reuseB.sha256=reuseBOriginal.sha256;
 writeEvidence();

 // A path must never be reused for a different spoken text or voice.
 const pathA=evidence.audio.george_headword[0];
 const pathB=evidence.audio.george_headword[1];
 const pathBOriginal={path:pathB.path,sha256:pathB.sha256};
 pathB.path=pathA.path;
 pathB.sha256=pathA.sha256;
 writeEvidence();
 const pathReuse=runGate();
 assert.equal(pathReuse.status,1,'One audio path reused for different text must be rejected');
 assert.ok(pathReuse.report.blockers.some(x=>x.includes('audio file reused across different voice/utterance content')));
 console.log('PASS: one audio path cannot be reused for different spoken content');
 pathB.path=pathBOriginal.path;
 pathB.sha256=pathBOriginal.sha256;
 writeEvidence();

 // Distinct paths with the same bytes are also rejected when their text differs.
 const duplicateA=evidence.audio.george_headword[0];
 const duplicateB=evidence.audio.george_headword[1];
 const duplicateBBytes=fs.readFileSync(path.join(tempRoot,duplicateB.path));
 const duplicateBHash=duplicateB.sha256;
 const bytesA=fs.readFileSync(path.join(tempRoot,duplicateA.path));
 fs.writeFileSync(path.join(tempRoot,duplicateB.path),bytesA);
 duplicateB.sha256=duplicateA.sha256;
 writeEvidence();
 const duplicate=runGate();
 assert.equal(duplicate.status,1,'Identical audio bytes for different spoken text must be rejected');
 assert.ok(duplicate.report.blockers.some(x=>x.includes('audio content digest reused across different spoken text or voice')));
 console.log('PASS: duplicate audio bytes across different spoken text are rejected');
 fs.writeFileSync(path.join(tempRoot,duplicateB.path),duplicateBBytes);
 duplicateB.sha256=duplicateBHash;
 writeEvidence();

 // Even identical text cannot reuse the same recording across George and Emma.
 const george=evidence.audio.george_headword[0];
 const emma=evidence.audio.emma_headword[0];
 const emmaBytes=fs.readFileSync(path.join(tempRoot,emma.path));
 const emmaHash=emma.sha256;
 fs.writeFileSync(path.join(tempRoot,emma.path),fs.readFileSync(path.join(tempRoot,george.path)));
 emma.sha256=george.sha256;
 writeEvidence();
 const crossVoice=runGate();
 assert.equal(crossVoice.status,1,'A George recording reused for Emma must be rejected');
 assert.ok(crossVoice.report.blockers.some(x=>x.includes('audio content digest reused across different spoken text or voice')));
 console.log('PASS: same text still requires the correct George/Emma voice');
 fs.writeFileSync(path.join(tempRoot,emma.path),emmaBytes);
 emma.sha256=emmaHash;
 writeEvidence();

 const badAudio=evidence.audio.george_headword[0];
 const badAudioBytes=fs.readFileSync(path.join(tempRoot,badAudio.path));
 const badAudioHash=badAudio.sha256;
 fs.writeFileSync(path.join(tempRoot,badAudio.path),Buffer.from('not an audio file'));
 badAudio.sha256=crypto.createHash('sha256').update(fs.readFileSync(path.join(tempRoot,badAudio.path))).digest('hex');
 writeEvidence();
 const badFormat=runGate();
 assert.equal(badFormat.status,1,'Invalid audio file signature must be rejected');
 assert.ok(badFormat.report.blockers.some(x=>x.includes('unrecognised audio format/signature')));
 console.log('PASS: invalid audio format/signature is rejected');
 fs.writeFileSync(path.join(tempRoot,badAudio.path),badAudioBytes);
 badAudio.sha256=badAudioHash;
 writeEvidence();
 console.log('All release-gate audio evidence tests passed; no real review or audio evidence was created.');
}finally{
 fs.rmSync(tempRoot,{recursive:true,force:true});
}
