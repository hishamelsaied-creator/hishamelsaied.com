'use strict';
const $=i=>document.getElementById(i),ar=n=>String(n).replace(/\d/g,d=>'٠١٢٣٤٥٦٧٨٩'[d]),DAY=864e5;
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const btn=(x,f,c)=>{const b=el('button',c,x);b.onclick=f;return b};
const shuf=a=>[...a].sort(()=>Math.random()-.5);
const day0=()=>{const d=new Date();d.setHours(0,0,0,0);return d.getTime()};
// ===== الحفظ: على الموبايل بس =====
// done[id]={lv: خطوة المراجعة، due: ميعادها، told: اتشرح بصوت}
let G={v:1,done:{},mute:false,days:{},told:0};
try{const o=JSON.parse(localStorage.getItem('rihla-1'));if(o&&o.v===1)G={...G,...o}}catch(e){}
const save=()=>{try{localStorage.setItem('rihla-1',JSON.stringify(G))}catch(e){}};
const GAPS=[1,3,7,21,45,90,180];
const item=id=>id.startsWith('s:')?STORIES[id.slice(2)]:LESSONS[id];
const isS=id=>id.startsWith('s:');
const due=()=>PATH.filter(id=>G.done[id]&&G.done[id].due<=day0());
const lessonsDone=()=>PATH.filter(id=>!isS(id)&&G.done[id]).length;
const solid=()=>PATH.filter(id=>!isS(id)&&G.done[id]&&G.done[id].lv>=3).length;
const RANK=['طالب','معيد','مدرس','أستاذ مساعد','أستاذ'];
function rank(){const n=lessonsDone();return n>=12&&solid()>=12?4:Math.min(3,Math.floor(n/3))}
// ===== المؤثرات الصوتية =====
let AC=null;
const ac=()=>{try{AC=AC||new(window.AudioContext||window.webkitAudioContext)();if(AC.state==='suspended')AC.resume()}catch(e){}return AC};
function tone(f,t,d,v=.12){const c=ac();if(!c||G.mute)return;const o=c.createOscillator(),g=c.createGain();o.frequency.value=f;o.type='triangle';g.gain.setValueAtTime(v,c.currentTime+t);g.gain.exponentialRampToValueAtTime(.001,c.currentTime+t+d);o.connect(g).connect(c.destination);o.start(c.currentTime+t);o.stop(c.currentTime+t+d)}
const good=()=>{tone(523,0,.18);tone(784,.11,.3)},oops=()=>{tone(330,0,.2);tone(262,.13,.3)};
function claps(){const c=ac();if(!c||G.mute)return;const n=c.sampleRate*.03|0,b=c.createBuffer(1,n,c.sampleRate),d=b.getChannelData(0);for(let i=0;i<n;i++)d[i]=(Math.random()*2-1)*(1-i/n)**2;for(let i=0;i<90;i++){const t=Math.random()*2.3,s=c.createBufferSource(),g=c.createGain(),f=c.createBiquadFilter();s.buffer=b;f.type='bandpass';f.frequency.value=900+Math.random()*1300;g.gain.value=.5*(1-t/2.7);s.connect(f).connect(g).connect(c.destination);s.start(c.currentTime+t)}}
const sndL=()=>{$('snd').textContent=G.mute?'الصوت مقفول':'الصوت شغال'};
$('snd').onclick=()=>{G.mute=!G.mute;save();sndL();good()};sndL();
// ===== الشاشة =====
$('aud').innerHTML='<b></b>'.repeat(11);
let clean=null;
function show(body,acts,{q,clap}={}){if(clean){clean();clean=null}const n=el('div');n.id='box';const a=el('div');a.id='act';a.append(...acts);n.append(...body,a);$('box').replaceWith(n);document.querySelectorAll('#aud b').forEach((b,i)=>b.classList.toggle('q',!!q&&i===7));const s=$('stage');s.classList.remove('clap');if(clap){void s.offsetWidth;s.classList.add('clap');claps()}scrollTo(0,0)}
const say=x=>el('div','say big','«'+x+'»');
$('home').onclick=()=>home();
// ===== الخريطة =====
const nextId=()=>PATH.find(id=>!G.done[id]);
function home(){const d=due(),nx=nextId(),r=rank(),n=lessonsDone(),b=[];
 b.push(el('h1','',n||Object.keys(G.done).length?'أهلًا يا هشام.':'إنت على المسرح. والقاعة عندها أسئلة.'));
 if(!Object.keys(G.done).length)b.push(el('p','','حد يسأل. تفهم الإجابة، وبعدها تقولها بصوتك وبكلامك.'));
 const bar=el('div','rank'),u=el('u');u.style.width=Math.max(4,r<3?(n%3)/3*100:n>=12?solid()/12*100:(n-9)/3*100)+'%';bar.append(u);
 b.push(bar,el('p','soft',r===4?'وصلت. كل درس اتشرح واتثبّت.':n>=12?`كل الدروس اتشرحت. اثبت في المراجعات: ${ar(solid())} من ١٢.`:r===3?'الأستاذية محتاجة كل الدروس، وكل واحد يثبت أسبوع.':`فاضل ${ar(3-n%3)} ${3-n%3===1?'درس':'دروس'} وتبقى ${RANK[r+1]}.`));
 const acts=[];if(d.length)acts.push(btn(`راجع اللي اتعلمته (${ar(d.length)})`,()=>review(d)));
 if(nx)acts.push(btn((isS(nx)?'اطلع المسرح: ':'الدرس الجاي: ')+item(nx).n,()=>open(nx),d.length?'b':''));
 if(!acts.length)b.push(el('p','','مفيش مراجعة النهارده. اختار واحدة وقولها أحسن.'));const go=el('div');go.id='act';go.style.marginTop='0';go.append(...acts);b.push(go);
 const fl=el('div','fl');let last=-1;PATH.forEach(id=>{const x=item(id);if(!isS(id)&&x.f!==last){last=x.f;fl.append(el('h2','',FLOORS[last]))}
  const t=btn('',()=>open(id),'st'+(id===nx?' nx':''));t.append(el('b','',(isS(id)?'المسرح: ':'')+x.n));const k=G.done[id];t.append(el('span','',k?(k.lv>=3?'ثابتة':'اتشرحت'):id===nx?'دورها':''));fl.append(t)});b.push(fl);
 show(b,[btn('جرّب المايك',micTest,'b'),btn('انسخ تقدّمي',copy,'b')])}
