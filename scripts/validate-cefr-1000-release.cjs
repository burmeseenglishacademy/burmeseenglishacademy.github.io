#!/usr/bin/env node
'use strict';

/*
 * Fail-closed CEFR-1000 validator.
 * Structural mode is safe for staging CI. Pre/post-deploy modes require
 * signed human evidence and never perform a deployment.
 */
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');

const ROOT = path.resolve(__dirname, '..');
const LEVELS = ['A1', 'A2', 'B1', 'B2', 'C1'];
const TARGET = 200;
const AUTHOR_ACCOUNT = 'waiyanlinyuwai-cpu';
const SHORTLIST_PATH = 'draft/CEFR-1000-PROVISIONAL-SHORTLIST.json';
const TASKS_PATH = 'draft/CEFR-1000-INDEPENDENT-REVIEW-TASKS.json';
const EVIDENCE_PATH = 'draft/CEFR-1000-RELEASE-EVIDENCE.json';
const APPROVED_PATH = 'draft/CEFR-1000-APPROVED-RELEASE.json';
const REQUIRED_BROWSER_PROFILES = [
  'chromium-desktop',
  'webkit-desktop',
  'chromium-pixel7',
  'webkit-iphone13-emulation'
];
const REQUIRED_PROTECTED_FILES = [
  'content.js',
  'ielts-vocabulary-data.js',
  'audio-manifest.js',
  'audio-player.js',
  'audio-integration.js'
];
const failures = [];

function fail(message) { failures.push(message); }
function readText(relative) {
  const full = path.resolve(ROOT, relative);
  if (!full.startsWith(ROOT + path.sep)) throw new Error('Path escapes repository: ' + relative);
  return fs.readFileSync(full, 'utf8');
}
function readJson(relative) {
  try { return JSON.parse(readText(relative)); }
  catch (error) { fail('Cannot read valid JSON ' + relative + ': ' + error.message); return null; }
}
function norm(value) { return String(value ?? '').trim().toLocaleLowerCase('en-GB').replace(/\s+/g, ' '); }
function nonEmpty(value) { return typeof value === 'string' && value.trim().length > 0; }
function isDate(value) { return typeof value === 'string' && !Number.isNaN(Date.parse(value)); }
function isSha256(value) { return typeof value === 'string' && /^[a-f0-9]{64}$/i.test(value); }
function isGitSha(value) { return typeof value === 'string' && /^[a-f0-9]{40}$/i.test(value); }
function isHttps(value) { try { return new URL(value).protocol === 'https:'; } catch { return false; } }
function sha256(value) { return crypto.createHash('sha256').update(value).digest('hex'); }
function identityIsIndependent(value) {
  const id = norm(value);
  return nonEmpty(value) && id !== AUTHOR_ACCOUNT && !id.includes('waiyanlinyuwai') && !id.includes('assistant') && !id.includes('chatgpt');
}
function getEntryWord(entry) { return entry?.word ?? entry?.headword ?? ''; }
function getEntryPos(entry) { return entry?.part_of_speech ?? entry?.pos ?? ''; }
function getEntryLevel(entry) { return entry?.level ?? ''; }
function contentDigest(entry) {
  return sha256([
    entry?.english_definition ?? '',
    entry?.burmese_meaning ?? '',
    entry?.example_sentence ?? ''
  ].join('\n'));
}
function countByLevel(items, field = 'level') {
  return Object.fromEntries(LEVELS.map(level => [level, items.filter(item => item?.[field] === level).length]));
}
function assertCountMap(label, map) {
  for (const level of LEVELS) {
    if (map[level] !== TARGET) fail(label + ' ' + level + ' must be 200; found ' + String(map[level]));
  }
}
function validHttpsList(items) {
  return Array.isArray(items) && items.length > 0 && items.every(isHttps);
}

