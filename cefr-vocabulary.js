/* BEA CEFR Word Bank — pure client-side rendering; no API, tracking or storage.
 * Loaded for staging QA, but the route remains fail-closed until all 1,000
 * independently approved entries and prerecorded British clips pass the release gates.
 */
(function(root){
 'use strict';
 const GOALS={A1:200,A2:200,B1:200,B2:200,C1:200};
 const order=Object.keys(GOALS),size=24;
 let level='A1',query='',page=0,voice='bm_george',activeAudio=null,audioStatus='';
 function safe(value){
  return String(value??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 }
 function validDate(value){
  if(typeof value!=='string'||!/^([0-9]{4})-([0-9]{2})-([0-9]{2})$/.test(value))return false;
  const time=Date.parse(value+'T00:00:00Z');
  return !Number.isNaN(time)&&new Date(time).toISOString().slice(0,10)===value;
 }
 function validUrl(value){return typeof value==='string'&&value.startsWith('https://')}
 function hasMyanmar(value){
  return Array.from(String(value||'')).some(ch=>{
   const cp=ch.codePointAt(0);
   return (cp>=0x1000&&cp<=0x109F)||(cp>=0xAA60&&cp<=0xAA7F);
  });
 }
 function ready(){
  const data=root.CEFR_VOCAB_BANK,manifest=root.CEFR_AUDIO_MANIFEST;
  if(!data||data.release_status!=='VERIFIED_FOR_RELEASE'||!Array.isArray(data.entries)||data.entries.length!==1000)return false;
  if(!manifest||manifest.release_status!=='VERIFIED_FOR_RELEASE'||!manifest.clips||!manifest.listening_signoffs||!manifest.voices)return false;
  const requiredGates=['independent_review','source_evidence','audio_generation','audio_listening','browser_regression','mobile_regression','physical_iphone_safari','hosting_limits','protected_assets','production_deployment'];
  if(!data.release_gate||!requiredGates.every(g=>data.release_gate[g]===true))return false;
  if(!['bm_george','bf_emma'].every(v=>manifest.voices[v]?.locale==='en-GB'))return false;
  const levels={A1:0,A2:0,B1:0,B2:0,C1:0},seen=new Set();
  for(const row of data.entries){
   if(!row||!Object.hasOwn(levels,row.level)||!row.word||!row.english_definition||!row.burmese_meaning||!row.example_sentence||!row.part_of_speech)return false;
   if(row.editorial_hold!==false||row.release_approved!==true)return false;
   if(!['reviewed_english','reviewed_burmese','reviewed_example','reviewed_level','reviewed_pronunciation'].every(flag=>row[flag]===true))return false;
   if(!['source_english','source_burmese','source_level'].every(field=>validUrl(row[field])))return false;
   if(!validDate(row.source_observed_on)||!hasMyanmar(row.burmese_meaning))return false;
   if(!Array.isArray(row.source_evidence)||!row.source_evidence.some(e=>e&&e.cefr_label===row.level&&validUrl(e.source_url)&&validDate(e.observed_on)&&typeof e.exact_sense==='string'&&e.exact_sense.trim()))return false;
   const review=row.independent_review;
   if(!review||review.status!=='APPROVED'||typeof review.reviewer_identity!=='string'||!review.reviewer_identity.trim()||!validDate(review.signed_at)||review.independence_declaration!==true||review.conflict_of_interest!==false)return false;
   for(const text of [row.display_word||row.word,row.example_sentence]){
    const voices=manifest.clips[text],signoffs=manifest.listening_signoffs[text];
    if(!voices||!signoffs||!['bm_george','bf_emma'].every(v=>{
     const prefix='cefr-audio/'+v+'/';
     const path=voices[v],signoff=signoffs[v];
     if(typeof path!=='string'||!path.startsWith(prefix)||!signoff)return false;
     const filename=path.slice(prefix.length);
     return /^[0-9a-f]{24}[.]mp3$/.test(filename)&&signoff.result==='PASS'&&
      signoff.method==='human_playback'&&typeof signoff.listener_identity==='string'&&
      signoff.listener_identity.trim()&&validDate(signoff.listened_at)&&validUrl(signoff.evidence_url);
    }))return false;
   }
   levels[row.level]++;
   const key=row.word.normalize('NFKC').trim().toLowerCase();
   if(seen.has(key))return false;
   seen.add(key);
  }
  return order.every(x=>levels[x]===GOALS[x]);
 }
 function results(){
  return root.CEFR_VOCAB_BANK.entries.filter(e=>
   e.level===level&&(!query||[e.word,e.english_definition,e.burmese_meaning,e.example_sentence]
    .some(v=>String(v).toLocaleLowerCase().includes(query.toLocaleLowerCase()))));
 }
 function card(e){
  const i=root.CEFR_VOCAB_BANK.entries.indexOf(e);
  return `<article class="panel" data-cefr-card="${i}" style="margin:0">
    <div class="split"><h3 style="margin:0">${safe(e.display_word||e.word)}</h3><span class="level-pill">${safe(e.level)} · ${safe(e.part_of_speech||'')}</span></div>
    <p>${safe(e.english_definition)}</p><p class="mm" lang="my">${safe(e.burmese_meaning)}</p>
    <p class="muted"><em>${safe(e.example_sentence)}</em></p>
    <div class="toolbar-actions">
     <button type="button" class="btn soft sm" data-cefr-speak="${i}" data-part="word" aria-label="Speak word in selected British voice">🔊 Word</button>
     <button type="button" class="btn outline sm" data-cefr-speak="${i}" data-part="example" aria-label="Speak example in selected British voice">▶ Example</button>
    </div>
   </article>`;
 }
 function render(){
  if(!ready())return `<div class="page"><h1>CEFR Vocabulary</h1><p>This word bank is undergoing accuracy and audio checks. The current Academy lessons and IELTS words remain available.</p><a class="btn outline" href="#home">Back to Academy</a></div>`;
  const items=results(),maxPage=Math.max(1,Math.ceil(items.length/size));
  page=Math.min(page,maxPage-1);
  const cards=items.slice(page*size,(page+1)*size);
  return `<div class="page" id="cefrVocabularyPage"><div class="eyebrow">ENGLISH + မြန်မာ · A1–C1</div>
   <h1>1,000 English words. Five steps forward.</h1>
   <p>English definitions, Burmese meanings and original example sentences. Choose a recorded British voice for the headword or example.</p>
   <p class="mm" lang="my">အဆင့်အလိုက် ဝေါဟာရများကို ရှာဖွေဖတ်ရှုပြီး George သို့မဟုတ် Emma အသံဖြင့် နားထောင်နိုင်ပါတယ်။</p>
   <div class="toolbar-actions" role="group" aria-label="Choose recorded British voice">
    <button class="btn ${voice==='bm_george'?'primary':'outline'}" type="button" data-cefr-voice="bm_george" aria-pressed="${voice==='bm_george'?'true':'false'}">George</button>
    <button class="btn ${voice==='bf_emma'?'primary':'outline'}" type="button" data-cefr-voice="bf_emma" aria-pressed="${voice==='bf_emma'?'true':'false'}">Emma</button>
   </div>
   <p class="note-small" id="cefrAudioStatus" aria-live="polite">${safe(audioStatus)}</p>
   <div class="toolbar-actions" role="group" aria-label="Choose vocabulary level">
   ${order.map(l=>`<button class="btn ${l===level?'primary':'outline'}" type="button" data-cefr-level="${l}" aria-pressed="${l===level?'true':'false'}">${l} · ${GOALS[l].toLocaleString()}</button>`).join('')}</div>
   <div class="word-bank-controls" style="margin:18px 0"><div class="word-bank-search-field">
    <label for="cefrSearch">Search words, definitions or Burmese meaning</label>
    <input class="search" id="cefrSearch" type="search" autocomplete="off" spellcheck="false" value="${safe(query)}" placeholder="Search this level…">
   </div></div>
   <p class="muted" id="cefrResultCount">${items.length.toLocaleString()} words · ${level} · Page ${page+1} of ${maxPage}</p>
   <div class="word-bank-grid">${cards.length?cards.map(card).join(''):'<p>No matching words in this level.</p>'}</div>
   <nav class="word-bank-pagination" aria-label="CEFR vocabulary pages">
    <button type="button" class="btn outline" data-cefr-page="previous" ${page===0?'disabled':''}>← Previous</button>
    <span>Page ${page+1} of ${maxPage}</span>
    <button type="button" class="btn outline" data-cefr-page="next" ${page+1>=maxPage?'disabled':''}>Next →</button>
   </nav><p class="note-small">Level labels are editorial curriculum selections, not an official CEFR certificate. No learner progress, preferences or results are stored.</p>
  </div>`;
 }
 function mount(){
  const app=document.getElementById('app');if(!app)return;
  app.innerHTML=render();
 }
 function stopAudio(){if(activeAudio){try{activeAudio.pause();activeAudio.currentTime=0}catch(e){}activeAudio=null}}
 function playCefrAudio(text){
  const src=root.CEFR_AUDIO_MANIFEST?.clips?.[text]?.[voice];
  if(!src||typeof root.Audio!=='function'){audioStatus='Recorded audio is not available yet.';mount();return}
  stopAudio();
  const audio=new root.Audio(src);activeAudio=audio;
  audio.addEventListener('ended',()=>{if(activeAudio===audio)activeAudio=null});
  audio.addEventListener('error',()=>{if(activeAudio===audio)activeAudio=null;audioStatus='Unable to play this recorded clip.';mount()},{once:true});
  audioStatus='Playing '+(voice==='bm_george'?'George':'Emma')+' · British English';
  mount();
  const result=audio.play();
  if(result&&typeof result.catch==='function')result.catch(()=>{audioStatus='Playback was blocked by the browser. Tap the audio button again.';mount()});
 }
 function click(ev){
  const target=ev.target?.closest?.('[data-cefr-level],[data-cefr-page],[data-cefr-speak],[data-cefr-voice]');
  if(!target||!document.getElementById('cefrVocabularyPage'))return;
  if(target.dataset.cefrVoice){voice=target.dataset.cefrVoice;stopAudio();audioStatus='Selected '+(voice==='bm_george'?'George':'Emma')+' · British English';mount();return;}
  if(target.dataset.cefrLevel){level=target.dataset.cefrLevel;query='';page=0;mount();return;}
  if(target.dataset.cefrPage){page=Math.max(0,page+(target.dataset.cefrPage==='next'?1:-1));mount();return;}
  if(target.dataset.cefrSpeak){
   const i=Number(target.dataset.cefrSpeak),word=root.CEFR_VOCAB_BANK.entries[i];
   if(!word)return;
   playCefrAudio(target.dataset.part==='example'?word.example_sentence:(word.display_word||word.word));
  }
 }
 function input(ev){
  if(ev.target?.id!=='cefrSearch')return;
  query=ev.target.value;page=0;
  const selection=document.activeElement===ev.target;
  const caret=selection?ev.target.selectionStart:0;
  mount();
  const el=document.getElementById('cefrSearch');
  if(selection&&el){el.focus();try{el.setSelectionRange(caret,caret)}catch(e){}}
 }
 document.addEventListener('click',click);
 document.addEventListener('input',input);
 root.BEACefr={render,ready,go:mount};
})(window);