async function copy(e){const t='رحلة متحدث | '+RANK[rank()]+' | دروس '+lessonsDone()+'/12 | ثابتة '+solid()+' | تسجيلات '+G.told+' | أيام لعب '+Object.keys(G.days).length+'\n'+PATH.filter(i=>G.done[i]).map(i=>i+':'+G.done[i].lv).join(' ');try{await navigator.clipboard.writeText(t);e.target.textContent='اتنسخ. الزقه لـClaude'}catch(x){e.target.textContent='النسخ ما اشتغلش'}}
// ===== الدرس والقصة =====
function open(id){ac();G.days[day0()]=1;save();const x=item(id);
 show([el('span','tag','شخصية متخيَّلة'),el('p','',x.who+':'),say(x.say),el('p','soft',isS(id)?'القاعة بصّالك. محتاج قصة ترد بيها.':'تعرف تجاوب؟ تعال نفهمها الأول.')],[btn(isS(id)?'هات القصة':'يلا',()=>isS(id)?beat(id,0):toy(id))],{q:1})}
function beat(id,i){const x=item(id),n=x.b.length;show([el('span','tag r',isS(id)?'حصل فعلًا':`${ar(i+1)} من ${ar(n)}`),el('p','big',x.b[i])],[btn(i<n-1?(isS(id)?'وبعدين؟':'كمّل'):'كمّل',()=>i<n-1?beat(id,i+1):isS(id)?toy(id):kit(id))])}
const after=id=>isS(id)?kit(id):beat(id,0);
function toy(id){TOY[item(id).toy.k](id,item(id).toy)}
const TOY={
pick(id,t){show([el('p','soft','خمّن. مفيش خسارة.'),el('p','big',t.q)],t.o.map((o,i)=>btn(o,()=>{const ok=i===t.a;ok?good():oops();show([el('p','big',ok?'صح!':'مفاجأة!'),el('p','',t.r),el('p','soft',ok?'':'لو فاجئتك إنت، هتفاجئ القاعة.')],[btn(isS(id)?'أقولها إزاي؟':'ليه؟',()=>after(id))])},'b')))},
next(id,t,n=0){const[s,...w]=t.s[n];show([el('p','soft','إنت الآلة. اختار الكلمة الجاية.'),el('p','big',s)],shuf(w).map(([x])=>btn(x,()=>{good();const r=el('div','fl');w.forEach(([y,p])=>{const b=el('div','bar'),u=el('u');u.style.width='0';b.append(el('span','',y),u,el('span','',ar(p)+'٪'));r.append(b);setTimeout(()=>u.style.width=p+'%',60)});show([el('p','big',s+' '+x),r,el('p','soft',n<2?'الآلة بتشوف احتمالات زي دي. (أرقام للتوضيح)':'هنا مفيش إجابة واضحة. ولازم يختار برضه! (أرقام للتوضيح)')],[btn(n<2?'كمان واحدة':'فهمت. اشرحلي',()=>n<2?TOY.next(id,t,n+1):after(id))])},'b')))},
temp(id,t){const o=el('div','out'),r=el('input');r.type='range';r.min=0;r.max=2;r.step=1;r.value=0;r.setAttribute('aria-label','الحرارة');const seen=new Set([0]),go=btn('فهمت. ليه بيحصل؟',()=>after(id));go.disabled=true;const d=()=>{const v=+r.value;seen.add(v);o.textContent=['باردة: ','نص نص: ','سخنة: '][v]+[t.lo,t.mid,t.hi][v].join('، ');go.disabled=seen.size<3;tone(300+v*200,0,.12)};r.oninput=d;show([el('p','soft','حرّك الحرارة، وشوف ٣ إجابات على نفس السؤال.'),el('p','big',t.q),r,o,el('p','soft','(مثال للتوضيح)')],[go]);d()},
bias(id){const P=[['جامعة أ','بيلعب كورة'],['جامعة أ','بيلعب كورة'],['جامعة أ','بيحب القراية'],['جامعة ب','بيلعب كورة'],['جامعة ب','بيحب القراية'],['جامعة ب','بيحب القراية']],on=new Set,g=el('div','two'),go=btn('درّب الآلة',()=>{const c={};P.flat().forEach(x=>c[x]=0);const all={};P.flat().forEach(x=>all[x]=(all[x]||0)+1);on.forEach(i=>P[i].forEach(x=>c[x]++));const top=Object.keys(c).sort((a,b)=>c[b]-c[a])[0];oops();show([el('p','big','الآلة اتعلمت:'),el('div','say big',`«${top}» يعني موظف كويس.`),el('p','',`${ar(c[top])} من الـ٣ اللي اخترتهم كده. إنت ما قلتش القاعدة دي. هي لقطتها منك.`),el('p','soft','ومحدش سأل: مين فيهم بيشتغل كويس؟')],[btn('حصلت بجد؟',()=>after(id))])});go.disabled=true;
 P.forEach((p,i)=>{const b=btn(p.join('، '),()=>{if(on.has(i))on.delete(i);else if(on.size<3)on.add(i);b.setAttribute('aria-pressed',on.has(i));go.disabled=on.size!==3},'b ck');b.setAttribute('aria-pressed',false);g.append(b)});show([el('p','big','اختار أي ٣ وسمّيهم «ناجحين».'),el('p','soft','الآلة هتتعلم منك.'),g],[go])},
acc(id){const R=[['آلة أ','بتقول: محدش هيمشي','٩٩٪','٠ من ١٠'],['آلة ب','بتشاور على ٥٠ موظف','٩٥٫٦٪','٨ من ١٠']];show([el('p','big','١٠٠٠ موظف. ١٠ منهم هيستقيلوا. تثق في أنهي آلة أكتر؟'),...R.map(r=>el('div','out',`${r[0]}: ${r[1]}. دقتها ${r[2]}.`))],R.map((r,i)=>btn(r[0],()=>{i?good():oops();show([el('p','big',i?'عينك حلوة.':'البياع فرحان بيك.'),...R.map(r=>el('div','out',`${r[0]}: لقطت ${r[3]} من اللي هيمشوا.`)),el('p','soft','والآلة ب شكّت في ٤٢ موظف مش ماشيين. مفيش آلة ببلاش.')],[btn('فهّمني',()=>after(id))])},'b')))},
ask(id){const A=[['لمين','لفريق مبيعات تعبان بعد ربع صعب'],['ليه','عشان يجوا اجتماع الأحد بفكرة واحدة'],['مثال','بنبرة: «يا جماعة، الربع ده كان تقيل»'],['ممنوع','من غير كلام تحفيزي محفوظ']],on=new Set,o=el('div','out'),g=el('div','two'),go=btn('فرق! ليه؟',()=>after(id));go.disabled=true;const OUT=['«أعزائي الفريق، نشكركم على جهودكم المتواصلة...»','«فريق المبيعات العزيز، نقدّر جهودكم في الفترة الماضية...»','«فريق المبيعات، الربع كان صعب. محتاجين أفكاركم يوم الأحد...»','«يا جماعة، الربع ده كان تقيل. يوم الأحد عايز من كل واحد فكرة...»','«يا جماعة، الربع ده كان تقيل، وأنا عارف. يوم الأحد، كل واحد ييجي بفكرة واحدة بس. أنا هبدأ بفكرتي.»'];const d=()=>{o.textContent=OUT[on.size];go.disabled=on.size<4};A.forEach(([k,v])=>{const b=btn(k+': '+v,()=>{on.has(k)?on.delete(k):on.add(k);b.setAttribute('aria-pressed',on.has(k));tone(300+on.size*90,0,.12);d()},'b ck');b.setAttribute('aria-pressed',false);g.append(b)});show([el('p','','الطلب: «اكتب إيميل لفريقي». زوّد عليه الأربعة:'),g,o,el('p','soft','(ردود للتوضيح)')],[go]);d()},
agent(id){const A=[['يقرا الإيميل','يشوف حاجة سرية.'],['يكتب مسودة','مسودة وحشة، وإنت تمسحها.'],['يبعت لوحده','رسالة غلط توصل لعميل باسمك.'],['يدفع الفواتير','فلوس تروح للحساب الغلط.']];TOY._keys(id,'معاك ٤ مفاتيح. هتدي الوكيل أنهي؟',A,on=>on.size?'أسوأ حاجة ممكن تحصل: '+A[Math.max(...on)][1]:'من غير مفاتيح: بيرد عليك بس. ده شات بوت.','كده فهمت الفرق')},
sign(id){const A=[['اتختار للدور ده',''],['اتدرّب',''],['عنده وقت',''],['يقدر يوقف القرار',''],['محمي لو قال لأ','']];TOY._keys(id,'موظف بيوافق على قرارات الآلة. علّم على اللي موجود في أغلب الشركات اللي شفتها:',A,on=>on.size===5?'٥ من ٥: ده بيقرر بجد.':on.size>=3?ar(on.size)+' من ٥: قريب، بس فيه باب للّوم.':ar(on.size)+' من ٥: ده بيبصم، وهيتلام.','مين لاحظ ده؟')},
_keys(id,q,A,f,go){const on=new Set,o=el('div','out'),g=el('div','two');A.forEach(([k],i)=>{const b=btn(k,()=>{on.has(i)?on.delete(i):on.add(i);b.setAttribute('aria-pressed',on.has(i));tone(300+on.size*80,0,.12);o.textContent=f(on)},'b ck');b.setAttribute('aria-pressed',false);g.append(b)});o.textContent=id==='sign'?'دوس على اللي موجود.':f(on);show([el('p','big',q),g,o],[btn(go,()=>after(id))])}};
// ===== العدّة =====
function kit(id){const x=item(id),d=el('dl'),add=(a,b,l)=>{const e=el('dd','',b);if(l)e.dir='ltr';d.append(el('dt','',a),e)};
 if(isS(id)){add('الرقم اللي تحفظه',x.num);add('جملة القفلة',x.line);add('بالإنجليزي',x.el,1);add('تنفع في',x.use)}
 else{add('التشبيه',x.an);add('الغلط المنتشر','«'+x.my[0]+'». '+x.my[1]);add('السؤال الصعب','«'+x.hard[0]+'» '+x.hard[1]);add('بالإنجليزي',x.el,1)}
 const s=el('p','soft','المصدر: '),a=el('a','',x.src[0]);a.href=x.src[1];a.target='_blank';a.rel='noopener';s.append(a);
 show([el('p','big',isS(id)?'سلاحك':x.n),...(isS(id)?[]:[el('p','soft',x.en)]),d,s],[btn('جاهز. دوري أشرح',()=>tell(id))])}