function validateStructure(selectedLevel = null) {
  const shortlist = readJson(SHORTLIST_PATH);
  const taskFile = readJson(TASKS_PATH);
  const evidence = readJson(EVIDENCE_PATH);
  if (!shortlist || !taskFile || !evidence) return { shortlist, taskFile, evidence, entries: [], tasks: [] };

  const entries = Array.isArray(shortlist.entries) ? shortlist.entries : [];
  const tasks = Array.isArray(taskFile.tasks) ? taskFile.tasks : [];
  if (entries.length !== 1000) fail('Provisional shortlist must contain exactly 1,000 entries; found ' + entries.length);
  if (tasks.length !== 1000) fail('Independent-review task file must contain exactly 1,000 tasks; found ' + tasks.length);
  assertCountMap('Shortlist count', countByLevel(entries));
  assertCountMap('Task count', countByLevel(tasks));
  if (shortlist.counts_by_level) assertCountMap('Shortlist declared count', shortlist.counts_by_level);
  if (taskFile.counts_by_level) assertCountMap('Task declared count', taskFile.counts_by_level);
  if (taskFile.source_shortlist_blob_sha !== '475e68ae17ab97bd937e73e5ce4794e0dcd76551' &&
      taskFile.source_shortlist_blob_sha !== shortlist.source_blob_sha) {
    // The frozen task file records the exact shortlist blob; the literal is the
    // current user-approved shortlist provenance and is intentionally strict.
    fail('Task file no longer points to the frozen provisional shortlist blob');
  }

  const seenWords = new Map();
  const entryByKey = new Map();
  const taskIdByEntryKey = new Map(tasks.map(task => [
    task.level + '|' + norm(task.headword) + '|' + norm(task.part_of_speech),
    task.task_id
  ]));
  for (const entry of entries) {
    const word = norm(entry.word);
    const level = entry.level;
    const pos = norm(entry.part_of_speech);
    if (!word) { fail('Shortlist entry has an empty headword'); continue; }
    if (!LEVELS.includes(level)) fail('Unsupported shortlist CEFR level for ' + word + ': ' + level);
    if (!pos) fail('Missing part of speech for ' + word);
    if (seenWords.has(word)) fail('Duplicate headword across the 1,000-word bank: ' + word);
    else seenWords.set(word, level);
    const key = level + '|' + word + '|' + pos;
    if (entryByKey.has(key)) fail('Duplicate headword/sense key: ' + key);
    entryByKey.set(key, entry);
    for (const field of ['english_definition', 'burmese_meaning', 'example_sentence']) {
      if (!nonEmpty(entry[field])) fail('Missing ' + field + ' for ' + word);
    }
    if (typeof entry.editorial_hold !== 'boolean') fail('Editorial hold must remain an explicit boolean: ' + word);
    const linkedTaskId = taskIdByEntryKey.get(key);
    const entryReceipt = Array.isArray(evidence.independent_word_review_receipts)
      ? evidence.independent_word_review_receipts.find(r => r.task_id === linkedTaskId)
      : null;
    for (const field of ['reviewed_english', 'reviewed_burmese', 'reviewed_example', 'reviewed_level', 'reviewed_pronunciation', 'release_approved']) {
      if (typeof entry[field] !== 'boolean') fail('Review flag must remain an explicit boolean: ' + field + ' for ' + word);
      if (entry[field] === true && !entryReceipt) fail('Review/approval flag cannot be set without a signed independent receipt: ' + word + ' (' + field + ')');
    }
    if (entry.editorial_hold === false && !entryReceipt) fail('Editorial hold cannot be lifted without a signed independent receipt: ' + word);
    if (selectedLevel && level === selectedLevel && !entry.example_sentence.endsWith('.')
        && !/[?!]$/.test(entry.example_sentence.trim())) {
      fail('Example should have terminal punctuation: ' + word);
    }
  }

  const seenTaskIds = new Set();
  const taskById = new Map();
  const taskIdentity = new Set();
  for (const task of tasks) {
    if (!nonEmpty(task.task_id) || seenTaskIds.has(task.task_id)) fail('Missing or duplicate task_id: ' + String(task.task_id));
    seenTaskIds.add(task.task_id);
    taskById.set(task.task_id, task);
    const word = norm(task.headword);
    const pos = norm(task.part_of_speech);
    const key = task.level + '|' + word + '|' + pos;
    if (taskIdentity.has(key)) fail('Duplicate task identity: ' + key);
    taskIdentity.add(key);
    if (!entryByKey.has(key)) fail('Task does not map to a shortlist entry: ' + key);
    if (!/^CEFR1000-(A1|A2|B1|B2|C1)-\d{4}$/.test(task.task_id || '')) fail('Malformed task ID: ' + task.task_id);
    const taskReceipt = Array.isArray(evidence.independent_word_review_receipts)
      ? evidence.independent_word_review_receipts.find(r => r.task_id === task.task_id)
      : null;
    if (task.review_status !== 'PENDING_INDEPENDENT_REVIEW' && !taskReceipt) fail('Task cannot leave pending status without a signed independent receipt: ' + task.task_id);
    for (const field of ['english_definition_review', 'myanmar_meaning_review', 'original_example_review', 'exact_sense_cefr_review', 'pronunciation_review']) {
      if (!nonEmpty(task[field])) fail('Task ' + task.task_id + ' has an empty ' + field);
      if (task[field] !== 'PENDING' && !taskReceipt) fail('Task ' + task.task_id + ' cannot record a review result without a signed independent receipt');
    }
    if (typeof task.approval !== 'boolean') fail('Task approval must remain an explicit boolean: ' + task.task_id);
    if (task.approval === true && !taskReceipt) fail('Task approval cannot be set without a signed independent receipt: ' + task.task_id);
    if ((task.reviewer_identity || task.reviewer_signed_at) && !taskReceipt) fail('Reviewer identity/signature cannot be recorded without a signed independent receipt: ' + task.task_id);
  }
  if (seenWords.size !== 1000) fail('Unique headword count must be 1,000; found ' + seenWords.size);
  if (taskIdentity.size !== entries.length) fail('Tasks do not map one-to-one to shortlist entries');

  const writtenCounts = countByLevel(entries.filter(e =>
    nonEmpty(e.english_definition) && nonEmpty(e.burmese_meaning) && nonEmpty(e.example_sentence)));
  const independentCounts = Object.fromEntries(LEVELS.map(level => [level,
    entries.filter(e => e.level === level && e.reviewed_english === true &&
      e.reviewed_burmese === true && e.reviewed_example === true && e.reviewed_level === true).length
  ]));
  console.log(JSON.stringify({
    mode: selectedLevel ? 'structural-level' : 'structural-all',
    selected_level: selectedLevel,
    provisional_written_by_level: writtenCounts,
    fully_independently_checked_by_level: independentCounts,
    independent_approved_by_level: shortlist.independently_approved_by_level || null,
    unique_headwords: seenWords.size,
    all_provisional_entries_on_hold: entries.every(e => e.editorial_hold === true && e.release_approved === false)
  }, null, 2));
  return { shortlist, taskFile, evidence, entries, tasks, taskById };
}

