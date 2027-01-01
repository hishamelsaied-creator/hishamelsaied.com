'use strict';
const $=i=>document.getElementById(i),ar=n=>String(n),DAY=864e5;
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const btn=(x,f,c)=>{const b=el('button',c,x);b.onclick=f;return b};
const shuf=a=>[...a].sort(()=>Math.random()-.5);
const day0=()=>{const d=new Date();d.setHours(0,0,0,0);return d.getTime()};
// ===== Saved on this phone only. Shared with the Arabic version: same key, same ids =====
let G={v:1,done:{},mute:false,days:{},told:0};
try{const o=JSON.parse(localStorage.getItem('rihla-1'));if(o&&o.v===1)G={...G,...o}}catch(e){}
const save=()=>{try{localStorage.setItem('rihla-1',JSON.stringify(G))}catch(e){}};
const GAPS=[1,3,7,21,45,90,180];
const item=id=>id.startsWith('s:')?STORIES[id.slice(2)]:LESSONS[id];
const isS=id=>id.startsWith('s:');
const due=()=>PATH.filter(id=>G.done[id]&&G.done[id].due<=day0());
const lessonsDone=()=>PATH.filter(id=>!isS(id)&&G.done[id]).length;
const solid=()=>PATH.filter(id=>!isS(id)&&G.done[id]&&G.done[id].lv>=3).length;
const RANK=['student','teaching assistant','lecturer','associate professor','professor'];
function rank(){const n=lessonsDone();return n>=12&&solid()>=12?4:Math.min(3,Math.floor(n/3))}
// ===== Sound effects =====
let AC=null;
const ac=()=>{try{AC=AC||new(window.AudioContext||window.webkitAudioContext)();if(AC.state==='suspended')AC.resume()}catch(e){}return AC};
function tone(f,t,d,v=.12){const c=ac();if(!c||G.mute)return;const o=c.createOscillator(),g=c.createGain();o.frequency.value=f;o.type='triangle';g.gain.setValueAtTime(v,c.currentTime+t);g.gain.exponentialRampToValueAtTime(.001,c.currentTime+t+d);o.connect(g).connect(c.destination);o.start(c.currentTime+t);o.stop(c.currentTime+t+d)}
const good=()=>{tone(523,0,.18);tone(784,.11,.3)},oops=()=>{tone(330,0,.2);tone(262,.13,.3)};
function claps(){const c=ac();if(!c||G.mute)return;const n=c.sampleRate*.03|0,b=c.createBuffer(1,n,c.sampleRate),d=b.getChannelData(0);for(let i=0;i<n;i++)d[i]=(Math.random()*2-1)*(1-i/n)**2;for(let i=0;i<90;i++){const t=Math.random()*2.3,s=c.createBufferSource(),g=c.createGain(),f=c.createBiquadFilter();s.buffer=b;f.type='bandpass';f.frequency.value=900+Math.random()*1300;g.gain.value=.5*(1-t/2.7);s.connect(f).connect(g).connect(c.destination);s.start(c.currentTime+t)}}
const sndL=()=>{$('snd').textContent=G.mute?'Sound off':'Sound on'};
$('snd').onclick=()=>{G.mute=!G.mute;save();sndL();good()};sndL();
// ===== Screen =====
$('aud').innerHTML='<b></b>'.repeat(11);
let clean=null;
function show(body,acts,{q,clap}={}){if(clean){clean();clean=null}const n=el('div');n.id='box';const a=el('div');a.id='act';a.append(...acts);n.append(...body,a);$('box').replaceWith(n);document.querySelectorAll('#aud b').forEach((b,i)=>b.classList.toggle('q',!!q&&i===7));const s=$('stage');s.classList.remove('clap');if(clap){void s.offsetWidth;s.classList.add('clap');claps()}scrollTo(0,0)}
const say=x=>el('div','say big','“'+x+'”');
$('home').onclick=()=>home();
// ===== Map =====
const nextId=()=>PATH.find(id=>!G.done[id]);
function home(){const d=due(),nx=nextId(),r=rank(),n=lessonsDone(),b=[];
 b.push(el('h1','',n||Object.keys(G.done).length?'Welcome back, Hisham.':'You’re on stage. The room has questions.'));
 if(!Object.keys(G.done).length)b.push(el('p','','Someone asks. You learn the answer, then say it out loud in your own words.'));
 const bar=el('div','rank'),u=el('u');u.style.width=Math.max(4,r<3?(n%3)/3*100:n>=12?solid()/12*100:(n-9)/3*100)+'%';bar.append(u);
 b.push(bar,el('p','soft',r===4?'You made it. Every lesson explained, and every one stuck.':n>=12?`All 12 explained. Now make them stick in review: ${ar(solid())} of 12.`:r===3?'For professor, explain all 12 and keep each one through its one-week review.':`${ar(3-n%3)} more ${3-n%3===1?'lesson':'lessons'} and you move up to ${RANK[r+1]}.`));
 const acts=[];if(d.length)acts.push(btn(`Review what you learned (${ar(d.length)})`,()=>review(d)));
 if(nx)acts.push(btn((isS(nx)?'Go on stage: ':'Next lesson: ')+item(nx).n,()=>open(nx),d.length?'b':''));
 if(!acts.length)b.push(el('p','','Nothing due today. Pick one below and say it better.'));const go=el('div');go.id='act';go.style.marginTop='0';go.append(...acts);b.push(go);
 const fl=el('div','fl');let last=-1;PATH.forEach(id=>{const x=item(id);if(!isS(id)&&x.f!==last){last=x.f;fl.append(el('h2','',FLOORS[last]))}
  const t=btn('',()=>open(id),'st'+(id===nx?' nx':''));t.append(el('b','',(isS(id)?'On stage: ':'')+x.n));const k=G.done[id];t.append(el('span','',k?(k.lv>=3?'Solid':'Explained'):id===nx?'Next':''));fl.append(t)});b.push(fl);
 show(b,[btn('Test the mic',micTest,'b'),btn('Copy my progress',copy,'b')])}