// ===== التسجيل =====
const canRec=()=>!!(navigator.mediaDevices&&navigator.mediaDevices.getUserMedia&&window.MediaRecorder);
function recorder(max,onDone){const w=el('div','fl'),b=btn('دوس واتكلم'),lv=el('div','lv'),u=el('u'),msg=el('p','soft','التسجيل بيفضل على موبايلك، وبيتمسح لما تكمّل.');b.id='rec';lv.append(u);w.append(b,lv,msg);
 let mr=null,st=null,tm=0,url='',raf=0,peak=0,dead=false,src=null;
 const stop=()=>{clearInterval(tm);cancelAnimationFrame(raf);u.style.width='0';if(src){try{src.disconnect()}catch(e){}src=null}if(st){st.getTracks().forEach(t=>t.stop());st=null}b.classList.remove('on')};
 const bad=e=>{stop();b.textContent='جرّب تاني';const n=e&&e.name;msg.textContent=n==='NotAllowedError'||n==='SecurityError'?'المايك مقفول للموقع ده. افتح إعدادات الموقع في المتصفح، واسمح بالميكروفون، وجرّب تاني.':n==='NotFoundError'?'مش لاقي مايك على الجهاز ده.':'المايك ما اشتغلش. اقفل أي برنامج بيستخدمه وجرّب تاني.';onDone(false)};
 b.onclick=async()=>{if(mr&&mr.state==='recording'){mr.stop();return}if(!canRec())return bad();
  b.disabled=true;try{st=await navigator.mediaDevices.getUserMedia({audio:true});if(dead)return stop();
   const ch=[];mr=new MediaRecorder(st);peak=0;mr.ondataavailable=e=>e.data.size&&ch.push(e.data);
   mr.onstop=()=>{const type=mr.mimeType;stop();if(dead)return;const blob=new Blob(ch,{type});if(url)URL.revokeObjectURL(url);url=URL.createObjectURL(blob);w.querySelector('audio')?.remove();const a=el('audio');a.controls=true;a.src=url;w.insertBefore(a,msg);b.textContent='سجّل تاني';const quiet=AC&&AC.state==='running'&&peak<.015;msg.textContent=quiet?'الصوت واطي جدًا. قرّب من المايك وسجّل تاني.':(max<20?'المايك شغال. اسمع نفسك.':'اتسجّلت. شغّلها واسمع نفسك.');onDone(!quiet&&blob.size>0)};
   mr.start();let left=max;b.disabled=false;b.classList.add('on');const lab=()=>b.textContent='بسجّل... دوس تقف ('+ar(left)+')';lab();tm=setInterval(()=>{left--;lab();if(left<=0&&mr.state==='recording')mr.stop()},1000);
   const c=ac();if(c){src=c.createMediaStreamSource(st);const an=c.createAnalyser();an.fftSize=512;src.connect(an);const buf=new Uint8Array(512),loop=()=>{an.getByteTimeDomainData(buf);let m=0;for(const v of buf)m=Math.max(m,Math.abs(v-128)/128);peak=Math.max(peak,m);u.style.width=Math.min(100,m*220)+'%';raf=requestAnimationFrame(loop)};loop()}
  }catch(e){b.disabled=false;bad(e)}};
 return{w,end(){dead=true;if(mr&&mr.state==='recording')mr.stop();stop();if(url)URL.revokeObjectURL(url)}}}