function checkPassCheck(check, label) {
  if (!check || check.status !== 'PASS' || !nonEmpty(check.notes)) fail(label + ' must have PASS and substantive notes');
}
function checkApprovedManifest(context) {
  const { evidence, tasks } = context;
  const relative = evidence.approved_dataset_path || APPROVED_PATH;
  let manifest = null;
  let manifestSha = null;
  try {
    const raw = readText(relative);
    manifestSha = sha256(raw);
    manifest = JSON.parse(raw);
  } catch (error) {
    fail('Approved manifest missing/unreadable: ' + relative + ' (' + error.message + ')');
  }
  if (!manifest) return { manifest: null, manifestSha: null, entries: [], byTask: new Map() };
  if (evidence.approved_dataset_sha256 !== manifestSha) fail('approved_dataset_sha256 does not match the approved manifest bytes');
  const entries = Array.isArray(manifest.entries) ? manifest.entries : [];
  if (entries.length !== 1000) fail('Approved manifest must contain exactly 1,000 entries; found ' + entries.length);
  assertCountMap('Approved manifest count', countByLevel(entries));
  const seenWords = new Set();
  const byTask = new Map();
  for (const entry of entries) {
    const word = norm(getEntryWord(entry));
    const taskId = entry.task_id;
    if (!word) fail('Approved manifest has an empty headword');
    if (seenWords.has(word)) fail('Approved manifest contains duplicate headword: ' + word);
    seenWords.add(word);
    if (!nonEmpty(taskId) || byTask.has(taskId)) fail('Approved manifest has missing/duplicate task_id: ' + String(taskId));
    byTask.set(taskId, entry);
    for (const field of ['english_definition', 'burmese_meaning', 'example_sentence']) {
      if (!nonEmpty(entry[field])) fail('Approved manifest missing ' + field + ' for ' + word);
    }
    if (!tasks.some(t => t.task_id === taskId)) fail('Approved manifest task ID is not in the frozen review task file: ' + taskId);
  }
  if (byTask.size !== 1000) fail('Approved manifest task mapping must contain 1,000 unique task IDs');
  return { manifest, manifestSha, entries, byTask };
}

