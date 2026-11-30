import assert from 'node:assert/strict';
import {uniqueFlashcards} from './flashcard-library.js';
import {playPronunciation,stopPronunciation} from './pronunciation.js';
const pairs=[
 {id:1,front:'à condition de',back:'provided one does'},
 {id:2,front:'à condition de',back:'provided one does'},
 {id:3,front:'à condition que',back:'provided that'},
 {id:4,front:'à condition que',back:'provided that'},
 {id:5,front:'avocat',back:'lawyer'},
 {id:6,front:'avocat',back:'avocado'},
 {id:7,front:'ou',back:'or'},
 {id:8,front:'où',back:'where'}
];
assert.equal(uniqueFlashcards(pairs).length,6);
const friend=uniqueFlashcards([{id:1,front:'ami',back:'friend'},{id:2,front:'ami',back:'/ami/ · friend'}]);
assert.equal(friend.length,1);
assert.equal(friend[0].back,'/ami/ · friend');
assert.equal(uniqueFlashcards([{id:1,front:'mot',back:'/mo/ · word'},{id:2,front:'mot',back:'/mɔ/ · word'}]).length,2);
const status={};let deviceCalls=0,indexReads=0,plays=[];
globalThis.document={querySelector:()=>status};
globalThis.window={speechSynthesis:{speak(){deviceCalls++;throw Error('Device speech must not be used');}}};
globalThis.fetch=async()=>({ok:true,json:async()=>{
 indexReads++;return {voice:'ff_siwis',clips:indexReads===1?{bonjour:'111111111111111111111111.mp3'}:{bonjour:'111111111111111111111111.mp3',cheval:'222222222222222222222222.mp3'}};
}});
globalThis.Audio=class{
 constructor(src){this.src=src;}
 async play(){plays.push([this.src,this.playbackRate,this.preservesPitch]);}
 pause(){}
};
const button=text=>({dataset:{speech:text,rate:'slow'},setAttribute(k,v){this[k]=v;}});
const greeting=button('bonjour');
await playPronunciation(greeting);
assert.deepEqual(plays[0],['./audio/111111111111111111111111.mp3',.75,true]);
await playPronunciation(greeting);
assert.equal(greeting['aria-pressed'],'false');
await playPronunciation(button('cheval'));
assert.equal(indexReads,2); // Newly published clips must become visible in an open app.
assert.equal(plays.length,2);
await playPronunciation(button('unavailable sentence'));
assert.equal(plays.length,2);
assert.match(status.textContent,/not available yet/);
assert.equal(deviceCalls,0);
stopPronunciation();
assert.equal(status.textContent,'');
console.log('Duplicate phrases, distinct meanings, neural playback, stop, index refresh and missing-audio behaviour passed.');