async function copy(e){const t='On Stage | '+RANK[rank()]+' | lessons '+lessonsDone()+'/12 | solid '+solid()+' | recordings '+G.told+' | days played '+Object.keys(G.days).length+'\n'+PATH.filter(i=>G.done[i]).map(i=>i+':'+G.done[i].lv).join(' ');try{await navigator.clipboard.writeText(t);e.target.textContent='Copied. Paste it into Claude'}catch(x){e.target.textContent='Copy didn’t work'}}
// ===== Lessons and stories =====
function open(id){ac();G.days[day0()]=1;save();const x=item(id);
 show([el('span','tag','Imagined person'),el('p','',x.who+':'),say(x.say),el('p','soft',isS(id)?'The whole room is looking at you. You need a story.':'Could you answer that? Let’s understand it first.')],[btn(isS(id)?'Give me the story':'Let’s go',()=>isS(id)?beat(id,0):toy(id))],{q:1})}
function beat(id,i){const x=item(id),n=x.b.length;show([el('span','tag r',isS(id)?'This really happened':`${ar(i+1)} of ${ar(n)}`),el('p','big',x.b[i])],[btn(i<n-1?(isS(id)?'And then?':'Next'):'Next',()=>i<n-1?beat(id,i+1):isS(id)?toy(id):kit(id))])}
const after=id=>isS(id)?kit(id):beat(id,0);
function toy(id){TOY[item(id).toy.k](id,item(id).toy)}
const TOY={
pick(id,t){show([el('p','soft','Take a guess. You can’t lose.'),el('p','big',t.q)],t.o.map((o,i)=>btn(o,()=>{const ok=i===t.a;ok?good():oops();show([el('p','big',ok?'Right!':'Surprise!'),el('p','',t.r),el('p','soft',ok?'':'If it surprised you, it may surprise the room.')],[btn(isS(id)?'How do I say it?':'Why?',()=>after(id))])},'b')))},
next(id,t,n=0){const[s,...w]=t.s[n];show([el('p','soft','You’re the machine. Pick the next word.'),el('p','big',s)],shuf(w).map(([x])=>btn(x,()=>{good();const r=el('div','fl');w.forEach(([y,p])=>{const b=el('div','bar'),u=el('u');u.style.width='0';b.append(el('span','',y),u,el('span','',ar(p)+'%'));r.append(b);setTimeout(()=>u.style.width=p+'%',60)});show([el('p','big',s+' '+x),r,el('p','soft',n<2?'The machine sees odds like these. (Made-up numbers, to show the idea.)':'No clear winner here, and it still has to pick. (Made-up numbers.)')],[btn(n<2?'One more':'Got it. Explain',()=>n<2?TOY.next(id,t,n+1):after(id))])},'b')))},
temp(id,t){const o=el('div','out'),r=el('input');r.type='range';r.min=0;r.max=2;r.step=1;r.value=0;r.setAttribute('aria-label','Temperature');const seen=new Set([0]),go=btn('Got it. Why?',()=>after(id));go.disabled=true;const d=()=>{const v=+r.value;seen.add(v);o.textContent=['Cold: ','Medium: ','Hot: '][v]+[t.lo,t.mid,t.hi][v].join(', ');go.disabled=seen.size<3;tone(300+v*200,0,.12)};r.oninput=d;show([el('p','soft','Move the temperature and watch three answers to the same question.'),el('p','big',t.q),r,o,el('p','soft','(Made-up example)')],[go]);d()},
bias(id){const P=[['University A','plays football'],['University A','plays football'],['University A','loves reading'],['University B','plays football'],['University B','loves reading'],['University B','loves reading']],on=new Set,g=el('div','two'),go=btn('Train the machine',()=>{const c={};P.flat().forEach(x=>c[x]=0);const all={};P.flat().forEach(x=>all[x]=(all[x]||0)+1);on.forEach(i=>P[i].forEach(x=>c[x]++));const top=Object.keys(c).sort((a,b)=>c[b]-c[a])[0];oops();show([el('p','big','The machine learned:'),el('div','say big',`“${top}” means a good employee.`),el('p','',`${ar(c[top])} of your 3 picks fit that. You never gave it that rule. It picked it up from you.`),el('p','soft','And nobody asked which of them does good work.')],[btn('Has this really happened?',()=>after(id))])});go.disabled=true;
 P.forEach((p,i)=>{const b=btn(p.join(', '),()=>{if(on.has(i))on.delete(i);else if(on.size<3)on.add(i);b.setAttribute('aria-pressed',on.has(i));go.disabled=on.size!==3},'b ck');b.setAttribute('aria-pressed',false);g.append(b)});show([el('p','big','Pick any 3 and call them “successful”.'),el('p','soft','The machine will learn from you.'),g],[go])},
acc(id){const R=[['Machine A','says nobody will leave','99%','0 of 10'],['Machine B','points at 50 people','95.6%','8 of 10']];show([el('p','big','1,000 employees. 10 will resign. Which machine would you trust more?'),...R.map(r=>el('div','out',`${r[0]} ${r[1]}. It’s ${r[2]} accurate.`))],R.map((r,i)=>btn(r[0],()=>{i?good():oops();show([el('p','big',i?'Good eye.':'The salesman loves you.'),...R.map(r=>el('div','out',`${r[0]} caught ${r[3]} who left.`)),el('p','soft','Machine B also suspected 42 people who weren’t leaving. Every machine costs you something.')],[btn('Explain it',()=>after(id))])},'b')))},
ask(id){const A=[['Who','a sales team, tired after a hard quarter'],['Next','they come on Sunday with one idea'],['Example','“Folks, that was a heavy quarter.”'],['Leave out','motivational clichés']],on=new Set,o=el('div','out'),g=el('div','two'),go=btn('Much better. Why?',()=>after(id));go.disabled=true;
 const d=()=>{const[w,n,x,c]=[0,1,2,3].map(i=>on.has(i));o.textContent='“'+[x?'Folks,':w?'Dear sales team,':'Dear team,',x?'that was a heavy quarter.':w?'I know it was a hard quarter.':'I hope this message finds you well.',c?'':'Together we can reach new heights!',n?'On Sunday, bring one idea. I’ll go first with mine.':'Let’s keep up the great work.'].filter(Boolean).join(' ')+'”';go.disabled=on.size<4};
 A.forEach(([k,v],i)=>{const b=btn(k+': '+v,()=>{on.has(i)?on.delete(i):on.add(i);b.setAttribute('aria-pressed',on.has(i));tone(300+on.size*90,0,.12);d()},'b ck');b.setAttribute('aria-pressed',false);g.append(b)});show([el('p','','The department head typed: “Write an email to my team.” Add all four:'),g,o,el('p','soft','(Made-up replies)')],[go]);d()},
agent(id){const A=[['Write drafts','a bad draft, and you delete it.'],['Read my email','it sees something confidential.'],['Send by itself','the wrong message reaches a client in your name.'],['Pay invoices','money goes to the wrong account.']];TOY._keys(id,'You have 4 keys. Which ones do you give the agent?',A,on=>on.size?'The worst that could happen: '+A[Math.max(...on)][1]:'No keys: it only answers you. That’s a chatbot.','I see the difference')},
sign(id){const A=[['Chosen for the role',''],['Trained for it',''],['Has the time',''],['Can stop the decision',''],['Protected if they say no','']];TOY._keys(id,'Someone approves the machine’s decisions. Tick what’s true in most companies you’ve seen:',A,on=>on.size===5?'5 of 5: this person really decides.':on.size>=3?ar(on.size)+' of 5: close, but they can still take the blame for something they couldn’t control.':ar(on.size)+' of 5: a rubber stamp, and they’ll get the blame.','Who noticed this?')},
_keys(id,q,A,f,go){const on=new Set,o=el('div','out'),g=el('div','two');A.forEach(([k],i)=>{const b=btn(k,()=>{on.has(i)?on.delete(i):on.add(i);b.setAttribute('aria-pressed',on.has(i));tone(300+on.size*80,0,.12);o.textContent=f(on)},'b ck');b.setAttribute('aria-pressed',false);g.append(b)});o.textContent=id==='sign'?'Tap what’s true.':f(on);show([el('p','big',q),g,o],[btn(go,()=>after(id))])}};
// ===== The kit =====
function kit(id){const x=item(id),d=el('dl'),add=(a,b,l)=>{const e=el('dd','',b);if(l){e.dir='rtl';e.lang='ar'};d.append(el('dt','',a),e)};
 if(isS(id)){add('The number to remember',x.num);add('Your closing line',x.line);add('Use it for',x.use);add('In Arabic',x.al,1)}
 else{add('Your line',x.line);add('The comparison',x.an);add('What people get wrong','“'+x.my[0]+'.” '+x.my[1]);add('The hard question','“'+x.hard[0]+'” '+x.hard[1]);add('In Arabic',x.al,1)}
 const s=el('p','soft','Source: '),a=el('a','',x.src[0]);a.href=x.src[1];a.target='_blank';a.rel='noopener';s.append(a);if(x.src2){const c=el('a','',x.src2[0]);c.href=x.src2[1];c.target='_blank';c.rel='noopener';s.append('; ',c)}
 show([el('p','big',isS(id)?'What you take on stage':x.n),...(isS(id)?[]:[el('p','soft',x.en)]),d,s],[btn('Ready. My turn to explain',()=>tell(id))])}
