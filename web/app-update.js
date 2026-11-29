let checking=false;
export async function checkAppUpdate(){
  const loaded=document.querySelector('meta[name="app-version"]')?.content;
  if(!loaded||checking)return;
  checking=true;
  try{
    const r=await fetch('./version.json?check='+Date.now(),{cache:'no-store'});
    if(!r.ok)return;
    const {version}=await r.json();
    if(version&&version!==loaded&&!document.querySelector('#app-update')){
      const bar=document.createElement('aside');bar.id='app-update';bar.setAttribute('role','status');
      bar.style.cssText='position:fixed;top:10px;left:50%;transform:translateX(-50%);z-index:100;background:#291d40;color:white;padding:12px 16px;border-radius:14px;max-width:95vw;box-shadow:0 8px 24px #0003';
      const text=document.createElement('span');text.textContent='A new app version is available. ';
      const button=document.createElement('button');button.textContent='Refresh app';button.style.cssText='min-height:44px;border:0;border-radius:9px;padding:0 12px;cursor:pointer';
      button.onclick=()=>location.reload();
      bar.append(text,button);document.body.append(bar);
    }
  }catch{}finally{checking=false;}
}
