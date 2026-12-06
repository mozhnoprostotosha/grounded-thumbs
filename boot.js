window.sl=ms=>new Promise(r=>setTimeout(r,ms));
window.setBox=(sel,text)=>{const b=document.querySelector(sel+' #textbox');b.focus();document.execCommand('selectAll',false,null);document.execCommand('insertText',false,text);return b.innerText.length};
window.okPl=()=>{const b=[...document.querySelectorAll('ytcp-playlist-dialog ytcp-button, ytcp-playlist-dialog button')].find(x=>/^(ОК|OK|Готово|Done)$/.test(x.innerText.trim())); b.click(); return !!b};
window.openDraft=async(n)=>{let row;for(let i=0;i<10;i++){row=[...document.querySelectorAll('ytcp-video-row')].find(r=>(r.querySelector('#video-title')||{}).innerText?.startsWith(n+' ')); if(row)break; await sl(1000);} if(!row) return false; [...row.querySelectorAll('ytcp-button')].find(b=>b.innerText.includes('черновик')).click(); for(let i=0;i<10;i++){await sl(1000); if(document.querySelector('ytcp-social-suggestions-textbox#title-textarea')) {await sl(1500);return true}} return false};
window.fillVideo=async(o)=>{
 const res={};
 res.t=setBox('ytcp-social-suggestions-textbox#title-textarea',o.title);
 res.d=setBox('ytcp-social-suggestions-textbox#description-textarea',o.desc);
 const r=await fetch('https://raw.githubusercontent.com/mozhnoprostotosha/grounded-thumbs/main/v6-'+o.n+'.jpg?'+Date.now()); const b=await r.blob();
 const inp=document.querySelector('ytcp-thumbnails-compact-editor-uploader input[type=file], input[type=file][accept*=image]'); const dt=new DataTransfer(); dt.items.add(new File([b],'thumb.jpg',{type:'image/jpeg'})); inp.files=dt.files; inp.dispatchEvent(new Event('change',{bubbles:true})); res.th=b.size;
 await sl(2500);
 document.querySelector('tp-yt-paper-radio-button[name=VIDEO_MADE_FOR_KIDS_NOT_MFK]').click();
 document.querySelector('ytcp-video-metadata-playlists ytcp-dropdown-trigger').click(); await sl(1200);
 const l=[...document.querySelectorAll('#items label, ytcp-playlist-dialog label')].find(x=>x.innerText.trim()===o.pl); l.click(); await sl(600); okPl(); await sl(800);
 const more=[...document.querySelectorAll('ytcp-button')].find(x=>/Показать ещё|Show more|Развернуть/.test(x.innerText)); if(more){more.click(); await sl(800);}
 const ti=document.querySelector('ytcp-form-input-container#tags-container input#text-input'); ti.scrollIntoView(); ti.focus(); document.execCommand('insertText',false,o.tags); ti.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',keyCode:13,bubbles:true})); await sl(500);
 res.tags=document.querySelectorAll('ytcp-form-input-container#tags-container ytcp-chip').length;
 return res;};
window.nxt=async()=>{document.querySelector('#next-button').click(); await sl(1200)};
window.setTime=async(t)=>{const dp=document.querySelector('ytcp-datetime-picker'); const ti=dp.querySelector('#time-of-day-container input'); ti.click(); await sl(700); const it=[...document.querySelectorAll('tp-yt-paper-item, [role=option]')].find(x=>x.innerText.trim()===t); if(!it) return 'noitem'; it.click(); await sl(600); return ti.value};
window.schedule=async(dateStr)=>{
 await nxt(); await nxt(); await nxt(); await sl(800);
 document.querySelector('#second-container-expand-button').click(); await sl(1000);
 const dp=document.querySelector('ytcp-datetime-picker'); dp.querySelector('#datepicker-trigger, ytcp-text-dropdown-trigger').click(); await sl(800);
 const di=document.querySelector('ytcp-date-picker input, tp-yt-paper-dialog input'); di.focus(); document.execCommand('selectAll',false,null); document.execCommand('insertText',false,dateStr); di.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',keyCode:13,bubbles:true})); await sl(800);
 const r=await setTime('14:00'); return [...dp.querySelectorAll('input')].map(i=>i.value).join(' | ')+' // '+r;};
window.finish=async()=>{document.querySelector('#done-button').click(); await sl(6000); const t=[...document.querySelectorAll('tp-yt-paper-dialog')].map(x=>x.innerText).find(x=>x.includes('запланирована')); const c=[...document.querySelectorAll('ytcp-button')].find(b=>b.innerText.trim()==='Закрыть'&&b.offsetParent); c&&c.click(); await sl(1500); return t?t.split('\n').filter(x=>x.trim()).slice(0,2).join(' '):'NOT SCHEDULED'};
window.run=async(n,dateStr)=>{ if(!window.META){window.META=await (await fetch('https://raw.githubusercontent.com/mozhnoprostotosha/grounded-thumbs/main/meta.json?'+Date.now())).json();}
 const ok=await openDraft(n); if(!ok) return n+': no draft';
 const a=await fillVideo(META[n]); const b=await schedule(dateStr); const c=await finish(); return n+' '+JSON.stringify(a)+' '+b+' => '+c;};
window.LOG=[]; window.batch=async(items)=>{for(const [n,d] of items){try{LOG.push(await run(n,d))}catch(e){LOG.push(n+' ERR '+e.message); break}} LOG.push('END')};
'boot ok'
