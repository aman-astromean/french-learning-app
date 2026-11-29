// Search is accent-insensitive; duplicate detection deliberately is not.
export function uniqueFlashcards(cards) {
  const normalize=text=>String(text??'').normalize('NFC').replace(/[\u200b-\u200d\ufeff]/g,'').replace(/[’ʼ‘]/g,"'").replace(/\s+/g,' ').trim().toLocaleLowerCase('fr');
  const seen=new Set();
  return [...cards].sort((a,b)=>a.id-b.id).filter(card=>{
    const key=JSON.stringify([normalize(card.front),normalize(card.back),card.context_fr??'',card.context_en??'']);
    if(seen.has(key))return false;
    seen.add(key);
    return true;
  });
}
