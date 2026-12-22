(function(){"use strict";
const D=JSON.parse(document.getElementById("qd").textContent),box=document.getElementById("play");let L=document.documentElement.lang==="ar"?1:0,m=null,l=null,done=false;
try{localStorage.setItem("coachready.lang",L?"ar":"en")}catch(e){}
const it=D.q,T=D.t,esc=s=>s.replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c])),A=()=>L?["أ","ب","ج","د"]:["A","B","C","D"];
function draw(){const s=it.t==="s",full=s?m!==null&&l!==null:m!==null;
 let h=`<div class="hdq"><span>${T.try[L]}</span><button class="tr8" id="tr" lang="${L?"en":"ar"}">${L?"English":"العربية"}</button></div><h2 class="ask ${s?"sc":""}">${esc(it.q[L])}</h2>${s&&it.r?`<p class="aq">${T.as[L]}</p>`:""}<div class="step">${done?"":s?`<i class="${m===null?"on":""}">${T.m[L]}</i><i class="${m!==null&&l===null?"on":""}">${T.l[L]}</i>`:T.p[L]}</div>`;
 h+=it.o.map((o,i)=>{let c="op",k="";if(done){if(s){if(i===it.b){c+=" ok";k=`<span class="mk m">${T.mo[L]}</span>`}if(i===it.w){c+=" no";k=`<span class="mk l">${T.le[L]}</span>`}}else if(i===it.a)c+=" ok";else if(i===m)c+=" no"}else if(s){if(m===i){c+=" ok";k=`<span class="mk m">${T.mo[L]}</span>`}if(l===i){c+=" no";k=`<span class="mk l">${T.le[L]}</span>`}}else if(m===i)c+=" sel";return `<${done?"div":"button"} class="${c}" data-i="${i}"><b>${A()[i]}</b><span>${k}${esc(o[L])}${done&&it.r?`<span class="rz">${esc(it.r[i][L])}</span>`:""}</span></${done?"div":"button"}>`}).join("");
 if(done){const p=s?(m===it.b)+(l===it.w):(m===it.a)*2;h+=`<div class="why" role="status"><b>${T[p===2?"r":p?"h":"w"][L]}</b>${it.k?esc(it.k[L]):esc(it.x[L])}</div><a class="btn a" href="${D.free}">${T.more[L]}</a>`}
 else h+=`<button class="btn p" id="ck" ${full?"":"disabled"}>${T.ck[L]}</button>`;
 box.innerHTML=h;box.dir=L?"rtl":"ltr";
 document.getElementById("tr").onclick=()=>{L=1-L;draw()};const c=document.getElementById("ck");if(c)c.onclick=()=>{done=true;draw()};
 if(!done)box.querySelectorAll("[data-i]").forEach(b=>b.onclick=()=>{const i=+b.dataset.i;if(!s)m=i;else if(m===i)m=null;else if(l===i)l=null;else if(m===null)m=i;else l=i;draw()})}
draw();
/* app button; inside the installed app, buying happens in the study screen so that the app can unlock itself */
if(window.APP){document.querySelectorAll(".gapp").forEach(b=>b.onclick=async()=>{const r=await APP.ask();if(r===null)location.href=b.dataset.to});
if(APP.on)document.querySelectorAll('a[href*="buy.stripe.com"]').forEach(a=>a.href=D.free.split("#")[0])}
const st=document.querySelector(".sticky"),he=document.querySelector(".hero"),pr=document.getElementById("price");let a=true,b=false;
const u=()=>st.classList.toggle("on",!a&&!b);
new IntersectionObserver(e=>{a=e[0].isIntersecting;u()}).observe(he);new IntersectionObserver(e=>{b=e[0].isIntersecting;u()}).observe(pr);
})();
