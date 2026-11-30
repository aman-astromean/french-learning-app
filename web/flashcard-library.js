// Keep different meanings, contexts and explicit pronunciation variants.
// A plain card and the same meaning with an IPA prefix are one learning item.
export function uniqueFlashcards(cards) {
  const normalize=text=>String(text??'').normalize('NFC').replace(/[\u200b-\u200d\ufeff]/g,'').replace(/[’ʼ‘]/g,"'").replace(/\s+/g,' ').trim().toLocaleLowerCase('fr');
  const groups=new Map(),out=[];
  for(const card of [...cards].sort((a,b)=>a.id-b.id)){
    const back=normalize(card.back);
    const parts=back.match(/^(\/[^/]+\/(?:,\s*\/[^/]+\/)*)\s*·\s*(.*)$/);
    const ipa=parts?.[1]||'',meaning=parts?.[2]??back;
    const key=JSON.stringify([normalize(card.front),meaning,card.context_fr??'',card.context_en??'']);
    const group=groups.get(key)||[];
    const existing=group.find(x=>!ipa||!x.ipa||x.ipa===ipa);
    if(existing){
      if(ipa&&!existing.ipa){out[existing.index]={...out[existing.index],back:card.back};existing.ipa=ipa;}
      continue;
    }
    group.push({index:out.length,ipa});groups.set(key,group);out.push(card);
  }
  return out;
}