function checkIndependentReviews(context, approved) {
  const receipts = context.evidence.independent_word_review_receipts;
  if (!Array.isArray(receipts) || receipts.length !== 1000) {
    fail('Independent word-review receipts must contain exactly 1,000 signed records; found ' + (Array.isArray(receipts) ? receipts.length : 'missing'));
    return;
  }
  const seen = new Set();
  for (const receipt of receipts) {
    const id = receipt.task_id;
    if (!nonEmpty(id) || seen.has(id)) { fail('Duplicate/missing independent review receipt task_id: ' + String(id)); continue; }
    seen.add(id);
    const entry = approved.byTask.get(id);
    if (!entry) { fail('Independent receipt has no approved-manifest entry: ' + id); continue; }
    if (norm(receipt.headword) !== norm(getEntryWord(entry)) || receipt.level !== getEntryLevel(entry) ||
        norm(receipt.part_of_speech) !== norm(getEntryPos(entry))) fail('Independent receipt identity mismatch: ' + id);
    if (receipt.content_sha256 !== contentDigest(entry)) fail('Independent receipt is not bound to final bilingual/example content: ' + id);
    if (!identityIsIndependent(receipt.reviewer_identity)) fail('Reviewer is not independent or has no identity: ' + id);
    if (!nonEmpty(receipt.reviewer_role) || !['fluent', 'native', 'professional'].includes(receipt.myanmar_proficiency)) fail('Reviewer role or fluent Myanmar qualification missing: ' + id);
    if (receipt.independence_attestation !== true || receipt.conflict_of_interest !== false || !isDate(receipt.signed_at)) fail('Independent attestation/conflict declaration/signature missing: ' + id);
    const checks = receipt.checks || {};
    checkPassCheck(checks.english, id + ' English review');
    checkPassCheck(checks.myanmar, id + ' Myanmar review');
    checkPassCheck(checks.example, id + ' original example review');
    const cefr = checks.cefr;
    if (!cefr || cefr.status !== 'PASS' || !Array.isArray(cefr.sources) || cefr.sources.length === 0) {
      fail(id + ' source-backed exact-sense CEFR review missing');
    } else {
      const matching = cefr.sources.some(source =>
        isHttps(source.url) && nonEmpty(source.source_name) && isDate(source.observed_on) &&
        source.level === getEntryLevel(entry) && norm(source.part_of_speech) === norm(getEntryPos(entry)) &&
        nonEmpty(source.exact_sense) && source.exact_sense_matches === true
      );
      if (!matching) fail(id + ' has no source matching exact sense, POS and CEFR level');
    }
  }
  if (seen.size !== 1000) fail('Independent review coverage must be 1,000 unique task IDs; found ' + seen.size);
}

