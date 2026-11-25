const LEVELS=['A0','A1','A2','B1','B2','C1','C2'];
const types={choice:'Choose one',blank:'Fill the blank',true_false:'True or false',match:'Match pairs',order:'Build a sentence'};
const STORE='parole-practice-v1';
export const normalizeAnswer=s=>String(s??'').normalize('NFC').replace(/[’ʼ]/g,"'").replace(/\s+/g,' ').trim().toLocaleLowerCase('fr');
export function gradeTask(task,answer){
  if(task.kind==='match')return task.answer.every(([_,right],i)=>answer?.[i]===right);
  if(task.kind==='true_false')return answer===task.answer;
  return normalizeAnswer(answer)===normalizeAnswer(task.answer);
}
export function shuffled(array){
  const a=[...array];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;
}
export function createPractice(e,render){
  let catalog,loading,error='',level='A0',topic='All',pack,queue=[],at=0,draft,checked=false,hint=false,done=false,first=[],missed=[],review=false,choices=[],tokens=[],picked=[];
  const levels=new Map();let request=0;
  let saved={};try{saved=JSON.parse(localStorage.getItem(STORE)||'{}');if(!saved||typeof saved!=='object'||Array.isArray(saved))saved={};}catch{}
  function save(){try{localStorage.setItem(STORE,JSON.stringify(saved));}catch{}}
  function prepare(){draft=undefined;checked=false;hint=false;picked=[];const task=queue[at];choices=shuffled(task.options||[]);tokens=shuffled((task.tokens||[]).map((text,id)=>({text,id})));}
  async function mount(){if(catalog||loading||error)return;loading=true;try{const r=await fetch('./data/practice/catalog.json');if(!r.ok)throw Error();catalog=await r.json();error='';}catch{error='Could not load Practice. Please try again.';}finally{loading=false;render();}}
  async function start(id){const version=++request;error='';try{if(!levels.has(level)){const r=await fetch(`./data/practice/${level.toLowerCase()}.json`);if(!r.ok)throw Error();levels.set(level,await r.json());}if(version!==request)return;const next=levels.get(level)[id];if(!next)throw Error();pack=next;queue=pack.tasks;at=0;first=[];missed=[];done=false;review=false;prepare();render();focus();}catch{error='Could not open this set. Try again.';render();}}
  function focus(){queueMicrotask(()=>document.querySelector('[data-practice-focus]')?.focus({preventScroll:true}));}
  function answer(){const t=queue[at];return t.kind==='order'?picked.map(id=>tokens.find(x=>x.id===id).text).join(' '):draft;}
  function ready(){const t=queue[at];if(t.kind==='match')return t.answer.every((_,i)=>draft?.[i]);if(t.kind==='order')return picked.length===tokens.length;return draft!==undefined&&String(draft).trim()!=='';}
  function home(){
    const available=(catalog||[]).filter(p=>p.level===level),shown=available.filter(p=>topic==='All'||p.topic===topic);
    return `<section class="practice-page"><div class="eyebrow">A little challenge, every day</div><h1>Practice</h1><p>Choose your level. Build confidence one activity at a time.</p><div class="practice-levels" role="group" aria-label="Practice level">${LEVELS.map(l=>`<button class="${l===level?'selected':''}" data-action="prac-level" data-level="${l}" aria-pressed="${l===level}">${l}</button>`).join('')}</div>${error?`<p role="alert">${e(error)}</p><button data-action="prac-retry" class="secondary-button">Try again</button>`:''}${!catalog&&!error?'<p role="status">Loading practice…</p>':''}<div class="practice-filters" role="group" aria-label="Practice topic">${['All',...new Set(available.map(p=>p.topic))].map(t=>`<button class="${topic===t?'selected':''}" data-action="prac-topic" data-topic="${e(t)}" aria-pressed="${topic===t}">${e(t)}</button>`).join('')}</div><p class="reference-note">${shown.length} sets · Your best results stay on this device.</p><div class="practice-catalog">${shown.map(p=>`<button class="card practice-pack" data-action="prac-start" data-id="${p.id}"><span class="practice-cue" aria-hidden="true">${p.cue}</span><span class="micro-label">${e(p.topic)}</span><h2>${e(p.title)}</h2><span>${p.count} activities${Number.isFinite(saved[p.id]?.best)?` · Best ${saved[p.id].best}%`:''}</span><b>Start practice →</b></button>`).join('')}</div><p class="reference-note">Original Parole activities informed by public worksheet topics. Visual symbols include text alternatives. Practice does not certify a proficiency level.</p></section>`;
  }
  function screen(){
    if(!pack)return home();
    if(done){const score=first.filter(Boolean).length,total=first.length;return `<section class="card practice-run"><div class="practice-cue" aria-hidden="true">${missed.length?'🌱':'✨'}</div><h1 data-practice-focus tabindex="-1">${review?'Review complete':'Practice complete'}</h1><p>${review?'You revisited the questions that needed work.':`${score} of ${total} correct on the first check.`}</p><p>Your first-pass result stays separate from hints and review.</p><div class="practice-actions">${missed.length&&!review?'<button class="primary-button" data-action="prac-mistakes">Practise mistakes</button>':''}<button class="secondary-button" data-action="prac-again">Try set again</button><button class="secondary-button" data-action="prac-home">Choose another set</button></div></section>`;}
    const t=queue[at],response=answer(),correct=checked&&gradeTask(t,response);
    let control='';
    if(t.kind==='blank')control=`<label class="practice-label" for="practice-answer">Your answer</label><input id="practice-answer" class="answer-input" type="text" autocomplete="off" spellcheck="false" value="${e(draft||'')}" ${checked?'disabled':''}>`;
    if(t.kind==='choice'||t.kind==='true_false'){
      const options=t.kind==='true_false'?[true,false]:choices;
      control=`<div class="practice-options" role="group" aria-label="Answer choices">${options.map((v,i)=>`<button class="quiz-option ${draft===v?'selected':''}" data-action="prac-choice" data-option="${i}" aria-pressed="${draft===v}" ${checked?'disabled':''}>${e(t.kind==='true_false'?(v?'Vrai · True':'Faux · False'):v)}</button>`).join('')}</div>`;
    }
    if(t.kind==='match')control=`<div class="practice-match">${t.answer.map(([left],i)=>`<label><span lang="fr">${e(left)}</span><select data-prac-match="${i}" ${checked?'disabled':''}><option value="">Choose a match</option>${choices.map(right=>`<option value="${e(right)}" ${draft?.[i]===right?'selected':''}>${e(right)}</option>`).join('')}</select></label>`).join('')}</div>`;
    if(t.kind==='order')control=`<p class="reference-note">Tap words to build the sentence. Tap a selected word to return it.</p><div class="practice-built" aria-label="Your sentence">${picked.length?picked.map(id=>`<button data-action="prac-remove" data-token="${id}" ${checked?'disabled':''}>${e(tokens.find(x=>x.id===id).text)}</button>`).join(''):'Your sentence goes here'}</div><div class="practice-wordbank" aria-label="Available words">${tokens.filter(x=>!picked.includes(x.id)).map(x=>`<button data-action="prac-token" data-token="${x.id}" ${checked?'disabled':''}>${e(x.text)}</button>`).join('')}</div>`;
    let model=t.kind==='match'?t.answer.map(([a,b])=>`${a} → ${b}`).join(' · '):t.kind==='true_false'?(t.answer?'Vrai':'Faux'):t.answer;
    return `<section class="practice-page"><button class="back-link" data-action="prac-home">← All practice sets</button><div class="lesson-meta"><span class="badge">${pack.level} · ${e(pack.title)}</span><span class="badge neutral">${at+1} / ${queue.length}</span></div><progress class="practice-progress" aria-label="Set progress" value="${at}" max="${queue.length}"></progress><article class="card practice-run"><div class="micro-label">${types[t.kind]}${review?' · REVIEW':''}</div>${t.context?`<details class="practice-passage" open><summary>Read the passage</summary><p lang="fr">${e(t.context)}</p></details>`:''}${t.cue?`<div class="practice-cue" role="img" aria-label="${e(t.answer)}">${t.cue}</div>`:''}<h2 data-practice-focus tabindex="-1">${e(t.prompt)}</h2>${control}${hint&&!checked?`<p class="practice-hint">${e(t.hint||'Read carefully and compare the meaning of each part. You can check an attempt, then study the explanation.')}</p>`:''}${checked?`<div class="feedback ${correct?'':'wrong'}" role="status"><b>${correct?'Well done!':'A useful one to review.'}</b><p>Model answer: <span lang="fr">${e(model)}</span></p><p>${e(t.explanation)}</p></div>`:''}<div class="practice-actions">${checked?'<button class="primary-button" data-action="prac-next">Continue →</button>':`<button class="primary-button" id="practice-check" data-action="prac-check" ${ready()?'':'disabled'}>Check answer</button><button class="secondary-button" data-action="prac-hint">${hint?'Hide hint':'Show hint'}</button>`}</div></article></section>`;
  }
  function action(name,el){
    if(name==='level'){request++;level=el.dataset.level;topic='All';pack=undefined;error='';}
    if(name==='topic')topic=el.dataset.topic;
    if(name==='start'){void start(el.dataset.id);return;}
    if(name==='retry'){error='';catalog=undefined;void mount();return;}
    if(name==='home'){request++;pack=undefined;error='';}
    if(name==='choice'&&!checked){const t=queue[at];draft=t.kind==='true_false'?Number(el.dataset.option)===0:choices[Number(el.dataset.option)];}
    if(name==='token'&&!checked&&!picked.includes(Number(el.dataset.token)))picked.push(Number(el.dataset.token));
    if(name==='remove'&&!checked)picked=picked.filter(x=>x!==Number(el.dataset.token));
    if(name==='hint')hint=!hint;
    if(name==='check'&&!checked&&ready()){checked=true;const ok=gradeTask(queue[at],answer());if(!review){first.push(ok);if(!ok)missed.push(queue[at]);}}
    if(name==='next'&&checked){if(at+1<queue.length){at++;prepare();}else{done=true;if(!review){const pct=Math.round(first.filter(Boolean).length/first.length*100);const old=saved[pack.id];saved[pack.id]={best:Math.max(Number(old?.best)||0,pct)};save();}}}
    if(name==='mistakes'){queue=[...missed];review=true;at=0;done=false;prepare();}
    if(name==='again'){queue=pack.tasks;review=false;at=0;first=[];missed=[];done=false;prepare();}
    render();if(['next','check','start','mistakes','again'].includes(name))focus();
  }
  function input(el){if(checked)return;if(el.id==='practice-answer')draft=el.value;else if(el.matches('[data-prac-match]')){draft||={};draft[Number(el.dataset.pracMatch)]=el.value;}const check=document.querySelector('#practice-check');if(check)check.disabled=!ready();}
  const oldPrepare=prepare;prepare=()=>{oldPrepare();if(queue[at].kind==='match')choices=shuffled(queue[at].answer.map(x=>x[1]));};
  return {screen,mount,action,input};
}