function micTest(){const r=recorder(10,()=>{});show([el('p','big','قول: «أنا على المسرح».'),el('p','soft','الموبايل هيسألك تسمح بالمايك. وافق. بعدها اسمع نفسك.'),r.w],[btn('رجوع',home)]);clean=r.end}
function tell(id){const x=item(id);let ok=false;const go=btn('خلصت',()=>check(id,ok)),r=recorder(60,v=>{ok=v;go.disabled=!v;});go.disabled=true;
 show([el('p','soft','سؤال لسه مستني رد، من: '+x.who),say(x.say),r.w],[go,btn('قلتها من غير تسجيل',()=>check(id,false),'b')],{q:1});clean=r.end}
function check(id,rec){if(rec)G.told++;const on=new Set,L=isS(id)?['بدأت بالناس أو القصة، مش بالرأي','قلت الرقم أو المفاجأة','قفلت بجملة قوية']:['قلتها بكلام يفهمه حد مش تقني','استخدمت تشبيه أو مثال','ما قلتش حاجة مش متأكد منها'];
 show([el('p','big','علّم على اللي عملته'),...(isS(id)?[el('p','soft','القفلة: '+item(id).line)]:[el('p','soft','التشبيه: '+item(id).an)])],[...L.map((t,i)=>{const b=btn(t,()=>{on.has(i)?on.delete(i):on.add(i);b.setAttribute('aria-pressed',on.has(i))},'b ck');b.setAttribute('aria-pressed',false);return b}),btn('شوف القاعة',()=>win(id,on.size))])}