// ===== Recording =====
const canRec=()=>!!(navigator.mediaDevices&&navigator.mediaDevices.getUserMedia&&window.MediaRecorder);
function recorder(max,onDone){const w=el('div','fl'),b=btn('Tap and speak'),lv=el('div','lv'),u=el('u'),msg=el('p','soft','The recording stays on your phone and is deleted when you move on.');b.id='rec';lv.append(u);w.append(b,lv,msg);
 let mr=null,st=null,tm=0,url='',raf=0,peak=0,dead=false,src=null;
 const stop=()=>{clearInterval(tm);cancelAnimationFrame(raf);u.style.width='0';if(src){try{src.disconnect()}catch(e){}src=null}if(st){st.getTracks().forEach(t=>t.stop());st=null}b.classList.remove('on')};
 const bad=e=>{stop();b.textContent='Try again';const n=e&&e.name;msg.textContent=n==='NotAllowedError'||n==='SecurityError'?'The mic is blocked for this site. Open the site settings in your browser, allow the microphone, and try again.':n==='NotFoundError'?'I can’t find a microphone on this device.':'The mic didn’t start. Close any app that’s using it and try again.';onDone(false)};
 b.onclick=async()=>{if(mr&&mr.state==='recording'){mr.stop();return}if(!canRec())return bad();
  b.disabled=true;try{st=await navigator.mediaDevices.getUserMedia({audio:true});if(dead)return stop();
   const ch=[];mr=new MediaRecorder(st);peak=0;mr.ondataavailable=e=>e.data.size&&ch.push(e.data);
   mr.onstop=()=>{const type=mr.mimeType;stop();if(dead)return;const blob=new Blob(ch,{type});if(url)URL.revokeObjectURL(url);url=URL.createObjectURL(blob);w.querySelector('audio')?.remove();const a=el('audio');a.controls=true;a.src=url;w.insertBefore(a,msg);b.textContent='Record again';const quiet=AC&&AC.state==='running'&&peak<.015;msg.textContent=quiet?'That was very quiet. Move closer and record again.':(max<20?'The mic works. Listen to yourself.':'Got it. Play it back and listen.');onDone(!quiet&&blob.size>0)};
   mr.start();let left=max;b.disabled=false;b.classList.add('on');const lab=()=>b.textContent='Recording... tap to stop ('+ar(left)+')';lab();tm=setInterval(()=>{left--;lab();if(left<=0&&mr.state==='recording')mr.stop()},1000);
   const c=ac();if(c){src=c.createMediaStreamSource(st);const an=c.createAnalyser();an.fftSize=512;src.connect(an);const buf=new Uint8Array(512),loop=()=>{an.getByteTimeDomainData(buf);let m=0;for(const v of buf)m=Math.max(m,Math.abs(v-128)/128);peak=Math.max(peak,m);u.style.width=Math.min(100,m*220)+'%';raf=requestAnimationFrame(loop)};loop()}
  }catch(e){b.disabled=false;bad(e)}};
 return{w,end(){dead=true;if(mr&&mr.state==='recording')mr.stop();stop();if(url)URL.revokeObjectURL(url)}}}
