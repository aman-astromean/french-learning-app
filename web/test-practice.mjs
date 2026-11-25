// Run after exporting practice JSON: node web/test-practice.mjs
import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createPractice,gradeTask} from './practice.js';
const read=name=>JSON.parse(fs.readFileSync(new URL(`./data/practice/${name}.json`,import.meta.url)));
for(const level of ['a0','a1','a2','b1','b2','c1','c2'])for(const pack of Object.values(read(level)))for(const t of pack.tasks){
  const answer=t.kind==='match'?Object.fromEntries(t.answer.map(([,r],i)=>[i,r])):t.answer;
  assert(gradeTask(t,answer),t.id);
  assert(!gradeTask(t,t.kind==='true_false'?!answer:'incorrect'),t.id);
}
let html='',stored;
globalThis.document={querySelector:()=>null};
globalThis.localStorage={getItem:()=>null,setItem:(_,value)=>{stored=JSON.parse(value);}};
globalThis.fetch=async url=>({ok:true,json:async()=>read(url.split('/').at(-1).replace('.json',''))});
const e=s=>String(s??'').replaceAll('&','&amp;').replaceAll('"','&quot;').replaceAll('<','&lt;');
const practice=createPractice(e,()=>{html=practice.screen();});
await practice.mount();
assert.match(html,/Practice/);
practice.action('start',{dataset:{id:'foundation-A0'}});
await new Promise(r=>setTimeout(r,0));
const pack=read('a0')['foundation-A0'];
for(const task of pack.tasks){
  if(task.kind==='choice'){
    const options=[...html.matchAll(/data-option="(\d+)"[^>]*>(.*?)<\/button>/g)];
    const option=options.find(([,_,text])=>text===e(task.answer));assert(option);
    practice.action('choice',{dataset:{option:option[1]}});
  }else if(task.kind==='blank')practice.input({id:'practice-answer',value:task.answer});
  else if(task.kind==='true_false')practice.action('choice',{dataset:{option:String(task.answer?0:1)}});
  else if(task.kind==='match')task.answer.forEach(([,right],i)=>practice.input({id:'',matches:()=>true,dataset:{pracMatch:String(i)},value:right}));
  practice.action('check',{});assert.match(html,/Well done!/);
  practice.action('check',{}); // Repeated check must not inflate the score.
  practice.action('next',{});
}
assert.match(html,new RegExp(`${pack.tasks.length} of ${pack.tasks.length} correct`));
assert.equal(stored[pack.id].best,100);
practice.action('again',{});assert.match(html,/1 \/ /);
console.log('Practice grading, complete mixed-type session, duplicate-check protection, persistence and restart passed.');