function checkAudio(context, approved) {
  const receipts = context.evidence.audio_listening_receipts;
  if (!Array.isArray(receipts) || receipts.length !== 4000) {
    fail('Audio listening receipts must cover 4,000 voice/asset combinations; found ' + (Array.isArray(receipts) ? receipts.length : 'missing'));
    return;
  }
  const seen = new Set();
  for (const receipt of receipts) {
    const id = receipt.task_id;
    const entry = approved.byTask.get(id);
    const voice = receipt.voice;
    const assetType = receipt.asset_type;
    const key = [id, voice, assetType].join('|');
    if (seen.has(key)) { fail('Duplicate audio listening receipt: ' + key); continue; }
    seen.add(key);
    if (!entry) { fail('Audio receipt has no approved-manifest task: ' + id); continue; }
    if (!['George', 'Emma'].includes(voice) || !['headword', 'example'].includes(assetType)) fail('Invalid voice or asset_type: ' + key);
    const text = assetType === 'headword' ? getEntryWord(entry) : entry.example_sentence;
    if (receipt.text_sha256 !== sha256(text)) fail('Audio receipt text hash mismatch: ' + key);
    if (!nonEmpty(receipt.asset_path) || path.isAbsolute(receipt.asset_path) || receipt.asset_path.split(/[\\/]/).includes('..')) {
      fail('Audio asset path must be a safe repository-relative path: ' + key);
    } else {
      const full = path.resolve(ROOT, receipt.asset_path);
      if (!full.startsWith(ROOT + path.sep) || !fs.existsSync(full)) fail('Audio asset file is missing: ' + receipt.asset_path);
      else if (receipt.asset_sha256 !== sha256(fs.readFileSync(full))) fail('Audio asset SHA-256 mismatch: ' + receipt.asset_path);
    }
    if (!isDate(receipt.generated_at) || !nonEmpty(receipt.generator) || !identityIsIndependent(receipt.listener_identity) ||
        !isDate(receipt.listened_at) || receipt.listening_method !== 'human_playback' || receipt.verdict !== 'PASS' || !nonEmpty(receipt.notes)) {
      fail('Real human listening signoff incomplete: ' + key);
    }
  }
  if (seen.size !== 4000) fail('Audio coverage must contain 4,000 unique task/voice/type combinations; found ' + seen.size);
}

function checkBrowser(context) {
  const checks = context.evidence.automated_browser_checks;
  if (!Array.isArray(checks)) { fail('automated_browser_checks must be an array'); return; }
  for (const profile of REQUIRED_BROWSER_PROFILES) {
    const item = checks.find(x => x.profile === profile);
    if (!item) { fail('Missing automated browser profile: ' + profile); continue; }
    if (item.result !== 'PASS' || !isDate(item.tested_at) || !isGitSha(item.tested_commit_sha) ||
        !Number.isInteger(item.workflow_run_id) || !isHttps(item.workflow_run_url)) fail('Browser receipt metadata incomplete: ' + profile);
    for (const key of ['cefr_route', 'george_emma_audio', 'lessons_54', 'ielts_1000', 'privacy']) {
      if (item.checks?.[key] !== true) fail('Browser check ' + key + ' did not pass: ' + profile);
    }
  }
}

function checkPhysicalIphone(context) {
  const item = context.evidence.physical_iphone_safari_check;
  if (!item || item.physical_device !== true || !/iphone/i.test(item.device_model || '') || item.browser !== 'Safari' ||
      !nonEmpty(item.ios_version) || !nonEmpty(item.safari_version) || !isGitSha(item.tested_commit_sha) ||
      !isDate(item.tested_at) || !identityIsIndependent(item.tester_identity) || item.result !== 'PASS' ||
      !validHttpsList(item.evidence_urls)) {
    fail('Physical iPhone Safari evidence is missing or incomplete (emulation is not accepted)');
    return;
  }
  for (const key of ['cefr_vocab', 'real_audio_george', 'real_audio_emma', 'lesson_navigation', 'ielts_1000', 'privacy']) {
    if (item.checks?.[key] !== true) fail('Physical iPhone Safari check ' + key + ' did not pass');
  }
}

function checkHosting(context) {
  const item = context.evidence.hosting_limits_check;
  if (!item || item.provider !== 'GitHub Pages' || item.result !== 'PASS' || !isDate(item.checked_at) ||
      !nonEmpty(item.verified_by) || !validHttpsList(item.evidence_urls)) {
    fail('Measured GitHub Pages hosting-limit assessment is missing or incomplete');
    return;
  }
  const limits = [
    ['published_site_bytes', 1_000_000_000],
    ['source_repository_bytes', 1_000_000_000],
    ['deployment_duration_seconds', 600],
    ['monthly_bandwidth_estimate_bytes', 100_000_000_000]
  ];
  for (const [field, maximum] of limits) {
    if (!Number.isFinite(item[field]) || item[field] <= 0 || item[field] > maximum) {
      fail('Hosting metric ' + field + ' missing or exceeds documented limit ' + maximum);
    }
  }
  if (!Number.isInteger(item.builds_in_busiest_hour) || item.builds_in_busiest_hour < 0 ||
      (item.builds_in_busiest_hour > 10 && item.custom_actions_workflow !== true)) {
    fail('GitHub Pages build-frequency assessment missing or exceeds 10 builds/hour without a custom Actions workflow');
  }
}