function micTest(){const r=recorder(10,()=>{});show([el('p','big','Say: “I’m on stage.”'),el('p','soft','Your phone will ask to use the mic. Allow it, then listen to yourself.'),r.w],[btn('Back',home)]);clean=r.end}
function tell(id){const x=item(id);let ok=false;const go=btn('Done',()=>check(id,ok)),r=recorder(60,v=>{ok=v;go.disabled=!v;});go.disabled=true;
 show([el('p','soft',x.who+' is still waiting for an answer:'),say(x.say),r.w],[go,btn('I said it without recording',()=>check(id,false),'b')],{q:1});clean=r.end}
function check(id,rec){if(rec)G.told++;const on=new Set,L=isS(id)?['I opened with the people in the story','I gave the number or the surprise','I finished on a strong line']:['Someone non-technical would follow me','I used a comparison or an example','I said nothing I’m unsure of'];
 show([el('p','big','Tick what you did'),...(isS(id)?[el('p','soft','The closing line was: '+item(id).line)]:[el('p','soft','The comparison was: '+item(id).an)])],[...L.map((t,i)=>{const b=btn(t,()=>{on.has(i)?on.delete(i):on.add(i);b.setAttribute('aria-pressed',on.has(i))},'b ck');b.setAttribute('aria-pressed',false);return b}),btn('See the room',()=>win(id,on.size))])}