function win(id,n){const was=rank(),x=item(id),fresh=!G.done[id];if(!G.done[id])G.done[id]={lv:0,due:day0()+DAY};save();const now=rank(),nx=nextId(),b=[el('p','big',now>was?'بقيت '+RANK[now]+'!':n===3?'القاعة وقفت تسقّف!':n?'القاعة سقّفت.':'القاعة ساكتة. المرة الجاية هتمسكها.'),el('p','',`«${x.n}» بقت بتاعتك.${fresh?' هترجعلك بكرة عشان تثبت.':''}`)];
 if(nx)b.push(el('p','soft',`استنى. فيه سؤال من: ${item(nx).who}.`));
 show(b,[nx?btn('اسمع السؤال',()=>open(nx)):btn('الخريطة',home),btn('أقولها تاني، أحسن',()=>tell(id),'b'),...(nx?[btn('كفاية دلوقتي',home,'b')]:[])],{clap:n>0,q:!!nx})}
// ===== المراجعة =====
function review(ids){const id=ids[0];if(!id){show([el('p','big','خلصت مراجعة النهارده.'),el('p','soft','كل حاجة هترجعلك في ميعادها.')],[btn('الخريطة',home)],{clap:1});return}
 ac();G.days[day0()]=1;save();const x=item(id),rest=ids.slice(1),k=G.done[id],fin=ok=>{if(ok){k.lv=Math.min(k.lv+1,GAPS.length-1);k.due=day0()+GAPS[k.lv]*DAY;good()}else{k.lv=Math.max(0,Math.min(k.lv,1)-1);k.due=day0()+DAY;oops()}save()};
 const done=(ok,t)=>{fin(ok);show([el('p','big',ok?'لسه في دماغك.':'وقعت. عادي، هترجع بكرة.'),el('p','',t)],[btn('كمّل',()=>review(rest)),...(ok?[]:[btn('اشرحهالي تاني',()=>show([el('span','tag',x.n),...x.b.map(t=>el('p','',t)),el('p','big',isS(id)?x.line:x.an)],[btn('كمّل',()=>review(rest))]),'b')])])};
 if(k.lv<2&&!isS(id)){const[q,o]=x.rv;show([el('span','tag','مراجعة: '+x.n),el('p','big',q)],shuf(o).map(t=>btn(t,()=>done(t===o[0],o[0]+'.'),'b')));return}
 // بعد كده: يقولها من دماغه الأول، وبعدها يشوف الإجابة
 const r=recorder(60,()=>{});show([el('span','tag','من دماغك'),el('p','',x.who+':'),say(x.say),r.w],[btn('قلتها. وريني الإجابة',()=>show([el('p','big',isS(id)?x.line:x.an),el('p','',isS(id)?x.num:x.b[0]),el('p','soft','كانت في دماغك من غير مساعدة؟')],[btn('أيوه',()=>done(true,isS(id)?x.toy.r:x.hard[1])),btn('لأ، أو نصها',()=>done(false,isS(id)?x.toy.r:x.hard[1]),'b')]))],{q:1});clean=r.end}
home();
if('serviceWorker'in navigator&&location.protocol==='https:')navigator.serviceWorker.register('../sw.js').catch(()=>{});