function checkProtectedAssets(context) {
  const item = context.evidence.protected_production_assets_check;
  if (!item || item.result !== 'PASS' || item.base_ref !== 'main' || !isGitSha(item.base_sha) ||
      !isGitSha(item.staging_sha) || !isDate(item.verified_at) || !nonEmpty(item.verified_by) ||
      !validHttpsList(item.evidence_urls)) {
    fail('Protected production asset comparison against main is missing or incomplete');
    return;
  }
  if (item.lessons_count !== 54 || item.ielts_entries_count !== 1000 ||
      item.george_audio_files_count !== 2326 || item.emma_audio_files_count !== 2326 ||
      item.privacy_regression_pass !== true) fail('Protected production lesson/IELTS/audio/privacy counts or checks failed');
  const protectedFiles = Array.isArray(item.protected_files) ? item.protected_files : [];
  for (const file of REQUIRED_PROTECTED_FILES) {
    const match = protectedFiles.find(x => x.path === file);
    if (!match || match.same !== true || !isSha256(match.main_sha256) ||
        !isSha256(match.staging_sha256) || match.main_sha256 !== match.staging_sha256) {
      fail('Protected production file is not hash-identical to main: ' + file);
    }
  }
}

function checkDeployment(context, approved) {
  const item = context.evidence.production_deployment_confirmation;
  if (!item || item.environment !== 'production' || item.deployed_ref !== 'main' ||
      !isGitSha(item.deployed_sha) || !Number.isInteger(item.deployment_run_id) ||
      !isHttps(item.deployment_run_url) || !isHttps(item.production_url) || item.http_status !== 200 ||
      item.approved_dataset_sha256 !== approved.manifestSha || item.live_manifest_sha256 !== approved.manifestSha ||
      !isDate(item.verified_at) || !nonEmpty(item.verified_by)) {
    fail('Confirmed production deployment evidence is missing or does not match the approved manifest');
  }
}

function runReleaseGate(mode) {
  const context = validateStructure();
  const approved = checkApprovedManifest(context);
  checkIndependentReviews(context, approved);
  checkAudio(context, approved);
  checkBrowser(context);
  checkPhysicalIphone(context);
  checkHosting(context);
  checkProtectedAssets(context);
  if (mode === 'postdeploy') checkDeployment(context, approved);
  const expectedStatus = mode === 'postdeploy' ? 'LIVE_CONFIRMED' : 'READY_FOR_DEPLOYMENT';
  if (context.evidence?.status !== expectedStatus) fail('Release evidence status must be ' + expectedStatus + '; found ' + String(context.evidence?.status));
  console.log('Release gate mode: ' + mode);
}

function main() {
  const args = process.argv.slice(2);
  const levelIndex = args.indexOf('--level');
  if (levelIndex >= 0) {
    const level = args[levelIndex + 1];
    if (!LEVELS.includes(level)) { console.error('Use --level A1|A2|B1|B2|C1'); process.exitCode = 2; return; }
    validateStructure(level);
  } else if (args.includes('--predeploy')) {
    runReleaseGate('predeploy');
  } else if (args.includes('--postdeploy')) {
    runReleaseGate('postdeploy');
  } else {
    console.error('Usage: node scripts/validate-cefr-1000-release.cjs --level A1|A2|B1|B2|C1 | --predeploy | --postdeploy');
    process.exitCode = 2;
    return;
  }
  if (failures.length) {
    console.error('\nBLOCKED — fail-closed validation found ' + failures.length + ' issue(s):');
    for (const failure of failures) console.error(' - ' + failure);
    process.exitCode = 1;
  } else {
    console.log('PASS — all requested checks passed. This validator does not deploy or publish.');
  }
}

main();