function win(id,n){const was=rank(),x=item(id),fresh=!G.done[id];if(!G.done[id])G.done[id]={lv:0,due:day0()+DAY};save();const now=rank(),nx=nextId(),b=[el('p','big',now>was?'You’re now '+(/^a/.test(RANK[now])?'an ':'a ')+RANK[now]+'!':n===3?'They’re on their feet!':n?'The room applauds.':'The room is quiet. You’ll get them next time.'),el('p','',`“${x.n}” is yours now.${fresh?' It comes back tomorrow so it sticks.':''}`)];
 if(nx)b.push(el('p','soft',`Wait. Another hand is up: ${item(nx).who.replace(/^A/,'a')}.`));
 show(b,[nx?btn('Take the question',()=>open(nx)):btn('Map',home),btn('Say it again, better',()=>tell(id),'b'),...(nx?[btn('Enough for now',home,'b')]:[])],{clap:n>0,q:!!nx})}
// ===== Review =====
function review(ids){const id=ids[0];if(!id){show([el('p','big','That’s today’s review done.'),el('p','soft','Each one comes back when it’s due.')],[btn('Map',home)],{clap:1});return}
 ac();G.days[day0()]=1;save();const x=item(id),rest=ids.slice(1),k=G.done[id],fin=ok=>{if(ok){k.lv=Math.min(k.lv+1,GAPS.length-1);k.due=day0()+GAPS[k.lv]*DAY;good()}else{k.lv=Math.max(0,Math.min(k.lv,1)-1);k.due=day0()+DAY;oops()}save()};
 const done=(ok,t)=>{fin(ok);show([el('p','big',ok?'Still there.':'That one slipped. It’s back tomorrow.'),el('p','',t)],[btn('Next',()=>review(rest)),...(ok?[]:[btn('Explain it again',()=>show([el('span','tag',x.n),...x.b.map(t=>el('p','',t)),el('p','big',x.line)],[btn('Next',()=>review(rest))]),'b')])])};
 if(k.lv<2&&!isS(id)){const[q,o]=x.rv;show([el('span','tag','Review: '+x.n),el('p','big',q)],shuf(o).map(t=>btn(t,()=>done(t===o[0],o[0]+'.'),'b')));return}
 // Later reviews: say it from memory first, then see the answer
 const r=recorder(60,()=>{});show([el('span','tag','From memory'),el('p','',x.who+':'),say(x.say),r.w],[btn('Said it. Show me',()=>show([el('p','big',x.line),el('p','',isS(id)?x.num:x.b[0]),el('p','soft','Did you have it without help?')],[btn('Yes',()=>done(true,isS(id)?x.toy.r:x.hard[1])),btn('No, or only half',()=>done(false,isS(id)?x.toy.r:x.hard[1]),'b')]))],{q:1});clean=r.end}
home();
if('serviceWorker'in navigator&&location.protocol==='https:')navigator.serviceWorker.register('sw.js').catch(()=>{});
