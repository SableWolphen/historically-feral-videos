// Helper for the reel maker in Meta Business Suite (Facebook Page + Instagram at once).
// Run it with the browser's javascript tool on the reels_composer page. A page reload wipes it.
// First set window.D = one or more entries copied from posting/ig-fb-posts.json, e.g. window.D={"54":{...}}
// Then: await K.a('54')  -> checks both accounts are picked, fills the caption, puts the file box on the page
//       (find "hf video file" and upload the video to it)
//       await K.b('54')  -> waits for 100%, opens Schedule, fills the poll, picks the day, focuses the time
//       type the entry's "keys" twice, e.g. 1200P1200P (once if fbonly): first Facebook's time, then Instagram's
//       await K.c('54')  -> reads everything back, stops if anything differs, presses Schedule, waits for "Reel scheduled"
const S=ms=>new Promise(r=>setTimeout(r,ms));const clean=t=>(t||'').replace(/\u200b/g,'').replace(/\s+/g,' ').trim();
const B=t=>[...document.querySelectorAll('[role=button],button,a')].filter(e=>e.offsetParent&&clean(e.innerText)===t).pop();
const until=async(f,n=60,w='')=>{for(let i=0;i<n;i++){const v=f();if(v)return v;await S(500)}throw new Error('timeout '+w)};
const ins=(e,t)=>{e.focus();document.execCommand('insertText',false,t)};
const J=()=>document.querySelectorAll('input[placeholder="mm/dd/yyyy"]');const SP=()=>[...document.querySelectorAll('[role=spinbutton]')];
const rd=()=>[...J()].map(x=>clean(x.value)).join('&')+'|'+SP().map(x=>x.value||x.innerText||x.getAttribute('aria-valuetext')||x.getAttribute('aria-valuenow')).join('|')+'|'+[...document.querySelectorAll('input[placeholder="Write a prompt"],input[placeholder="Add an option"]')].map(x=>x.value).join('|');
const oc=HTMLInputElement.prototype.click;HTMLInputElement.prototype.click=function(){if(this.type==='file'){this.id='hfile';this.setAttribute('aria-label','hf video file');document.body.prepend(this);return}return oc.call(this)};
window.kk=-1;document.addEventListener('keyup',ev=>{if(!ev.isTrusted||kk<0)return;kk++;const g=Math.floor(kk/5)*3,r=kk%5,s=SP();if(r===2)s[g+1].focus();if(r===4)s[g+2].focus();if(r===0&&s[g])s[g].focus()});
window.K={rd,
a:async n=>{const d=D[n],want=d.fbonly?'Historically Feral':'Historically Feral and historically_feral';kk=-1;const c=await until(()=>document.querySelector('[role=combobox]'),60,'form');await S(500);
 if(d.fbonly){c.click();await S(1200);const o=[...document.querySelectorAll('[role=option]')].find(e=>clean(e.innerText)==='historically_feral');if(o&&o.getAttribute('aria-selected')==='true')o.click();await S(700);document.activeElement.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',keyCode:27,bubbles:true}));await S(500)}
 const w=clean(document.querySelector('[role=combobox]').innerText);if(w!==want)throw new Error('page is '+w);
 const e=document.querySelector('[contenteditable=true]');if(clean(e.innerText))throw new Error('caption not empty');e.focus();await S(300);const t=new DataTransfer();t.setData('text/plain',d.cap+' ');e.dispatchEvent(new ClipboardEvent('paste',{clipboardData:t,bubbles:true,cancelable:true}));await S(900);document.activeElement.blur();
 if(clean(e.innerText)!==clean(d.cap))throw new Error('caption '+e.innerText);B('Add video').click();await S(1200);return document.querySelectorAll('#hfile').length+' '+d.file},
b:async n=>{const d=D[n];await S(500);document.querySelectorAll('#hfile').forEach(e=>e.remove());await until(()=>document.body.innerText.includes(d.file.slice(0,9)),20,'file name');await until(()=>document.body.innerText.includes('100%'),80,'upload stuck at 0%');await S(1000);
 if(clean(document.querySelector('[contenteditable=true]').innerText)!==clean(d.cap))throw new Error('caption changed');
 B('Next').click();await S(4000);B('Next').click();(await until(()=>B('Schedule'),60,'schedule')).click();await S(1500);
 const sw=[...document.querySelectorAll('[role=switch],input')].find(e=>/Add a poll/.test(e.getAttribute('aria-label')||''));if(!sw)throw new Error('no poll switch');sw.click();
 ins(await until(()=>document.querySelector('input[placeholder="Write a prompt"]'),60,'poll'),d.q);await S(300);const op=document.querySelectorAll('input[placeholder="Add an option"]');ins(op[0],d.a);await S(300);ins(op[1],d.b);await S(300);
 for(let i=0;i<J().length;i++){const x=J()[i];x.focus();x.click();await S(1300);const f=()=>[...document.querySelectorAll('[role=button]')].find(e=>(e.getAttribute('aria-label')||'').endsWith(', '+d.day));if(!f()){[...document.querySelectorAll('[role=button]')].find(e=>/next month/i.test(e.getAttribute('aria-label')||clean(e.innerText))).click();await S(1000)}if(!f()||f().getAttribute('aria-disabled')==='true')throw new Error('day not allowed yet');f().click();await S(800)}
 kk=0;SP()[0].focus();return rd()},
c:async n=>{const d=D[n];await S(900);kk=-1;const p=d.short.split('|'),nn=J().length;const want=Array(nn).fill(p[0]).join('&')+'|'+Array(nn).fill(p.slice(1).join('|')).join('|')+'|'+[d.q,d.a,d.b].join('|');const r=rd();if(r!==want)throw new Error('GOT '+r+' WANT '+want);B('Schedule').click();await until(()=>/Reels? scheduled|is scheduled/.test(document.body.innerText),70,'no confirmation');return 'SCHEDULED '+n+' '+r}};
Object.keys(D).join()
