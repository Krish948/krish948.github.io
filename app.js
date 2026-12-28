(() => {
  'use strict';
  const $ = (q, root=document) => root.querySelector(q), $$=(q, root=document)=>Array.from(root.querySelectorAll(q));
  const data=window.PORTFOLIO, root=document.body.dataset.root||'', reduced=matchMedia('(prefers-reduced-motion: reduce)');
  const norm=window.PortfolioLogic.norm;
  const byId=id=>document.getElementById(id);
  let toastTimer;
  function toast(message){const t=byId('toast');if(!t)return;t.textContent=message;t.classList.add('show');clearTimeout(toastTimer);toastTimer=setTimeout(()=>t.classList.remove('show'),2800)}
  function theme(){return document.documentElement.dataset.theme==='light'?'light':'dark'}
  function updateTheme(){const t=theme();$$('.theme-toggle').forEach(b=>{b.textContent=t==='light'?'☾':'☼';b.setAttribute('aria-label',t==='light'?'Toggle dark mode':'Toggle light mode');b.title=t==='light'?'Switch to dark mode':'Switch to light mode'});const meta=$('meta[name="theme-color"]');if(meta)meta.content=t==='light'?'#f5f6ed':'#0b100d'}
  function setTheme(t,remember=true){document.documentElement.dataset.theme=t;try{if(remember)localStorage.setItem('kg-theme',t)}catch{}updateTheme()}
  function toggleTheme(){setTheme(theme()==='light'?'dark':'light');toast('Appearance: '+theme())}
  updateTheme();$$('.theme-toggle').forEach(b=>b.addEventListener('click',toggleTheme));
  byId('reset-preferences')?.addEventListener('click',()=>{try{localStorage.removeItem('kg-theme')}catch{}setTheme('dark',false);toast('Theme preference reset.')});
  // Reveal only after IntersectionObserver is ready. Without motion or JS the content is visible.
  const reveals=$$('.reveal');
  if('IntersectionObserver' in window&&!reduced.matches){const observer=new IntersectionObserver(entries=>{for(const x of entries)if(x.isIntersecting){x.target.classList.remove('pending');observer.unobserve(x.target)}},{threshold:0.055});reveals.forEach(el=>{if(el.getBoundingClientRect().top>innerHeight*.94){el.classList.add('pending');observer.observe(el)}});reduced.addEventListener('change',e=>{if(e.matches){observer.disconnect();reveals.forEach(el=>el.classList.remove('pending'))}})}
  const nav=$('#main-nav'), menu=$('.menu-toggle');
  function setMenu(open){if(!nav||!menu)return;nav.classList.toggle('open',open);menu.setAttribute('aria-expanded',String(open));menu.setAttribute('aria-label',open?'Close navigation':'Open navigation');menu.textContent=open?'×':'☰'}
  menu?.addEventListener('click',()=>setMenu(menu.getAttribute('aria-expanded')!=='true'));
  $$('.nav a').forEach(a=>a.addEventListener('click',()=>setMenu(false)));
  addEventListener('pointerdown',e=>{if(!$('.header')?.contains(e.target))setMenu(false)});
  addEventListener('keydown',e=>{if(e.key==='Escape')setMenu(false)});
  addEventListener('resize',()=>{if(innerWidth>920)setMenu(false)});
  const progress=$('.progress'),links=$$('.nav a'), sections=document.body.dataset.page==='home'?links.map(a=>({a,el:$(a.getAttribute('href'))})).filter(x=>x.el):[];
  let pending=false;
  function updateScroll(){const max=document.documentElement.scrollHeight-innerHeight;if(progress)progress.style.width=(max>0?Math.min(100,Math.max(0,scrollY/max*100)):0)+'%';let active=null;for(const x of sections)if(x.el.getBoundingClientRect().top<145)active=x.a;if(max>0&&scrollY>=max-8)active=sections.at(-1)?.a||active;for(const x of sections){if(x.a===active)x.a.setAttribute('aria-current','location');else x.a.removeAttribute('aria-current')}pending=false}
  function requestUpdate(){if(!pending){pending=true;requestAnimationFrame(updateScroll)}}
  addEventListener('scroll',requestUpdate,{passive:true});addEventListener('resize',requestUpdate);updateScroll();
  const art=$('.hero-art'),orb=$('.orbcard');
  if(art&&orb){if(!reduced.matches&&matchMedia('(pointer:fine)').matches){art.addEventListener('pointermove',e=>{const r=art.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;orb.style.setProperty('--rx',(-y*12)+'deg');orb.style.setProperty('--ry',(x*12)+'deg')},{passive:true});art.addEventListener('pointerleave',()=>{orb.style.removeProperty('--rx');orb.style.removeProperty('--ry')})}if('IntersectionObserver' in window)new IntersectionObserver(es=>orb.classList.toggle('paused',!es[0].isIntersecting)).observe(art)}
  // Project filtering, including search and category intersections.
  const cards=$$('.project[data-category]'), search=byId('project-search'), filterBtns=$$('[data-filter]');let selected='All';
  function filterProjects(){if(!cards.length)return;let shown=0;for(const c of cards){const matches=window.PortfolioLogic.matchesProject(c.dataset.category,c.dataset.search,selected,search?.value);c.hidden=!matches;if(matches){c.classList.remove('pending');shown++}}byId('project-count').textContent=shown+' '+(shown===1?'project':'projects');byId('empty-projects').hidden=shown!==0;requestUpdate()}
  filterBtns.forEach(b=>b.addEventListener('click',()=>{selected=b.dataset.filter;filterBtns.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));filterProjects()}));search?.addEventListener('input',filterProjects);
  byId('reset-search')?.addEventListener('click',()=>{selected='All';if(search)search.value='';filterBtns.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.filter==='All')));filterProjects();search?.focus()});
  async function copyText(value){try{if(navigator.clipboard?.writeText){await navigator.clipboard.writeText(value);return true}}catch{}try{const area=document.createElement('textarea');area.value=value;area.style.cssText='position:fixed;left:-9999px;top:0';document.body.appendChild(area);area.select();const ok=document.execCommand('copy');area.remove();return ok}catch{return false}}
  $$('[data-copy]').forEach(b=>b.addEventListener('click',async()=>{const old=document.activeElement;const ok=await copyText(b.dataset.copy);old?.focus();toast(ok?'Email copied.':'Copy unavailable: '+b.dataset.copy)}));
  $$('[data-share]').forEach(b=>b.addEventListener('click',async()=>{if(navigator.share){try{await navigator.share({title:'Krish Gupta — Portfolio',url:data.base});return}catch(e){if(e.name==='AbortError')return}}const ok=await copyText(data.base);toast(ok?'Portfolio link copied.':'Share: '+data.base)}));
  byId('print-profile')?.addEventListener('click',()=>print());
  // Dialogs: native focus trapping and Escape; return focus to opener.
  let opener=null;
  const dialogs=$$('dialog');
  function closeDialog(d){if(!d)return;if(d.open&&typeof d.close==='function')d.close();else d.removeAttribute('open')}
  function openDialog(id){const d=byId(id);if(!d)return;let last=document.activeElement;dialogs.filter(x=>x.open&&x!==d).forEach(closeDialog);opener=last instanceof HTMLElement?last:null;if(id==='palette'){byId('command-query').value='';renderCommands('')}if(!d.open){if(typeof d.showModal==='function')d.showModal();else d.setAttribute('open','')}const input=$('input',d);(input||$('[data-close]',d))?.focus()}
  $$('[data-open]').forEach(b=>b.addEventListener('click',()=>openDialog(b.dataset.open)));
  dialogs.forEach(d=>{d.addEventListener('click',e=>{if(e.target===d){const r=d.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)closeDialog(d)}});$('[data-close]',d)?.addEventListener('click',()=>closeDialog(d));d.addEventListener('close',()=>{if(!dialogs.some(x=>x.open)){opener?.focus();opener=null}})});
  addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();openDialog('palette')}});
  const commands=[{label:'Home',type:'Page',href:'index.html#home'},{label:'About Krish',type:'Section',href:'index.html#about'},{label:'All projects',type:'Section',href:'index.html#work'},{label:'Experience and leadership',type:'Section',href:'index.html#experience'},{label:'Technical skills',type:'Section',href:'index.html#skills'},{label:'Awards and certifications',type:'Section',href:'index.html#achievements'},{label:'Technical notes',type:'Section',href:'index.html#notes'},{label:'Contact',type:'Section',href:'index.html#contact'},{label:'Recruiter view',type:'Page',href:'recruiter.html'},{label:'View résumé PDF',type:'PDF',href:data.resume},{label:'Ask Krish assistant',type:'Tool',action:()=>openDialog('assistant')},{label:'Developer terminal',type:'Tool',action:()=>openDialog('terminal')},{label:'Toggle theme / appearance',type:'Tool',action:()=>{toggleTheme();closeDialog(byId('palette'))}},...data.projects.map(p=>({label:p.name,type:p.category,href:'projects/'+p.id+'.html'}))];
  function renderCommands(value){const list=byId('command-results'),results=window.PortfolioLogic.matchingCommands(commands,value);list.replaceChildren();if(!results.length){const p=document.createElement('p');p.textContent='No matching commands.';list.append(p);return}for(const c of results){const el=document.createElement(c.href?'a':'button');if(c.href)el.href=root+c.href;else {el.type='button';el.addEventListener('click',c.action)}const span=document.createElement('span');span.textContent=c.label;const category=document.createElement('small');category.textContent=c.type;el.append(span,category);list.append(el)}}
  byId('command-query')?.addEventListener('input',e=>renderCommands(e.target.value));byId('command-query')?.addEventListener('keydown',e=>{if(e.key==='ArrowDown'){e.preventDefault();$('#command-results a,#command-results button')?.focus()}if(e.key==='Enter'){e.preventDefault();$('#command-results a,#command-results button')?.click()}});
  byId('command-results')?.addEventListener('keydown',e=>{if(e.key==='ArrowDown'||e.key==='ArrowUp'){const options=$$('a,button',e.currentTarget),idx=options.indexOf(document.activeElement);if(idx>=0){e.preventDefault();if(e.key==='ArrowUp'&&idx===0)byId('command-query').focus();else options[(idx+(e.key==='ArrowDown'?1:-1)+options.length)%options.length]?.focus()}}});
  renderCommands('');
  // Local factual matching, not a remote language model. Never generate claims.
  const answer=q=>window.PortfolioLogic.answer(data,q);
  const log=byId('assistant-log');
  function bubble(text,kind){const b=document.createElement('div');b.className='bubble '+(kind||'');b.textContent=text;log.append(b)}
  function ask(q){q=String(q||'').trim().slice(0,240);if(!q)return;bubble(q,'user');bubble(answer(q));log.scrollTop=log.scrollHeight}
  byId('assistant-form')?.addEventListener('submit',e=>{e.preventDefault();const field=byId('assistant-query');ask(field.value);field.value='';field.focus()});
  $$('[data-question]').forEach(b=>b.addEventListener('click',()=>{ask(b.dataset.question);byId('assistant-query')?.focus()}));
  const termlog=byId('terminal-log');
  const termHelp='Commands: whoami, projects, skills, achievements, experience, contact, resume, theme, clear, help';
  function termLine(s){const div=document.createElement('div');div.textContent=s;termlog.append(div);termlog.scrollTop=termlog.scrollHeight}
  byId('terminal-form')?.addEventListener('submit',e=>{e.preventDefault();const field=byId('terminal-query'),line=field.value.trim().toLowerCase();field.value='';if(!line)return;if(line==='clear'){termlog.replaceChildren();return}termLine('krish@portfolio:~$ '+line);switch(line){case 'help':termLine(termHelp);break;case 'whoami':termLine(answer('who is Krish'));break;case 'projects':termLine(data.projects.map(p=>p.name+' — '+p.category).join('\n'));break;case 'skills':termLine(answer('skills'));break;case 'achievements':termLine(answer('achievements'));break;case 'experience':termLine(answer('experience'));break;case 'contact':termLine(answer('contact'));break;case 'resume':{termLine('Open or download the verified résumé:');const a=document.createElement('a');a.href=root+data.resume;a.download='Krish_Gupta_Resume.pdf';a.textContent='Download Krish_Gupta_Resume.pdf ↓';termlog.append(a);break}case 'theme':toggleTheme();termLine('Appearance: '+theme());break;default:termLine('Unknown command. Type help for available commands.')}field.focus()});
})();
