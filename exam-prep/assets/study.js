(function(){
"use strict";
/* CONFIG is set in the page: {lv, base, api, buy, price, preview, visitor} */
const C=window.CR,LV=C.lv,ACC=LV==="acc",app=document.getElementById("app");
const KEY="coachready2."+LV+(C.preview?".pv"+(C.visitor?"v":""):""),RK=KEY+".run";
const rd=k=>{try{return JSON.parse(localStorage.getItem(k))}catch(e){return null}},wr=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}};
const S=Object.assign({q:{},notes:{},pr:[],saved:{},cards:{},hist:[],plan:{},days:{},done:{}},rd(KEY)||{});
/* another window may have just unlocked this product: never write over that */
const save=()=>{if(!S.access){const o=rd(KEY),a=o&&o.access;if(a&&a.token!==S.dead&&a.exp*1000>Date.now())S.access=a}wr(KEY,S)};
const QS=new URLSearchParams(location.search);
let L=(QS.get("app")==="1"&&S.lang)||QS.get("lang")||S.lang||(()=>{try{return localStorage.getItem("coachready.lang")}catch(e){}})()||((navigator.language||"").slice(0,2)==="ar"?"ar":"en");
let BANK=null,WARM=[],CARDS=[],FREE=null,GUIDE=null,RUN=null,TIMER=null,TAB="today",VIEW=null;

/* ---------- words ---------- */
const W={
seenN:["{n} of {m} already seen in practice","رأيت {n} من {m} في التدريب"],resv:["Kept out of practice until you sit it. Save it for your honest test.","لا تظهر أسئلته في التدريب قبل أن تؤديه. احتفظ به لاختبار صادق."],revw:["Review answers","راجع الإجابات"],timeQ:["Which clock?","أي توقيت؟"],timeP:["ICF gives 30 extra minutes in some language cases, so check yours before you book. If you add them here, we split them evenly between the two parts.","تمنح ICF ثلاثين دقيقة إضافية في بعض الحالات اللغوية، فتحقق من حالتك قبل الحجز. وإذا أضفتها هنا قسّمناها بالتساوي بين الجزأين."],timeS:["Standard time","الوقت المعتاد"],timeL:["With 30 extra minutes","مع ٣٠ دقيقة إضافية"],ovT:["You have an exam paused","لديك اختبار متوقف"],ovP:["Starting this one discards it.","بدء هذا الاختبار يلغي السابق."],ovY:["Discard and start","ألغه وابدأ"],nextSetP:["You stopped part-way. Pick up at the same question.","توقفت في المنتصف. أكمل من السؤال نفسه."],nextSet:["Finish your session","أكمل جلستك"],retry:["Try again","حاول مجدداً"],rsBad:["Enter your email and the last four digits of the card.","أدخل بريدك وآخر أربعة أرقام من البطاقة."],emL:["Email used to pay","البريد المستخدم في الدفع"],spS:["Scenarios, most effective","السيناريوهات: الأكثر فاعلية"],spL:["Scenarios, least effective","السيناريوهات: الأقل فاعلية"],spK:["Knowledge","الأسئلة المعرفية"],
askS:["Which response is most effective, and which is least effective?","أي استجابة هي الأكثر فاعلية، وأيها الأقل فاعلية؟"],
sure:["How sure are you? Tap to check.","ما مدى تأكدك؟ اضغط للتحقق."],cf0:["Guessing","أخمّن"],cf1:["Fairly sure","متأكد نسبياً"],cf2:["Certain","متأكد تماماً"],
bsT:["You were certain, and it was wrong","كنت متأكداً والإجابة خاطئة"],bsP:["This is the most useful kind of mistake. Read the reasons slowly. It comes back tomorrow.","هذا أكثر الأخطاء فائدة. اقرأ الأسباب بتمهّل، وسيعود السؤال غداً."],luck:["Right, but you were guessing. It comes back tomorrow.","صحيحة، لكنك كنت تخمّن. سيعود السؤال غداً."],backIn:["Comes back {d}","يعود {d}"],tmr:["tomorrow","غداً"],inD:["in {n}","بعد {n}"],solid:["Solid. You've got this one.","راسخ. أتقنت هذا السؤال."],
rem:["Remember","تذكّر"],whyEach:["Why each option","لماذا كل خيار"],whatT:["What happened?","ماذا حدث؟"],e1:["Didn't know it","لم أعرفها"],e2:["Torn between two","ترددت بين خيارين"],e3:["Misread it","أسأت القراءة"],noteP:["In your own words: why is the best one better? (optional)","بكلماتك: لماذا الأفضل أفضل؟ (اختياري)"],noteL:["Your note last time:","ملاحظتك في المرة السابقة:"],
sessT:["Today's session","جلسة اليوم"],sessP:["{a} to recall, {b} new, mixed across topics. About {m}.","{a} للاستذكار، و{b} جديدة، من موضوعات متنوعة. نحو {m}."],sessD:["Today's session is done","أنهيت جلسة اليوم"],sessDP:["Stop here and let it settle, or do a little more. Due by tomorrow: {n}.","توقف هنا ودع المعلومات ترسخ، أو أكمل قليلاً. المستحق حتى الغد: {n}."],more:["Do a little more","أكمل قليلاً"],
memT:["What's in your memory","ما في ذاكرتك"],memP:["A question is solid after you've got it right on three different days.","يصبح السؤال راسخاً بعد أن تجيب عنه إجابة صحيحة في ثلاثة أيام مختلفة."],mSolid:["Solid","راسخ"],mHold:["Holding","يثبت"],mLearn:["Shaky","غير ثابت"],mNew:["Not seen yet","لم تُرَ بعد"],
calT:["Do you know what you know?","هل تعرف ما تعرفه؟"],calN:["Rate your confidence on {n} more to see this.","قيّم تأكدك في {n} أخرى لترى هذا."],calC:["When you say certain","عندما تقول متأكد تماماً"],calF:["When you say fairly sure","عندما تقول متأكد نسبياً"],calG:["When you guess","عندما تخمّن"],calR:["right","صحيحة"],calHi:["You trust yourself a bit too much. Slow down on the ones that feel easy.","تثق بنفسك أكثر من اللازم قليلاً. تمهّل في الأسئلة التي تبدو سهلة."],calLo:["You know more than you think. Trust your first reading.","تعرف أكثر مما تظن. ثق بقراءتك الأولى."],calOk:["Your confidence matches your results. That's worth a lot on exam day.","ثقتك تطابق نتائجك، وهذا يفيدك كثيراً يوم الاختبار."],blind:["{n} you were certain about and got wrong","{n} كنت متأكداً منها وأخطأت"],
obT:["Let's build your plan","لنضع خطتك"],obP:["Three quick answers. You can change them any time.","ثلاث إجابات سريعة، ويمكنك تغييرها في أي وقت."],obDate:["When is your exam?","متى اختبارك؟"],obNo:["Not booked yet","لم أحجز بعد"],obMin:["Time you can give on a study day","الوقت المتاح في يوم المذاكرة"],obDays:["Days a week","أيام في الأسبوع"],obWhen:["When will you do it? A set time and place makes it far more likely to happen.","متى ستذاكر؟ تحديد الوقت والمكان يزيد كثيراً احتمال أن يحدث."],obWhenP:["After my morning coffee, at the kitchen table","بعد قهوة الصباح، على طاولة المطبخ"],obGo:["Build my plan","ضع خطتي"],edit:["Edit plan","عدّل الخطة"],mins:["{n}","{n}"],
plT:["Your plan","خطتك"],plWhen:["Your study time: {w}","موعد مذاكرتك: {w}"],phL:["Learn","تعلّم"],phLP:["See every topic. New questions each day, and yesterday's come back.","تعرّف على كل الموضوعات. أسئلة جديدة كل يوم، وأسئلة الأمس تعود."],phS:["Strengthen","ثبّت"],phSP:["Fewer new questions, more recall. One full exam a week, under the clock.","أسئلة جديدة أقل واستذكار أكثر. واختبار كامل كل أسبوع بالوقت."],phT:["Taper","خفّف"],phTP:["Last three days: only what's shaky, your notebook, and sleep. No new material.","آخر ثلاثة أيام: غير الثابت فقط، ودفترك، والنوم. لا مادة جديدة."],here:["You are here","أنت هنا"],paceN:["To meet every question before the last three days, you need about {n} new a day. You've planned for {m}.","لترى كل سؤال قبل آخر ثلاثة أيام، تحتاج إلى نحو {n} جديدة يومياً. وخطتك تتسع لـ{m}."],paceOk:["You're on course.","أنت على المسار."],paceNo:["Add a few minutes or a day, or accept you won't see everything. The weakest topics come first either way.","أضف بضع دقائق أو يوماً، أو تقبّل أنك لن ترى كل شيء. وفي الحالتين تأتي أضعف الموضوعات أولاً."],noDate:["Add your exam date and the spacing adjusts to it.","أضف تاريخ اختبارك لتتكيّف مواعيد المراجعة معه."],exWk:["Full exam this week","اختبار كامل هذا الأسبوع"],
nbT:["My notebook","دفتري"],nbP:["The principles behind what you missed, and your own notes. Read it the evening before.","المبادئ وراء ما أخطأت فيه، وملاحظاتك. اقرأه في الليلة السابقة للاختبار."],nbE:["Empty for now. It fills itself as you miss questions.","فارغ الآن، ويمتلئ تلقائياً كلما أخطأت في سؤال."],
sureF:["At the end we use this to show your blind spots: what you’re sure of but have wrong.","في النهاية نستخدم هذا لنريك نقاطك العمياء: ما أنت متأكد منه وهو خطأ."],
ciT:["What your confidence shows","ما الذي تكشفه ثقتك"],ci0:["Certain, but wrong","كنت متأكداً وأخطأت"],ci0p:["Blind spots. They feel done, so you wouldn’t go back to them.","نقاط عمياء. تظن أنك أتقنتها، فلن تعود إليها من نفسك."],ci1:["Guessed, and right","خمّنت وأصبت"],ci1p:["Points you could lose on the day.","نقاط قد تخسرها يوم الاختبار."],ci2:["Unsure, and wrong","لم تكن متأكداً وأخطأت"],ci2p:["Gaps you already sense.","فجوات تشعر بها بالفعل."],ci3:["Sure, and right","كنت متأكداً وأصبت"],ci3p:["These need the least of your time.","هذه تحتاج إلى أقل وقت منك."],
ciB:["Your blind spot: {a}.","نقطتك العمياء: {a}."],ciN:["No blind spots in these five. Five questions can’t cover every topic though.","لا نقاط عمياء في هذه الأسئلة الخمسة، لكن خمسة أسئلة لا تغطي كل الموضوعات."],ciF:["With full access, every miss and every lucky guess comes back the next day, then at longer gaps. Three right answers on three different days and it counts as solid.","مع الوصول الكامل، يعود كل خطأ وكل تخمين صائب في اليوم التالي، ثم على فترات أطول. وبعد ثلاث إجابات صحيحة في ثلاثة أيام مختلفة يُعد راسخاً."],
b1:ACC?["{q} at exam level","{q} بمستوى الاختبار"]:["132 scenarios and 109 knowledge questions","١٣٢ سيناريو و١٠٩ أسئلة معرفية"],b1p:["Every option explained, so you see why the tempting one is wrong.","شرح لكل خيار، لتعرف لماذا الخيار المغري خاطئ."],b2:["Three full timed exams","ثلاثة اختبارات كاملة بالوقت"],b2p:["The real length and clock, no repeated questions. Find out if you’re ready before exam day.","بطول الاختبار الحقيقي ووقته ودون أسئلة مكررة. اعرف إن كنت جاهزاً قبل يوم الاختبار."],b3:["A plan built around your exam date","خطة مبنية على تاريخ اختبارك"],b3p:["Open it and today’s session is waiting: 10, 20, 30 or 45 minutes.","افتحه لتجد جلسة اليوم في انتظارك: ١٠ أو ٢٠ أو ٣٠ أو ٤٥ دقيقة."],b4:["Your blind spots, brought back","نقاطك العمياء تعود إليك"],b4p:["What you get wrong or guess returns until it sticks.","ما تخطئ فيه أو تخمّنه يعود حتى يرسخ."],b5:ACC?["50 revision cards and the ICF Code in 14 situations","٥٠ بطاقة مراجعة ومدونة ICF في ١٤ موقفاً"]:["46 revision cards and the ICF Code in 14 situations","٤٦ بطاقة مراجعة ومدونة ICF في ١٤ موقفاً"],b5p:["For the ten minutes between sessions.","للدقائق العشر بين جلسة وأخرى."],b6:["English and Arabic, on any device","بالإنجليزية والعربية، على أي جهاز"],b6p:["Switch language on any question. Works offline once it’s on your phone.","بدّل اللغة في أي سؤال. ويعمل دون اتصال بعد إضافته إلى هاتفك."],
bRt:["A retake costs $105. This is one payment for 60 days.","إعادة الاختبار تكلّف ١٠٥ دولارات. وهذه دفعة واحدة لمدة ٦٠ يوماً."],bSee:["Inside the app","من داخل التطبيق"],
apT:["Put CoachReady on your phone","ضع CoachReady على هاتفك"],apP:["It opens like any other app, full screen, from your home screen. Free to add.","يفتح مثل أي تطبيق، بملء الشاشة، من شاشتك الرئيسية. وإضافته مجانية."],apPb:["Your full access goes with it, and it opens without a connection too.","ينتقل وصولك الكامل معه، ويفتح أيضاً دون اتصال."],apB:["Get the app","احصل على التطبيق"],apOk:["Done. Look for CoachReady among your apps.","تم. ابحث عن CoachReady بين تطبيقاتك."],pdC:["Checking your payment…","نتحقق من دفعتك…"],pdQ:["Paid and still locked? Check again","دفعت وما زال مغلقاً؟ تحقق مجدداً"],pdN:["We can’t see the payment yet. If you’ve paid, wait a minute and check again.","لم تظهر الدفعة بعد. إن كنت قد دفعت فانتظر دقيقة ثم تحقق مجدداً."],okR:["Paid from inside the app? Go back to it, press “Already paid? Restore access”, and enter your email and the last 4 digits of your card.","هل دفعت من داخل التطبيق؟ عد إليه، واضغط على «دفعت سابقاً؟ استعد وصولك»، ثم أدخل بريدك وآخر ٤ أرقام من بطاقتك."],okA:["Paid from inside the app? You can close this window. The app unlocks by itself.","هل دفعت من داخل التطبيق؟ يمكنك إغلاق هذه النافذة، وسيُفتح التطبيق تلقائياً."],ncT:["We couldn’t open your access yet","لم نتمكن من فتح وصولك بعد"],ncP:["If you’ve just paid, your payment is safe. It can take a minute to reach us, so try again shortly. Keep this page open.","إن كنت قد دفعت للتو فدفعتك محفوظة. وقد يستغرق وصولها إلينا دقيقة، فحاول مجدداً بعد قليل وأبقِ هذه الصفحة مفتوحة."],ncM:["Still stuck? Write to us from the email you paid with:","ما زالت المشكلة قائمة؟ راسلنا من البريد الذي دفعت به:"],clT:["Before you close","قبل أن تغلق"],clP:["What's one thing you'd tell another coach from this session? Recalling it now is what makes it stick.","ما الشيء الوحيد الذي ستخبر به كوتش آخر من هذه الجلسة؟ استذكاره الآن هو ما يثبّته."],clS:["Save to my notebook","احفظ في دفتري"],clD:["Saved to your notebook","حُفظ في دفترك"],coming:["Due by tomorrow: {a}. Later this week: {b}.","المستحق حتى الغد: {a}. ولاحقاً هذا الأسبوع: {b}."],
mtT:["How this helps you remember","كيف يساعدك هذا على التذكّر"],mtP:["The four ideas the app is built on, and where they come from.","الأفكار الأربع التي بُني عليها التطبيق، ومصدرها."],lvl:["Level","المستوى"],lvE:["Exam level","مستوى الاختبار"],lvB:["Basics","الأساسيات"],errT:["Why you miss","لماذا تخطئ"],
today:["Today","اليوم"],practice:["Practice","تدريب"],exams:["Exams","اختبارات"],cards:["Cards","بطاقات"],guide:["Guide","الدليل"],lang:["العربية","English"],
c0:["ICF standards and exam knowledge","معايير ICF ومعلومات الاختبار"],c1:["Ethical practice","الممارسة الأخلاقية"],c2:["Coaching mindset","عقلية الكوتشينج"],c3:["Agreements","الاتفاقيات"],c4:["Trust and safety","الثقة والأمان"],c5:["Presence","الحضور"],c6:["Active listening","الإنصات الفعّال"],c7:["Evoking awareness","استحضار الوعي"],c8:["Client growth","نمو العميل"],eth:["Code of Ethics","مدونة الأخلاقيات"],def:["Definition and boundaries","تعريف الكوتشينج وحدوده"],
prodName:ACC?["ACC Exam","اختبار ACC"]:["PCC-MCC Exam","اختبار PCC-MCC"],
nextBase:["Find your starting point","اعرف نقطة بدايتك"],nextBaseP:["20 questions across every topic. We'll show you where to spend your time.","٢٠ سؤالاً من كل الموضوعات، ثم نريك أين تصرف وقتك."],
nextFix:["Fix what you missed","عالج ما أخطأت فيه"],nextFixP:["{n} waiting. Get each one right and it leaves the list.","{n} في الانتظار. أجب عن كل منها إجابة صحيحة لتخرج من القائمة."],
nextWeak:["Work on {t}","اعمل على {t}"],nextWeakP:["Your lowest topic at {p}. 10 questions now.","أضعف موضوع لديك بنسبة {p}. ١٠ أسئلة الآن."],nextNewP:["You haven't tried this topic yet. 10 questions now.","لم تجرّب هذا الموضوع بعد. ١٠ أسئلة الآن."],
nextExam:["Sit Exam {n}","ادخل الاختبار {n}"],nextExamP:["You're scoring well by topic. Try the full length, timed.","نتائجك جيدة في الموضوعات. جرّب الطول الكامل بالوقت."],
nextRes:["Pick up where you stopped","أكمل من حيث توقفت"],nextResP:["Your timed exam is still running.","ما زال وقت اختبارك جارياً."],
nextFree:["Try 5 questions, free","جرّب ٥ أسئلة مجاناً"],nextFreeP:["See how the questions and explanations work. No sign-up.","شاهد كيف تعمل الأسئلة والشروح. دون تسجيل."],
start:["Start","ابدأ"],resume:["Resume","أكمل"],
ready:["Practice readiness","الجاهزية التدريبية"],readyNo:["Answer {n} to see it","أجب عن {n} لتظهر"],readyA:["Keep building. Cover more topics.","واصل البناء وغطِّ موضوعات أكثر."],readyB:["Getting close. Close the gaps below.","اقتربت. عالج الفجوات أدناه."],readyC:["Strong. Keep it steady with full exams.","مستوى قوي. ثبّته بالاختبارات الكاملة."],readyNote:["Our estimate from your accuracy and how much you've covered. Not an ICF score.","تقديرنا من دقة إجاباتك ومقدار ما غطيته. ليست درجة من ICF."],
examDate:["When is your exam?","متى اختبارك؟"],daysTo:["{w} to your exam","{w} على اختبارك"],dayIs:["Exam day. You've got this.","يوم الاختبار. بالتوفيق."],change:["Change","تغيير"],setDate:["Set date","حدّد التاريخ"],
plan3:["Today","اليوم"],tCards:["Review {n}","راجع {n}"],tCardsP:["About 5 minutes","نحو ٥ دقائق"],tRead:["Read one ethics situation","اقرأ موقفاً أخلاقياً"],tReadP:["About 2 minutes","نحو دقيقتين"],tSet:["10-question set","مجموعة من ١٠ أسئلة"],tSetP:["About 12 minutes","نحو ١٢ دقيقة"],go:["Go","ابدأ"],
week:["This week","هذا الأسبوع"],answered:["answered","أُجيب عنها"],accuracy:["correct","صحيحة"],covered:["of the bank","من البنك"],
skills:["Your topics","موضوعاتك"],skillsP:["Tap a topic to practise it.","اضغط على موضوع للتدرّب عليه."],notYet:["Not tried yet","لم تُجرَّب بعد"],
buildT:["Build a practice set","كوّن مجموعة تدريب"],buildP:["Answers and explanations after each question. No timer.","الإجابة والشرح بعد كل سؤال، ودون وقت."],topics:["Topics","الموضوعات"],all:["All topics","كل الموضوعات"],which:["Which questions","أيّ أسئلة"],sAll:["Any","أيّ سؤال"],sNew:["New","جديدة"],sMiss:["Missed","أخطأت فيها"],sSaved:["Saved","محفوظة"],howMany:["How many","كم سؤالاً"],type:["Question type","نوع السؤال"],tAll:["Both","كلاهما"],tS:["Scenarios","سيناريوهات"],tK:["Knowledge","معرفية"],
startN:["Start {n}","ابدأ {n}"],none:["Nothing here yet. Change the filters.","لا شيء هنا بعد. غيّر الخيارات."],
exT:["Full exams","الاختبارات الكاملة"],exP:ACC?["Three exams of 60 questions, weighted like the real one. No question repeats between them.","ثلاثة اختبارات من ٦٠ سؤالاً بأوزان الاختبار الحقيقي، ولا يتكرر سؤال بينها."]:["Three exams of 80 items in the real four parts. No question repeats between them.","ثلاثة اختبارات من ٨٠ سؤالاً بأجزاء الاختبار الأربعة، ولا يتكرر سؤال بينها."],
examN:["Exam {n}","الاختبار {n}"],notTaken:["Not taken","لم تبدأه بعد"],best:["Best {p}","الأفضل {p}"],takeIt:["Start exam","ابدأ الاختبار"],again:["Take again","أعد الاختبار"],quick:["Quick mock","اختبار سريع"],quickP:ACC?["30 random questions in 39 minutes, one real section.","٣٠ سؤالاً عشوائياً في ٣٩ دقيقة، كقسم حقيقي."]:["40 random items in 66 minutes, half the real exam.","٤٠ سؤالاً عشوائياً في ٦٦ دقيقة، نصف الاختبار الحقيقي."],trend:["Your timed scores","درجاتك بالوقت"],min:["min","د"],brk:["break","راحة"],
cardsT:["Revision cards","بطاقات المراجعة"],cardsP:["A moment from a session. What would you do? Cards you miss come back today.","موقف من جلسة. ماذا ستفعل؟ والبطاقات التي لا تعرفها تعود اليوم."],due:["{n} due","{n} مستحقة"],doneD:["All done for today","انتهيت لليوم"],reviewDue:["Review cards due today","راجع بطاقات اليوم"],d_comp:["Competencies","الكفاءات"],d_code:["Code of Ethics","مدونة الأخلاقيات"],d_def:["Definitions","التعريفات"],d_exam:["Exam facts","معلومات الاختبار"],flip:["Say your answer first. Then tap.","قل إجابتك أولاً، ثم اضغط."],missed:["Missed it","لم أعرفها"],knew:["Knew it","عرفتها"],deckEnd:["Done. Good work.","انتهيت. أحسنت."],deckEndP:["You knew {a} of {b}.","عرفت {a} من {b}."],studyAll:["Go through the whole deck","راجع المجموعة كاملة"],
gCode:["The ICF Code in 14 situations","مدونة ICF في ١٤ موقفاً"],gCodeP:["Real moments, what the Code says, and the trap in the exam.","مواقف واقعية، وما تقوله المدونة، وفخ الاختبار."],gExam:["How the exam works","كيف يعمل الاختبار"],gExamP:["Format, pace, scoring, and five rules to work by.","الصيغة والإيقاع والتصحيح، وخمس قواعد تعمل بها."],sofar:["So far","حتى الآن"],leaveBa:["Basics sets aren't kept. You can start a new one any time.","لا تُحفظ مجموعات الأساسيات. يمكنك بدء مجموعة جديدة في أي وقت."],noDateV:["The full app builds this around your exam date and the time you have.","يبني التطبيق الكامل هذه الخطة وفق تاريخ اختبارك والوقت المتاح لك."],gPlan:["Your study plan","خطة مذاكرتك"],gPlanP:["Built around your exam date and the time you have.","مبنية على تاريخ اختبارك والوقت المتاح لك."],guideT:["Study guide","دليل المذاكرة"],
values:["The four core values","القيم الجوهرية الأربع"],codeMap:["The Code on one page","المدونة في صفحة واحدة"],sits:["14 situations","١٤ موقفاً"],trap:["Exam trap:","فخ الاختبار:"],changed:["2020 and 2025: what changed","٢٠٢٠ و٢٠٢٥: ما الذي تغيّر"],fmt:["Format","الصيغة"],pace:["Pace","الإيقاع"],sj:["How scenarios score","كيف تُحسب السيناريوهات"],rules:["Five rules to work by","خمس قواعد تعمل بها"],traps:["Common traps","فخاخ شائعة"],back:["Back","رجوع"],planD:["{a} of {b} done","أُنجز {a} من {b}"],
qOf:["{a} of {b}","{a} من {b}"],part:["Part {a} of {b}","الجزء {a} من {b}"],scen:["Scenario","سيناريو"],know:["Knowledge","معرفي"],pick1:["Choose the best answer","اختر الإجابة الأفضل"],stM:["Tap the most effective","اضغط على الأكثر فاعلية"],stL:["Now the least effective","والآن الأقل فاعلية"],most:["Most effective","الأكثر فاعلية"],least:["Least effective","الأقل فاعلية"],yourM:["You chose this as most effective","اخترتها الأكثر فاعلية"],yourL:["You chose this as least effective","اخترتها الأقل فاعلية"],yours:["Your answer","إجابتك"],
check:["Check answer","تحقق من الإجابة"],next:["Next","التالي"],prev:["Back","السابق"],finish:["See results","شاهد النتيجة"],submit:["Submit exam","سلّم الاختبار"],endPart:["Finish this part","أنهِ هذا الجزء"],right:["Correct","إجابة صحيحة"],half:["Half right","نصف صحيحة"],wrong:["Not this time","ليست هذه المرة"],
mapT:["Questions","الأسئلة"],mapP:["Filled is answered. A dot is flagged.","المملوء مُجاب عنه، والنقطة تعني علامة."],flag:["Flag","علامة"],saveQ:["Save","حفظ"],exit:["Leave","خروج"],
leaveT:["Leave this exam?","هل تريد مغادرة الاختبار؟"],leaveP:["Your answers are kept, but the clock keeps running.","تُحفظ إجاباتك، لكن الوقت يستمر."],leaveY:["Leave for now","غادر الآن"],discard:["End and discard","إنهاء دون حفظ"],stay:["Keep going","تابع"],leaveS:["Leave this set?","هل تريد مغادرة المجموعة؟"],leaveSP:["What you've checked so far is saved.","حُفظ كل ما تحققت منه حتى الآن."],leaveB:["Leave","غادر"],
subT:["Submit now?","هل تريد التسليم الآن؟"],subP:["{n} still unanswered. Wrong answers cost nothing, so it's worth guessing.","{n} دون إجابة. الإجابة الخاطئة لا تخصم شيئاً، فالتخمين يستحق."],
timeUp:["Time's up","انتهى الوقت"],partUp:["Part {a} is finished. Part {b} has started.","انتهى الجزء {a} وبدأ الجزء {b}."],brkT:["Halfway. Take a break.","منتصف الطريق. خذ استراحة."],brkP:["Up to 10 minutes. You can't go back to the questions before the break.","حتى ١٠ دقائق. لا يمكنك العودة إلى الأسئلة التي سبقت الاستراحة."],brkGo:["Continue the exam","تابع الاختبار"],
rG:["Above our practice target","أعلى من هدفنا التدريبي"],rA:["Close. A few gaps left.","اقتربت. بقيت فجوات قليلة."],rR:["Not there yet. Start with the topics below","لم تصل بعد. ابدأ بالموضوعات أدناه"],rF:["A short set, so treat it as a rough guide","مجموعة قصيرة، فاعتبرها مؤشراً تقريبياً"],target:["The line marks 80%, our practice target. ICF uses its own scale, with a pass at 460 of 600.","الخط عند ٨٠٪، وهو هدفنا التدريبي. تستخدم ICF مقياسها الخاص، والنجاح عند ٤٦٠ من ٦٠٠."],pts:["points","نقطة"],perQ:["per question","لكل سؤال"],toFix:["to fix","للمعالجة"],fixNow:["Practise what you missed","تدرّب على ما أخطأت فيه"],byTopic:["By topic","حسب الموضوع"],review:["Review","المراجعة"],fMiss:["Missed","الأخطاء"],fAll:["All","الكل"],fFlag:["Flagged","المعلّمة"],home:["Back to today","العودة إلى اليوم"],newSet:["Another set","مجموعة أخرى"],allRight:["You got every one right.","أجبت عنها كلها إجابة صحيحة."],
lockT:["Unlock everything for 60 days","افتح كل شيء لمدة ٦٠ يوماً"],l1:["{q} at exam level, with a reason for every option","{q} بمستوى الاختبار، مع سبب لكل خيار"],l2:["Three full timed exams","ثلاثة اختبارات كاملة بالوقت"],l3:["A study plan timed to your exam date, with what you miss coming back until it sticks","خطة مذاكرة وفق تاريخ اختبارك، وما تخطئ فيه يعود حتى يرسخ"],l4:ACC?["50 revision cards","٥٠ بطاقة مراجعة"]:["46 revision cards","٤٦ بطاقة مراجعة"],buy:["Get full access","احصل على الوصول الكامل"],soon:["Opening soon","يُفتح قريباً"],final:["One payment, no subscription. All sales are final, so try the free questions first.","دفعة واحدة دون اشتراك. جميع المبيعات نهائية، لذا جرّب الأسئلة المجانية أولاً."],paid:["Already paid? Restore access","دفعت سابقاً؟ استعد وصولك"],lockTab:["This is part of full access.","هذا جزء من الوصول الكامل."],tryCards:["Try 6 cards, free","جرّب ٦ بطاقات مجاناً"],
rsT:["Restore access","استعادة الوصول"],rsP:["Your checkout email and the last 4 digits of the card you paid with. Paid another way? Email hisham@hishamelsaied.com.","بريدك عند الدفع وآخر ٤ أرقام من البطاقة التي دفعت بها. إن دفعت بطريقة أخرى فراسلنا على hisham@hishamelsaied.com."],l4d:["Last 4 digits","آخر ٤ أرقام"],rsB:["Restore","استعادة"],close:["Close","إغلاق"],rsNone:["Those details don't match an active purchase.","هذه البيانات لا تطابق عملية شراء فعّالة."],rsMany:["Too many tries. Wait an hour.","محاولات كثيرة. انتظر ساعة."],rsLim:["This purchase has reached its device limit. Email hisham@hishamelsaied.com.","وصل الشراء إلى حد الأجهزة. راسل hisham@hishamelsaied.com."],rsOk:["Access restored","تمت استعادة الوصول"],
okT:["You're in","تم فتح وصولك"],okP:["Save this private link. It opens your access on another device.","احفظ هذا الرابط الخاص، فهو يفتح وصولك على جهاز آخر."],copy:["Copy link","انسخ الرابط"],copied:["Copied","تم النسخ"],err:["Something went wrong. Try again, or email hisham@hishamelsaied.com.","حدث خطأ. حاول مجدداً أو راسل hisham@hishamelsaied.com."],notPaid:["We can't see the payment yet.","لم يظهر الدفع بعد. حدّث الصفحة بعد دقيقة."],expd:["Your 60 days have ended.","انتهت أيامك الستون."],load:["Loading…","جارٍ التحميل…"],until:["Access until {d}","الوصول حتى {d}"],
foot:["Independent practice. Not affiliated with or endorsed by ICF. These are original practice questions, not real exam items.","تدريب مستقل، غير تابع لـ ICF ولا معتمد منها. الأسئلة تدريبية أصلية وليست من الاختبار الحقيقي."],savedOk:["Saved. Find it under Practice, Saved.","حُفظ. تجده في التدريب، ضمن المحفوظة."]};
const ar=()=>L==="ar",N=x=>ar()?String(x).replace(/\d/g,d=>"٠١٢٣٤٥٦٧٨٩"[d]).replace(/\./g,"٫"):String(x),P=x=>ar()?N(x)+"٪":x+"%";
const t=(k,v)=>{let s=W[k]?W[k][ar()?1:0]:k;for(const x in v||{})s=s.split("{"+x+"}").join(typeof v[x]==="number"?N(v[x]):v[x]);return s};
const pl=(n,en,one,two,few,many)=>ar()?(n===0?"لا "+few:n===1?one:n===2?two:N(n)+" "+(n%100>=3&&n%100<=10?few:many)):n+" "+en+(n===1?"":"s");
const QN=n=>pl(n,"question","سؤال واحد","سؤالان","أسئلة","سؤالاً"),CN=n=>pl(n,"card","بطاقة واحدة","بطاقتين","بطاقات","بطاقة"),QG=n=>pl(n,"question","سؤال واحد","سؤالين","أسئلة","سؤالاً"),MN=n=>pl(n,"minute","دقيقة واحدة","دقيقتين","دقائق","دقيقة"),DW=n=>ar()?(n>=3&&n%100>=3&&n%100<=10?"أيام":n<3||n%100<3?"يوم":"يوماً"):n===1?"day":"days";
const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c])),X=p=>esc(p[ar()?1:0]);
const shuf=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const day=(d=new Date())=>d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0");
const LET=()=>ar()?["أ","ب","ج","د"]:["A","B","C","D"];
const I={phone:'<rect x="6" y="2.5" width="12" height="19" rx="3"/><path d="M12 6.500v6M9.500 10.200 12 12.700l2.500-2.500M10.500 18.500h3"/>',today:'<path d="M4 11.5 12 5l8 6.5V19a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 4 19z"/><path d="M9.5 20.5V14h5v6.5"/>',practice:'<path d="M4 20.5 5 16 16.5 4.5a2 2 0 0 1 3 3L8 19z"/>',exams:'<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2M9.5 2.5h5"/>',cards:'<rect x="3.5" y="7.5" width="13" height="13" rx="2.5"/><path d="M8 4h10a2.5 2.5 0 0 1 2.5 2.5V16"/>',guide:'<path d="M12 6.5C10 5 7 4.5 4 5v14c3-.5 6 0 8 1.500 2-1.500 5-2 8-1.500V5c-3-.5-6 0-8 1.500zM12 6.500v14"/>',x:'<path d="M6 6l12 12M18 6 6 18"/>',flag:'<path d="M6 21V4h11l-2 4 2 4H6"/>',save:'<path d="M7 4h10v16l-5-4-5 4z"/>',map:'<rect x="4" y="4" width="6" height="6" rx="1.500"/><rect x="14" y="4" width="6" height="6" rx="1.500"/><rect x="4" y="14" width="6" height="6" rx="1.500"/><rect x="14" y="14" width="6" height="6" rx="1.500"/>',tick:'<path d="M5 12.500 10 17.500 19.500 7"/>',down:'<path d="m6 9 6 6 6-6"/>'};
const ic=n=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${I[n]}</svg>`;
const LOGO=`<svg viewBox="0 0 28 28" aria-hidden="true"><rect width="28" height="28" rx="8" fill="var(--a)"/><path d="M7.500 14.800 12 19l8.500-10" fill="none" stroke="var(--aink)" stroke-width="3.200" stroke-linecap="round" stroke-linejoin="round"/></svg>`;

/* ---------- access and data ---------- */
const has=()=>C.preview?!C.visitor:!!(S.access&&S.access.token&&S.access.exp*1000>Date.now());
const get=f=>fetch(C.base+f,{cache:"no-cache"}).then(r=>{if(!r.ok)throw 0;return r});
const b64=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
async function loadBank(){
  if(BANK)return;
  let d;
  if(C.preview)d=await(await get("data/"+LV+".json")).json();
  else{
    const [k,b]=await Promise.all([fetch(C.api+"/key?lv="+LV,{headers:{Authorization:"Bearer "+S.access.token}}).then(async r=>{const j=await r.json();if(!r.ok)throw j;return j}).catch(e=>{if(S.access.k&&(!e||!e.error||e.error==="server_error"))return{key:S.access.k};throw e}),get(LV+".bin").then(r=>r.text())]);
    if(k.exp){S.access.exp=k.exp;S.access.k=k.key;save()}if(A.keep)A.keep(C.base+LV+".bin");
    const raw=b64(b.trim()),key=await crypto.subtle.importKey("raw",b64(k.key),"AES-GCM",false,["decrypt"]);
    d=JSON.parse(new TextDecoder().decode(await crypto.subtle.decrypt({name:"AES-GCM",iv:raw.slice(0,12)},key,raw.slice(12))));
  }
  BANK=d.items.filter(i=>i.df!==1);WARM=d.items.filter(i=>i.df===1);CARDS=d.cards;
}
const loadGuide=async()=>{if(!GUIDE)GUIDE=await(await get("guide.json")).json();if(!has())CARDS=GUIDE.sample[LV]};
const loadFree=async()=>{if(!FREE)FREE=(await(await get("free.json")).json()).filter(i=>i.lv===LV);return FREE};
const area=i=>ACC&&i.d!=="comp"?i.d:"c"+i.c;
const AREAS=ACC?["eth","def","c1","c2","c3","c4","c5","c6","c7","c8"]:["c1","c2","c3","c4","c5","c6","c7","c8","c0"];
const WT=a=>ACC?(a==="eth"||a==="def"?.3:.05):(a==="c0"?0:.125);

/* ---------- progress ---------- */
const max=i=>i.t==="s"?2:1;
const score=x=>x.it.t==="s"?(x.m===x.it.b?1:0)+(x.l===x.it.w?1:0):(x.m===x.it.a?1:0);
const add=(n,b)=>{const d=b?new Date(b+"T12:00"):new Date();d.setDate(d.getDate()+n);return day(d)};
const left=()=>{if(!S.date)return null;const n=Math.round((new Date(S.date+"T12:00")-new Date(day()+"T12:00"))/864e5);return n<0?null:n};
/* spacing: the first gap is about 15% of the time left to the exam, then each gap doubles the last; a miss or a guess returns tomorrow; nothing is set for after the exam */
function gap(st,prev){const D=left(),h=D||30,base=Math.min(12,Math.max(1,Math.round(h*.15))),g=st<=1?base:prev?prev*2:base*Math.pow(2,st-1);return D===null?g:Math.max(1,Math.min(g,D-1))}
function record(x){const s=S.q[x.it.id]||{n:0,r:0,s:0},d=day(),ok=score(x)===max(x.it);s.n++;s.r=score(x)/max(x.it);if(x.cf!==undefined)s.cf=x.cf;else delete s.cf;
  if(!ok){s.s=0;s.g=0;s.md=d;s.d=add(1);note(x.it)}else if(x.cf===0||s.md===d){if(x.cf===0)s.md=d;s.s=s.s||0;s.d=add(1)}else{if(s.ld!==d||!s.s)s.s=(s.s||0)+1;s.g=gap(s.s,s.ld===d?0:s.g);s.d=add(s.g)}
  s.ld=d;S.q[x.it.id]=s;S.days[d]=(S.days[d]||0)+1;if(x.cf!==undefined){S.cal=S.cal||[[0,0],[0,0],[0,0]];S.cal[x.cf][0]++;if(ok)S.cal[x.cf][1]++}}
/* a new exam date pulls every later review back to the day before it */
function clampAll(){const D=left();if(D===null)return;const m=add(Math.max(1,D-1));[S.q,S.cards].forEach(o=>Object.values(o).forEach(v=>{if(v.d>m)v.d=m}))}
const note=i=>{if(i.k&&!S.pr.includes(i.id)){S.pr.unshift(i.id);S.pr=S.pr.slice(0,150)}};
const dueQ=()=>BANK.filter(i=>{const s=S.q[i.id];return s&&(s.s||0)<4&&(s.d||"")<=day()});
const blind=()=>BANK.filter(i=>{const s=S.q[i.id];return s&&s.r<1&&s.cf===2});
const when=d=>{const n=Math.round((new Date(d+"T12:00")-new Date(day()+"T12:00"))/864e5);return n<=1?t("tmr"):t("inD",{n:pl(n,"day","يوم","يومين","أيام","يوماً")})};
/* daily session: recall first, then new items from the weakest topics, never two of a topic in a row */
const size=()=>Math.max(6,Math.round((S.min||20)/(ACC?1.4:1.9)));
const share=()=>{const D=left();return D!==null&&D<=3?1:D!==null&&D<=14?.8:.6};
function build(){const n=size(),bl=new Set(blind().map(i=>i.id)),pr=i=>bl.has(i.id)?0:!S.q[i.id].s?1:2,all=shuf(dueQ()).sort((a,b)=>pr(a)-pr(b)),sh=share();let du=all.slice(0,Math.ceil(n*sh));
  const nw=sh===1?[]:PR().filter(i=>!S.q[i.id]).map(i=>{const a=areaStat(area(i));return[(a.p===null?.3:a.p/100)-WT(area(i))*1.5+Math.random()*.55,i]}).sort((a,b)=>a[0]-b[0]).slice(0,n-du.length).map(x=>x[1]);
  if(du.length+nw.length<n)du=all.slice(0,n-nw.length);
  if(du.length+nw.length<Math.min(n,6)){const have=new Set(du.concat(nw));du=du.concat(BANK.filter(i=>S.q[i.id]&&!have.has(i)).sort((a,b)=>(S.q[a.id].s||0)-(S.q[b.id].s||0)||S.q[a.id].r-S.q[b.id].r).slice(0,n-du.length-nw.length))}
  let items=du.concat(nw);if(!items.length)items=mix(n);return{du,nw,items:weave(items)}}
function weave(l){const by={};shuf(l).forEach(i=>(by[area(i)]=by[area(i)]||[]).push(i));const o=[];let p="";while(o.length<l.length){const k=Object.keys(by).filter(a=>by[a].length).sort((a,b)=>by[b].length-by[a].length);const a=k.find(z=>z!==p)||k[0];o.push(by[a].pop());p=a}return o}
const wkExam=()=>{const D=left();return D!==null&&D<=14&&D>3&&!S.hist.some(h=>h.ex&&h.d>=add(-6))};
function runSession(){const b=build();start({mode:"day",items:b.items})}
const open3=()=>S.hist.some(h=>h.ex===3),PR=()=>open3()?BANK:BANK.filter(i=>i.ex!==3);
const missed=()=>BANK.filter(i=>S.q[i.id]&&S.q[i.id].r<1);
function areaStat(a){const l=BANK.filter(i=>area(i)===a),s=l.filter(i=>S.q[i.id]);return{n:l.length,seen:s.length,p:s.length?Math.round(s.reduce((z,i)=>z+S.q[i.id].r,0)/s.length*100):null}}
function readiness(){if(BANK.filter(i=>S.q[i.id]).length<20)return null;let r=0;AREAS.forEach(a=>{const s=areaStat(a);if(s.p!==null)r+=WT(a)*s.p*(.5+.5*Math.min(1,s.seen/(s.n*.5)))});return Math.round(r)}
const due=()=>CARDS.filter(c=>{const s=S.cards[c.id];return !s||s.d<=day()});
const col=p=>p>=80?"hi":p>=60?"mi":"lo";
const tick=k=>{const d=day();S.done={[d]:S.done[d]||{}};S.done[d][k]=1;save()},ticked=k=>S.done[day()]&&S.done[day()][k];

/* ---------- shell ---------- */
function setLang(l){L=l;S.lang=l;save();try{localStorage.setItem("coachready.lang",l)}catch(e){}document.documentElement.lang=l;document.documentElement.dir=l==="ar"?"rtl":"ltr"}
function frame(html,cls){
  app.innerHTML=`<div class="shell"><header class="top"><a class="logo" href="${ar()?C.homeAr:C.home}" aria-label="CoachReady ${LV.toUpperCase()}">${LOGO}<span>CoachReady</span><em>${LV.toUpperCase()}</em></a><span class="sp"></span><button id="lg">${t("lang")}</button></header>
  <nav class="nav" aria-label="CoachReady">${["today","practice","exams","cards","guide"].map(k=>`<button data-tab="${k}" class="${TAB===k?"on":""}"${TAB===k?' aria-current="page"':""}>${ic(k)}<span>${t(k)}</span></button>`).join("")}</nav>
  <main class="${cls||""}">${html}</main></div>`;
  $("#lg").onclick=()=>{setLang(ar()?"en":"ar");VIEW()};
  $$("[data-tab]").forEach(b=>b.onclick=()=>tab(b.dataset.tab));
}
const on=(s,f)=>$$(s).forEach(b=>b.onclick=e=>f(b,e));
function toast(m){$$(".toast").forEach(x=>x.remove());const d=document.createElement("div");d.className="toast";d.setAttribute("role","status");d.textContent=m;document.body.append(d);setTimeout(()=>d.remove(),3800)}
let DF=null;
function dialog(html){closeD();DF=document.activeElement;const d=document.createElement("div");d.className="dlg";d.setAttribute("role","dialog");d.setAttribute("aria-modal","true");d.innerHTML=`<div>${html}</div>`;const h=d.querySelector("h2");if(h){h.id="dt";d.setAttribute("aria-labelledby","dt")}
  d.onclick=e=>{if(e.target===d||e.target.closest("[data-x]"))closeD()};d.onkeydown=e=>{if(e.key==="Escape"){e.stopPropagation();return closeD()}if(e.key!=="Tab")return;const l=[...d.querySelectorAll("input,button,a")].filter(x=>!x.disabled),i=l.indexOf(document.activeElement);if(e.shiftKey&&i<=0){e.preventDefault();l[l.length-1].focus()}else if(!e.shiftKey&&i===l.length-1){e.preventDefault();l[0].focus()}};
  document.body.append(d);app.inert=true;const f=d.querySelector("input,button");if(f)f.focus()}
const closeD=()=>{const l=$$(".dlg");if(!l.length)return;l.forEach(x=>x.remove());app.inert=false;if(DF&&DF.isConnected)DF.focus({preventScroll:true})};
/* a second tap in the same place must not skip a screen */
let HOLD=0;document.addEventListener("click",e=>{if(Date.now()-HOLD<(window.__hold===undefined?380:window.__hold)&&e.target.closest(".run #nxt,.run #prv,.run #end,.run [data-cf],.run [data-o]")){e.stopPropagation();e.preventDefault()}},true);
/* phone back button: closes a dialog, asks before leaving a question, or returns to the tab */
let SKIP=false;const sub=()=>{try{if(!(history.state&&history.state.s))history.pushState({s:1},"")}catch(e){}};
addEventListener("popstate",()=>{if(SKIP){SKIP=false;return}if($(".dlg")){closeD();sub();return}if(RUN&&!RUN.res){sub();if(!RUN.brk)leave();return}RUN=null;tab(TAB)});
async function tab(k){
  TAB=k;VIEW=()=>tab(k);window.scrollTo(0,0);try{if(history.state&&history.state.s){SKIP=true;history.back()}}catch(e){}
  try{
    if(has())await loadBank();await loadGuide();
    ({today,practice:practiceT,exams:examsT,cards:cardsT,guide:guideT})[k]();
  }catch(e){
    if(e&&(e.error==="expired"||e.error==="no_access")){S.dead=S.access&&S.access.token;delete S.access;save();toast(t(e.error==="expired"?"expd":"err"));return tab(k)}
    frame(`<p class="lede">${t("err")}</p><button class="btn p" id="ry">${t("retry")}</button>`);$("#ry").onclick=()=>tab(k);
  }
}
const foot=()=>`<p class="foot">${t("foot")}${has()&&S.access?"<br>"+t("until",{d:fmtD(S.access.exp*1000)}):""}</p>`;
const fmtD=ms=>new Date(ms).toLocaleDateString(ar()?"ar-AE-u-nu-arab":"en-GB",{day:"numeric",month:"long",year:"numeric"});
function lock(){return `<section class="lock"><h2 style="font-size:23px">${t("lockT")}</h2><ul class="ben">${["b1","b2","b3","b4","b5","b6"].map(k=>`<li>${ic("tick")}<span><b>${t(k,{q:QN(C.ct.Q)})}</b>${t(k+"p")}</span></li>`).join("")}</ul><p class="sh">${t("bSee")}</p><div class="shots" tabindex="0" role="group" aria-label="${t("bSee")}">${["today","why","sure","code"].map(k=>`<img src="${C.base}assets/shots/${LV}-${k}-${ar()?"ar":"en"}.webp" width="780" height="1520" loading="lazy" alt="">`).join("")}</div><div class="pr">${C.price}</div><p class="mut" style="margin-top:-6px">${t("bRt")}</p>${C.buy?`<a class="btn a w" id="by" href="${C.buy}"${C.preview?` target="_blank" rel="noopener"`:""}>${t("buy")}</a>`:`<button class="btn a w" disabled>${t("soon")}</button>`}<p class="mut">${t("final")} <a href="${C.base}terms/${ar()?"ar/":""}${C.preview?"index.html":""}" style="text-decoration:underline">${ar()?"الشروط والخصوصية":"Terms and privacy"}</a></p><button class="mut" id="rs" style="text-decoration:underline;padding:6px 0">${t("paid")}</button>${S.pend&&C.ref?`<button class="btn o w" id="pc">${t("pdQ")}</button>`:""}</section>`}
const bindLock=()=>{LOCKED=!has();if($("#rs"))$("#rs").onclick=restore;if($("#pc"))$("#pc").onclick=()=>checkPend(true);
  const b=$("#by");if(b&&!C.preview)b.onclick=()=>{const r=[...crypto.getRandomValues(new Uint8Array(16))].map(x=>x.toString(16).padStart(2,"0")).join("");S.pend={r,t:Date.now(),old:S.pend&&Date.now()-S.pend.t<864e5?S.pend.r:0};save();b.href=C.buy+"?client_reference_id="+r+"&locale="+(ar()?"ar":"en")}};
/* ---------- the app on the phone ---------- */
const A=window.APP||{on:true,ready:()=>false,change(){},steps:()=>[]};
const appCard=()=>A.on||C.preview?"":`<section class="card app"><div><h2>${t("apT")}</h2><p class="mut">${t(has()?"apPb":"apP")}</p></div><button class="btn p" id="ap">${ic("phone")}${t("apB")}</button></section>`;
const bindApp=()=>{$$("#ap").forEach(b=>b.onclick=getApp)};
async function getApp(){const r=await A.ask();if(r===true){closeD();return toast(t("apOk"))}if(r===false)return;
  if(A.ios)try{history.replaceState(history.state,"",location.pathname+"?app=1&lang="+L+(has()&&S.access?"&k="+S.access.token:""))}catch(e){}
  dialog(`<h2>${t("apT")}</h2><ol class="how">${A.steps().map(x=>`<li>${x}</li>`).join("")}</ol><button class="btn o" data-x>${t("close")}</button>`)}
A.change(()=>{if(TAB==="today"&&!RUN&&$("#ap")&&!$(".dlg"))VIEW()});

/* ---------- today ---------- */
function nextStep(){
  const st=savedSet(),r=savedRun();if(!r&&st)return{h:t("nextSet"),p:t("nextSetP"),b:t("resume"),f:()=>resume(st)};if(r)return{h:t("nextRes"),p:t("nextResP"),b:t("resume"),f:()=>resume(r)};
  if(!has())return{h:t("nextFree"),p:t("nextFreeP"),b:t("start"),f:freeCheck};
  const seen=BANK.filter(i=>S.q[i.id]).length;
  if(seen<20)return{h:t("nextBase"),p:t("nextBaseP"),b:t("start"),f:baseline};
  if(!ticked("day")){const b=build();return{h:t("sessT"),p:t("sessP",{a:QN(b.du.length),b:N(b.items.length-b.du.length),m:MN(S.min||20)}),b:t("start"),f:()=>start({mode:"day",items:b.items})}}
  return{h:t("sessD"),p:t("sessDP",{n:QN(BANK.filter(i=>S.q[i.id]&&S.q[i.id].d<=add(1)&&(S.q[i.id].s||0)<4).length)}),b:t("more"),f:runSession};
}
const ring=(p,s)=>{const R=s/2-8,c=2*Math.PI*R;return `<div class="ring"><svg viewBox="0 0 ${s} ${s}"><circle cx="${s/2}" cy="${s/2}" r="${R}" fill="none" stroke="rgba(255,255,255,.2)" stroke-width="11"/><circle cx="${s/2}" cy="${s/2}" r="${R}" fill="none" stroke="var(--a)" stroke-width="11" stroke-linecap="round" stroke-dasharray="${c}" stroke-dashoffset="${c*(1-(p||0)/100)}" transform="rotate(-90 ${s/2} ${s/2})" ${p?"":'opacity="0"'}/></svg><span>${p===null?"–":N(p)}</span></div>`};
function today(){
  if(has()&&!S.ob&&!savedRun())return onboard();
  const n=nextStep(),own=has();
  let h=`<section class="now"><div><h1>${n.h}</h1><p class="mut" style="font-size:16px;margin:8px 0 18px">${n.p}</p><button class="btn a" id="nx">${n.b}</button></div>`;
  if(own){const r=readiness(),seen=BANK.filter(i=>S.q[i.id]).length;h+=`<div class="gauge">${ring(r,112)}<div><b>${t("ready")}</b><span class="mut">${r===null?t("readyNo",{n:QG(20-seen)}):t(r>=75&&AREAS.every(a=>!WT(a)||areaStat(a).p>=60)?"readyC":r>=50?"readyB":"readyA")+" "+t("readyNote")}</span></div></div>`}
  h+=`</section>`;
  if(own){
    const d=S.date?Math.round((new Date(S.date+"T00:00")-new Date(day()+"T00:00"))/864e5):null,du=Math.min(10,due().length);
    h+=`<div class="grid c2" style="margin-top:14px"><div class="grid"><section class="card"><h2>${t("plan3")}</h2>${S.when?`<p class="mut" style="margin:-8px 0 6px">${t("plWhen",{w:esc(S.when)})}</p>`:""}
    ${[["day",t("sessT"),t("mins",{n:MN(S.min||20)})],["cards",t("tCards",{n:CN(du||10)}),t("tCardsP")],["read",t("tRead"),t("tReadP")]].concat(wkExam()?[["exam",t("exWk"),t("exT")]]:[]).map(([k,a,b])=>`<button class="task ${ticked(k)?"dn":""}" data-task="${k}"><span class="tk">${ticked(k)?`<svg width="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3">${I.tick}</svg>`:""}</span><span><b>${a}</b><small>${b}</small></span><span class="go">${ticked(k)?"":t("go")}</span></button>`).join("")}</section>
    <section class="card"><div class="date">${d!==null&&d>=0?(d===0?`<b>${t("dayIs")}</b>`:`<span class="big">${N(d)}</span><span>${t("daysTo",{w:DW(left()||0)})}<br><span class="mut">${fmtD(new Date(S.date+"T00:00"))}</span></span>`):`<span class="mut" style="flex:1 1 160px">${t("noDate")}</span>`}<span style="flex:1"></span><button class="btn o" id="pn" style="min-height:44px;padding:8px 16px">${t("plT")}</button></div></section>
    ${appCard()}<section class="card"><h2>${t("week")}</h2>${week()}${nums()}</section>${calib()}</div><div class="grid">${memory()}
    <section class="card"><h2 style="margin-bottom:2px">${t("skills")}</h2><p class="mut" style="margin-bottom:8px">${t("skillsP")}</p>${AREAS.filter(a=>BANK.some(i=>area(i)===a)).map(a=>{const s=areaStat(a);return `<button class="sk" data-ar="${a}"><span>${t(a)}</span><span class="v ${s.p===null?"z":""}">${s.p===null?t("notYet"):P(s.p)}</span><span class="bar"><i class="${s.p===null?"":col(s.p)}" style="width:${s.p||0}%"></i></span></button>`}).join("")}</section></div></div>`;
  }else h+=`<div class="grid c2" style="margin-top:14px"><div class="grid">${appCard()}<button class="gt b" id="tc"><b>${t("tryCards")}</b><span>${t("cardsP")}</span></button><button class="gt b" data-gd="code"><b>${t("gCode")}</b><span>${t("gCodeP")}</span></button></div>${lock()}</div>`;
  frame(h+foot());
  $("#nx").onclick=n.f;bindLock();bindApp();if($("#bl"))$("#bl").onclick=()=>start({mode:"set",items:weave(blind()).slice(0,20)});on("[data-ar]",b=>topicSet(b.dataset.ar));on("[data-gd]",b=>{TAB="guide";gd(b.dataset.gd)});
  if($("#tc"))$("#tc").onclick=()=>deck(CARDS);
  on("[data-task]",b=>{const k=b.dataset.task;if(k==="exam")tab("exams");else if(k==="day")runSession();else if(k==="cards")deck((due().length?due():shuf(CARDS)).slice(0,10),"cards");else{tick("read");TAB="guide";gd("code",new Date().getDate()%14)}});
  if($("#pn"))$("#pn").onclick=()=>{TAB="guide";gd("plan")};
}
function memory(){const c=[0,0,0,0];BANK.forEach(i=>{const s=S.q[i.id];c[!s?3:s.s>=3?0:s.s>=1?1:2]++});const K=[["mSolid","var(--ok)"],["mHold","var(--p2)"],["mLearn","#d99a1c"],["mNew","#dfe3e6"]];return `<section class="card"><h2 style="margin-bottom:2px">${t("memT")}</h2><p class="mut" style="margin-bottom:14px">${t("memP")}</p><div class="mem" role="img" aria-label="${K.map((k,i)=>t(k[0])+" "+N(c[i])).join(", ")}">${K.map((k,i)=>c[i]?`<i style="flex:${c[i]};background:${k[1]}"></i>`:"").join("")}</div><div class="ml">${K.map((k,i)=>`<div><b>${N(c[i])}</b><span><i style="background:${k[1]}"></i>${t(k[0])}</span></div>`).join("")}</div></section>`}
function er(){const e=S.er||{},n=[1,2,3].reduce((a,k)=>a+(e[k]||0),0);return n<5?"":`<p style="font-weight:600;margin-top:16px">${t("errT")}</p>`+[1,2,3].filter(k=>e[k]).sort((a,b)=>e[b]-e[a]).map(k=>`<div class="sk"><span>${t("e"+k)}</span><span class="v">${P(Math.round(e[k]/n*100))}</span><span class="bar"><i style="width:${e[k]/n*100}%"></i></span></div>`).join("")}
function calib(){const c=S.cal||[[0,0],[0,0],[0,0]],n=c[0][0]+c[1][0]+c[2][0],p=i=>c[i][0]?Math.round(c[i][1]/c[i][0]*100):null,bl=blind().length;let h=`<section class="card"><h2>${t("calT")}</h2>`;if(n<15)return h+`<p class="mut">${t("calN",{n:QG(15-n)})}</p></section>`;
  h+=[[2,"calC"],[1,"calF"],[0,"calG"]].filter(k=>c[k[0]][0]).map(([i,k])=>`<div class="sk"><span>${t(k)}</span><span class="v">${P(p(i))} ${t("calR")}</span><span class="bar"><i style="width:${p(i)}%"></i></span></div>`).join("");
  const hi=c[2][0]>=5&&p(2)<80,lo=c[0][0]>=5&&p(0)>=55;return h+`<p style="font-size:15px;margin-top:8px">${t(hi?"calHi":lo?"calLo":"calOk")}</p>${er()}${bl?`<button class="btn o w" id="bl" style="margin-top:12px">${t("blind",{n:QN(bl)})}</button>`:""}</section>`}
function week(){const d=new Date(),o=[];for(let i=6;i>=0;i--){const x=new Date(d);x.setDate(d.getDate()-i);o.push(x)}return `<div class="week">${o.map((x,i)=>{const n=S.days[day(x)]||0;return `<div><i class="${n?"on":""} ${i===6?"td":""}">${n?N(n):""}</i>${x.toLocaleDateString(ar()?"ar":"en",{weekday:"narrow"}).replace("يوم ","")}</div>`}).join("")}</div>`}
function nums(){const s=BANK.filter(i=>S.q[i.id]),p=s.length?Math.round(s.reduce((z,i)=>z+S.q[i.id].r,0)/s.length*100):0;return `<p class="mut" style="margin-top:16px;font-weight:600">${t("sofar")}</p><div class="nums" style="margin-top:4px"><div><b>${N(s.length)}</b>${t("answered")}</div><div><b>${P(p)}</b>${t("accuracy")}</div><div><b>${P(Math.round(s.length/BANK.length*100))}</b>${t("covered")}</div></div>`}
/* weakest and unseen first, spread over topics */
const rank=i=>{const s=S.q[i.id],a=areaStat(area(i));return(s?(s.r<1?1:3):0)+(a.p===null?0:a.p/100)+Math.random()*.6};
const mix=n=>PR().map(i=>[rank(i),i]).sort((a,b)=>a[0]-b[0]).slice(0,n).map(x=>x[1]);
function baseline(){const o=[],by=AREAS.map(a=>shuf(PR().filter(i=>area(i)===a)));for(let k=0;o.length<20;k++)by.forEach(l=>{if(l[k]&&o.length<20)o.push(l[k])});start({mode:"set",items:shuf(o)})}
const topicSet=a=>start({mode:"set",items:PR().filter(i=>area(i)===a).map(i=>[rank(i),i]).sort((x,y)=>x[0]-y[0]).slice(0,10).map(x=>x[1])});
async function freeCheck(){try{start({mode:"free",items:await loadFree()})}catch(e){toast(t("err"))}}

function onboard(){VIEW=onboard;const o=onboard.o=onboard.o||{date:S.date||"",min:S.min||20,dpw:S.dpw||5,when:S.when||""};const seg=(k,l)=>`<div class="seg" data-ob="${k}">${l.map(([v,x])=>`<button data-v="${v}" class="${o[k]===v?"on":""}" aria-pressed="${o[k]===v}">${x}</button>`).join("")}</div>`;
  frame(`<div class="narrow"><h1>${t("obT")}</h1><p class="lede">${t("obP")}</p><div class="grid"><section class="card"><h2>${t("obDate")}</h2><div class="date"><input type="date" id="od" min="${day()}" value="${o.date}" aria-label="${t("obDate")}" style="flex:1"><button class="btn o" id="on" style="min-height:46px;padding:8px 16px">${t("obNo")}</button></div></section>
  <section class="card"><h2>${t("obMin")}</h2>${seg("min",[[10,t("mins",{n:MN(10)})],[20,t("mins",{n:MN(20)})],[30,t("mins",{n:MN(30)})],[45,t("mins",{n:MN(45)})]])}</section><section class="card"><h2>${t("obDays")}</h2>${seg("dpw",[3,4,5,6,7].map(n=>[n,N(n)]))}</section>
  <section class="card"><h2 style="font-size:17px;line-height:1.45">${t("obWhen")}</h2><input id="ow" class="tx" value="${esc(o.when)}" placeholder="${t("obWhenP")}" aria-label="${t("obWhen")}"></section><button class="btn a w" id="og">${t("obGo")}</button></div></div>`);
  const grab=()=>{o.date=$("#od").value;o.when=$("#ow").value.trim()};$$("[data-ob]").forEach(g=>g.querySelectorAll("button").forEach(b=>b.onclick=()=>{grab();o[g.dataset.ob]=+b.dataset.v;onboard()}));$("#od").oninput=$("#od").onchange=$("#ow").oninput=grab;$("#on").onclick=()=>{$("#od").value="";grab()};
  $("#og").onclick=()=>{grab();S.date=o.date||undefined;S.min=o.min;S.dpw=o.dpw;S.when=o.when;const first=!S.ob;S.ob=1;clampAll();save();onboard.o=null;if(first)tab("today");else{TAB="guide";gd("plan")}}}

/* ---------- practice ---------- */
const B={ar:[],src:"all",n:10,ty:"all",lv:"ex"};
const pool=()=>(B.src==="saved"?BANK.concat(WARM):B.lv==="ba"?WARM:PR()).filter(i=>(!B.ar.length||B.ar.includes(area(i)))&&(B.ty==="all"||i.t===B.ty)&&(B.src==="all"||(B.src==="new"&&!S.q[i.id])||(B.src==="miss"&&S.q[i.id]&&S.q[i.id].r<1)||(B.src==="saved"&&S.saved[i.id])));
function gate(h,p){frame(`<div class="narrow"><h1>${h}</h1><p class="lede">${p}</p>${lock()}</div>${foot()}`);bindLock()}
function practiceT(){
  if(!has())return gate(t("buildT"),t("lockTab"));
  const n=pool().length,k=Math.min(B.n,n),seg=(id,opts,cur)=>`<div class="seg" data-seg="${id}">${opts.map(([v,x])=>`<button data-v="${v}" class="${String(cur)===String(v)?"on":""}" aria-pressed="${String(cur)===String(v)}">${x}</button>`).join("")}</div>`;
  frame(`<div class="narrow"><h1>${t("buildT")}</h1><p class="lede">${t("buildP")}</p><div class="grid">
  <section class="card"><h2>${t("topics")}</h2><div class="chips"><button data-a="" class="${B.ar.length?"":"on"}">${t("all")}</button>${AREAS.filter(a=>(B.lv==="ba"?WARM:BANK).some(i=>area(i)===a)).map(a=>`<button data-a="${a}" class="${B.ar.includes(a)?"on":""}" aria-pressed="${B.ar.includes(a)}">${t(a)}</button>`).join("")}</div></section>
  <section class="card"><h2>${t("which")}</h2>${seg("src",[["all",t("sAll")]].concat(B.lv==="ba"?[]:[["new",t("sNew")],["miss",t("sMiss")]],[["saved",t("sSaved")]]),B.src)}</section>
  ${WARM.length?`<section class="card"><h2>${t("lvl")}</h2>${seg("lv",[["ex",t("lvE")],["ba",t("lvB")]],B.lv)}</section>`:""}
  ${ACC?"":`<section class="card"><h2>${t("type")}</h2>${seg("ty",[["all",t("tAll")],["s",t("tS")],["k",t("tK")]],B.ty)}</section>`}
  <section class="card"><h2>${t("howMany")}</h2>${seg("n",[[10,N(10)],[20,N(20)],[30,N(30)]],B.n)}</section>
  <button class="btn p w" id="st" ${k?"":"disabled"}>${k?t("startN",{n:QG(k)}):t("none")}</button></div></div>${foot()}`);
  on("[data-a]",b=>{const a=b.dataset.a;if(!a)B.ar=[];else B.ar=B.ar.includes(a)?B.ar.filter(x=>x!==a):B.ar.concat(a);practiceT()});
  $$("[data-seg]").forEach(s=>s.querySelectorAll("button").forEach(b=>b.onclick=()=>{B[s.dataset.seg]=s.dataset.seg==="n"?+b.dataset.v:b.dataset.v;if(B.lv==="ba"&&B.src!=="saved")B.src="all";practiceT()}));
  $("#st").onclick=()=>start({mode:"set",items:weave(shuf(pool()).slice(0,B.n))});
}

/* ---------- exams ---------- */
const takes=n=>S.hist.filter(h=>h.ex===n),last=n=>takes(n).slice(-1)[0];
function parts(){return ACC?`<div class="parts"><span style="--f:39">${N(30)}<br>${N(39)} ${t("min")}</span><span class="s" style="--f:39">${N(30)}<br>${N(39)} ${t("min")}</span></div>`:`<div class="parts"><span style="--f:20">${N(18)}<br>${N(20)} ${t("min")}</span><span class="s" style="--f:46">${N(22)}<br>${N(46)} ${t("min")}</span><span style="--f:20">${N(18)}<br>${N(20)} ${t("min")}</span><span class="s" style="--f:46">${N(22)}<br>${N(46)} ${t("min")}</span></div>`}
function examsT(){
  if(!has())return gate(t("exT"),t("exP"));
  const tm=S.hist.filter(h=>h.ex!==undefined).slice(-10);
  frame(`<h1>${t("exT")}</h1><p class="lede">${t("exP")}</p><div class="grid c3">${[1,2,3].map(n=>{const l=takes(n),b=l.length?Math.max(...l.map(x=>x.p)):null;return `<section class="ex"><div class="row"><span class="n">${t("examN",{n})}</span><span class="sp"></span>${b===null?`<span class="mut">${t("notTaken")}</span>`:`<span class="sc">${P(l[l.length-1].p)}</span>`}</div>${parts()}<button class="btn ${b===null?"p":"o"} w" data-ex="${n}">${t(b===null?"takeIt":"again")}</button>${S.ans&&S.ans[n]?`<button class="lk" data-rv="${n}">${t("revw")}</button>`:""}<span class="mut">${n===3&&!open3()?t("resv"):l.length>1?t("best",{p:P(b)}):b===null?t("seenN",{n:N(BANK.filter(i=>i.ex===n&&S.q[i.id]).length),m:N(ACC?60:80)}):""}</span></section>`}).join("")}</div>
  <div class="grid c2" style="margin-top:14px"><section class="card"><h2 style="margin-bottom:4px">${t("quick")}</h2><p class="mut" style="margin-bottom:14px">${t("quickP")}</p><button class="btn o w" id="qk">${t("start")}</button></section>${tm.length>1?`<section class="card"><h2>${t("trend")}</h2>${trend(tm)}</section>`:""}</div>${foot()}`);
  on("[data-ex]",b=>exam(+b.dataset.ex));$("#qk").onclick=()=>{if(!savedRun())return quick();dialog(`<h2>${t("ovT")}</h2><p>${t("ovP")}</p><button class="btn p" data-x>${t("close")}</button><button class="btn o" id="ov">${t("ovY")}</button>`);$("#ov").onclick=()=>{closeD();drop();quick()}};on("[data-rv]",b=>reopen(+b.dataset.rv));
}
function trend(l){const w=420,h=150,x=i=>28+i*(w-56)/(l.length-1),y=p=>h-16-Math.max(0,(p-30)/70)*(h-48);return `<svg viewBox="0 0 ${w} ${h}" role="img" aria-label="${t("trend")}: ${l.map(a=>P(a.p)).join(", ")}" style="direction:ltr"><line x1="20" x2="${w-20}" y1="${y(80)}" y2="${y(80)}" stroke="var(--line)" stroke-width="2" stroke-dasharray="5 5"/><polyline fill="none" stroke="var(--p2)" stroke-width="3.500" stroke-linejoin="round" points="${l.map((a,i)=>x(i)+","+y(a.p)).join(" ")}"/>${l.map((a,i)=>`<circle cx="${x(i)}" cy="${y(a.p)}" r="5.500" fill="var(--p)"/><text x="${x(i)}" y="${y(a.p)-12}" text-anchor="middle" font-size="14" font-weight="600" fill="var(--ink)">${P(a.p)}</text>`).join("")}</svg>`}
const PP=ACC?[{n:30,m:39},{n:30,m:39}]:[{n:18,m:20},{n:22,m:46},{n:18,m:20},{n:22,m:46}],BR=ACC?1:2;
function exam(n){const go=p=>{const f=()=>examGo(n,p);if(!savedRun())return f();dialog(`<h2>${t("ovT")}</h2><p>${t("ovP")}</p><button class="btn p" data-x>${t("close")}</button><button class="btn o" id="ov">${t("ovY")}</button>`);$("#ov").onclick=()=>{closeD();drop();f()}};
  if(!ACC||!ar())return go(PP);dialog(`<h2>${t("timeQ")}</h2><p>${t("timeP")}</p><button class="btn p" id="ta">${t("timeS")}</button><button class="btn o" id="tb">${t("timeL")}</button>`);$("#ta").onclick=()=>{closeD();go(PP)};$("#tb").onclick=()=>{closeD();go(PP.map(p=>({n:p.n,m:p.m+15})))}}
function examGo(n,PP){const e=BANK.filter(i=>i.ex===n);if(ACC)return start({mode:"exam",ex:n,items:shuf(e),parts:PP});const k=shuf(e.filter(i=>i.t==="k")),s=shuf(e.filter(i=>i.t==="s"));start({mode:"exam",ex:n,items:[...k.slice(0,18),...s.slice(0,22),...k.slice(18,36),...s.slice(22,44)],parts:PP})}
function quick(){if(ACC){const g=(d,n)=>shuf(PR().filter(i=>i.d===d)).slice(0,n);return start({mode:"exam",ex:0,items:shuf([...g("eth",9),...g("def",9),...g("comp",12)]),mins:39})}start({mode:"exam",ex:0,items:[...shuf(PR().filter(i=>i.t==="k"&&i.c)).slice(0,18),...shuf(PR().filter(i=>i.t==="s")).slice(0,22)],mins:66})}

/* ---------- runner ---------- */
const SK=RK+".set";
/* a timed exam left open keeps running: finished parts close, the break waits, and if all time has gone it is scored */
function savedRun(){const r=rd(RK);if(!r||!has())return null;while(!r.brk&&r.end<=Date.now()){if(!r.parts||r.part>=r.parts.length-1){r.over=true;break}r.part++;r.i=r.parts.slice(0,r.part).reduce((a,b)=>a+b.n,0);if(r.part===BR)r.brk=true;else r.end+=r.parts[r.part].m*6e4}return r}
const savedSet=()=>{const r=rd(SK);return r&&has()&&r.d===day()?r:null};
const pack=R=>R.items.map(x=>({id:x.it.id,o:x.o,m:x.m,l:x.l,f:x.f,ck:x.ck,cf:x.cf,er:x.er}));
const keep=()=>{const R=RUN;if(!R||R.res||R.mode==="free"||R.items.some(x=>x.it.df===1))return;const o={mode:R.mode,ex:R.ex,i:R.i,act:R.act,items:pack(R),d:day()};wr(R.timed?RK:SK,R.timed?{...o,end:R.end,parts:R.parts,part:R.part,brk:R.brk}:o)};
const drop=k=>{try{localStorage.removeItem(k||RK)}catch(e){}};
function start(c){
  RUN={mode:c.mode,ex:c.ex,i:0,timed:!!(c.mins||c.parts),parts:c.parts||null,part:0,act:0,items:c.items.map(it=>({it,o:shuf([0,1,2,3]),m:null,l:null}))};
  if(RUN.timed)RUN.end=Date.now()+(c.mins||c.parts[0].m)*6e4;
  clock();draw();
}
async function resume(r){await loadBank();const m=Object.fromEntries(BANK.map(i=>[i.id,i]));RUN={...r,mode:r.mode||"exam",timed:!!r.end,items:r.items.filter(y=>m[y.id]).map(y=>({...y,it:m[y.id]}))};if(r.over){toast(t("timeUp"));return done()}if(RUN.brk)return pause();clock();draw()}
function clock(){clearInterval(TIMER);if(RUN&&RUN.timed)TIMER=setInterval(()=>{const l=RUN.end-Date.now(),e=$("#tm");if(e){e.textContent=mmss(l);e.classList.toggle("low",l<3e5)}if(l<=0){clearInterval(TIMER);if(RUN.parts&&RUN.part<RUN.parts.length-1)step(true);else{toast(t("timeUp"));done()}}},500)}
const mmss=l=>{const s=Math.max(0,Math.ceil(l/1000));return N(Math.floor(s/60)+":"+String(s%60).padStart(2,"0"))};
const p0=()=>RUN.parts?RUN.parts.slice(0,RUN.part).reduce((a,b)=>a+b.n,0):0,p1=()=>RUN.parts?p0()+RUN.parts[RUN.part].n-1:RUN.items.length-1;
function step(auto){const R=RUN;closeD();if(R.part>=R.parts.length-1)return done();R.part++;R.i=p0();if(R.part===BR){clearInterval(TIMER);R.brk=true;keep();return pause()}R.end=Date.now()+R.parts[R.part].m*6e4;clock();draw();toast(t("partUp",{a:R.part,b:R.part+1}))}
function pause(){VIEW=pause;RUN.lt=0;closeD();$$(".toast").forEach(x=>x.remove());const e=Date.now()+6e5;const go=()=>{clearInterval(iv);if(!RUN)return;RUN.brk=false;RUN.end=Date.now()+RUN.parts[BR].m*6e4;clock();draw()};
  app.innerHTML=`<div class="run" style="background:var(--p);color:#fff;place-items:center;grid-template-rows:1fr"><div style="padding:24px;text-align:center;max-width:460px"><h1 style="font-size:32px;margin-bottom:10px">${t("brkT")}</h1><p style="color:var(--on);margin-bottom:22px">${t("brkP")}</p><div id="bt" style="font-size:64px;font-weight:600;line-height:1;margin-bottom:28px">${mmss(6e5)}</div><button class="btn a w" id="g3">${t("brkGo")}</button><button id="g4" style="color:var(--on);min-height:48px;margin-top:8px;text-decoration:underline">${t("leaveY")}</button></div></div>`;
  const iv=setInterval(()=>{const l=e-Date.now();if($("#bt"))$("#bt").textContent=mmss(l);if(l<=0)go()},500);$("#g3").onclick=go;$("#g4").onclick=()=>{clearInterval(iv);keep();RUN=null;tab(TAB)}}
const full=x=>x.it.t==="s"?x.m!==null&&x.l!==null:x.m!==null;
/* one option row, used in the runner and the review */
function opt(x,oi,k,show,tag){
  const it=x.it,s=it.t==="s";let c="op",mk="",y="";
  if(show){
    if(s){if(oi===it.b){c+=" ok";mk=`<span class="mk m">${t("most")}</span>`}else if(oi===it.w){c+=" no";mk=`<span class="mk l">${t("least")}</span>`}
      if(x.m===oi)y=`<span class="mk y">${t("yourM")} ${oi===it.b?"✓":"✗"}</span>`;if(x.l===oi)y=`<span class="mk y">${t("yourL")} ${oi===it.w?"✓":"✗"}</span>`}
    else{if(oi===it.a)c+=" ok";else if(x.m===oi)c+=" no";if(x.m===oi)y=`<span class="mk y">${t("yours")} ${oi===it.a?"✓":"✗"}</span>`}
  }else if(s){if(x.m===oi){c+=" ok";mk=`<span class="mk m">${t("most")}</span>`}else if(x.l===oi){c+=" no";mk=`<span class="mk l">${t("least")}</span>`}}
  else if(x.m===oi)c+=" sel";
  return `<${tag} class="${c}" ${tag==="button"?`data-o="${oi}" aria-pressed="${x.m===oi||x.l===oi}"`:""}><b>${LET()[k]}</b><span>${mk}${X(it.o[oi])}${y}${show&&it.r?`<span class="rz">${X(it.r[oi])}</span>`:""}</span></${tag}>`;
}
function draw(keepScroll){
  spent();VIEW=()=>draw(true);sub();if(!keepScroll)HOLD=Date.now();const FO=document.activeElement&&document.activeElement.dataset?document.activeElement.dataset.o:undefined;const R=RUN,x=R.items[R.i],it=x.it,a=p0(),b=p1(),show=!R.timed&&x.ck,sc=$(".rb")?$(".rb").scrollTop:0;
  let f;
  if(!R.timed)f=x.ck?`<button class="btn a" id="nxt">${R.i<b?t("next"):t("finish")}</button>`:full(x)?`<div class="cf"><p>${t("sure")}</p>${R.mode==="free"&&!has()?`<p class="mut">${t("sureF")}</p>`:""}<div>${[0,1,2].map(c=>`<button class="btn ${c===2?"p":"o"}" data-cf="${c}">${t("cf"+c)}</button>`).join("")}</div></div>`:`<button class="btn p" disabled>${t("check")}</button>`;
  else f=`<button class="btn o sq" id="prv" ${R.i===a?"disabled":""}>${t("prev")}</button>`+(R.i<b?`<button class="btn p" id="nxt">${t("next")}</button>`:`<button class="btn a" id="end">${t(R.parts&&R.part<R.parts.length-1?"endPart":"submit")}</button>`);
  const pt=score(x);
  app.innerHTML=`<div class="run"><div class="rh"><button class="ic" id="ex" aria-label="${t("exit")}">${ic("x")}</button><span>${R.parts?t("part",{a:R.part+1,b:R.parts.length})+" · ":""}${t("qOf",{a:R.i-a+1,b:b-a+1})}</span>${R.timed?`<span class="tm" id="tm" role="timer">${mmss(R.end-Date.now())}</span>`:"<span></span>"}${R.timed?`<span class="row" style="gap:6px"><button class="ic ${x.f?"on":""}" id="fl" aria-label="${t("flag")}" aria-pressed="${!!x.f}">${ic("flag")}</button><button class="ic" id="mp" aria-label="${t("mapT")}">${ic("map")}</button></span>`:R.mode==="free"?"<span></span>":`<button class="ic ${S.saved[it.id]?"on":""}" id="sv" aria-label="${t("saveQ")}" aria-pressed="${!!S.saved[it.id]}">${ic("save")}</button>`}<div class="pg"><i style="width:${(R.i-a+1)/(b-a+1)*100}%"></i></div></div>
  <div class="rb"><div><div class="row tp"><span>${t(it.t==="s"?"scen":"know")}${R.timed?"":" · "+t(area(it))}</span><span class="sp"></span><button class="tr8" id="lg" lang="${ar()?"en":"ar"}">${t("lang")}</button></div><h2 class="ask ${it.t==="s"?"sc":""}" id="q" tabindex="-1">${X(it.q)}</h2>${it.t==="s"&&it.r?`<p class="aq">${t("askS")}</p>`:""}<div class="step">${show?"":it.t==="s"?`<i class="${x.m===null?"on":""}">${t("stM")}</i><i class="${x.m!==null&&x.l===null?"on":""}">${t("stL")}</i>`:t("pick1")}</div>
  ${show?feedback(x,pt):""}
  ${x.o.map((oi,k)=>opt(x,oi,k,show,show?"div":"button")).join("")}
  ${show?after(x,pt):""}</div></div><div class="rf2"><div>${f}</div></div></div>`;
  if(keepScroll){$(".rb").scrollTop=sc;if(FO!==undefined&&$(`[data-o="${FO}"]`))$(`[data-o="${FO}"]`).focus({preventScroll:true})}else $("#q").focus({preventScroll:true});
  on("[data-o]",e=>choose(+e.dataset.o));const B=(s,g)=>{if($(s))$(s).onclick=g};
  B("#lg",()=>{setLang(ar()?"en":"ar");draw(true)});on("[data-cf]",e=>chk(+e.dataset.cf));bindFb(x);B("#nxt",nxt);B("#prv",()=>{R.i--;draw()});B("#ex",leave);
  B("#fl",()=>{x.f=!x.f;draw(true)});B("#mp",qmap);B("#sv",()=>{if(S.saved[it.id])delete S.saved[it.id];else{S.saved[it.id]=1;toast(t("savedOk"))}save();draw(true)});
  B("#end",()=>{const u=R.items.slice(a,b+1).filter(y=>!full(y)).length,go=()=>R.parts&&R.part<R.parts.length-1?step():done();if(!u)return go();dialog(`<h2>${t("subT")}</h2><p>${t("subP",{n:QN(u)})}</p><button class="btn p" id="yy">${t(R.parts&&R.part<R.parts.length-1?"endPart":"submit")}</button><button class="btn o" data-x>${t("stay")}</button>`);$("#yy").onclick=()=>{closeD();go()}});
  keep();
}
function choose(o){const x=RUN.items[RUN.i];if(x.ck)return;if(x.it.t!=="s")x.m=o;else if(x.m===o)x.m=null;else if(x.l===o)x.l=null;else if(x.m===null)x.m=o;else x.l=o;draw(true)}
function chk(c){const x=RUN.items[RUN.i];if(!full(x)||x.ck)return;x.ck=true;x.cf=c===undefined?1:c;if(RUN.mode!=="free"&&x.it.df!==1)record(x);save();draw(true);HOLD=Date.now();$("#why").focus({preventScroll:true});$("#why").scrollIntoView({block:"start",behavior:"smooth"})}
function feedback(x,pt){const it=x.it,ok=pt===max(it),s=S.q[it.id],own=RUN.mode!=="free"&&it.df!==1,bs=!ok&&x.cf===2;
  return `<div class="why" id="why" tabindex="-1" role="status"><b>${bs?t("bsT"):t(ok?"right":pt?"half":"wrong")}</b>${it.k?`<span class="rm"><u>${t("rem")}</u> ${X(it.k)}</span>`:X(it.x)}${left()===0?"":bs&&own?`<small>${t("bsP")}</small>`:own&&s?`<small>${ok&&x.cf===0?t("luck"):s.s>=3?t("solid"):t("backIn",{d:when(s.d)})}</small>`:""}</div>`}
function after(x,pt){const it=x.it,ok=pt===max(it),own=RUN.mode!=="free"&&it.df!==1;
  return `${!ok&&own?`<div class="er"><p>${t("whatT")}</p><div class="chips">${[1,2,3].map(e=>`<button data-er="${e}" class="${x.er===e?"on":""}" aria-pressed="${x.er===e}">${t("e"+e)}</button>`).join("")}</div><textarea id="nt" rows="2" placeholder="${t("noteP")}" aria-label="${t("noteP")}">${esc(S.notes[it.id]||"")}</textarea></div>`:S.notes[it.id]?`<p class="note">${t("noteL")} ${esc(S.notes[it.id])}</p>`:""}`}
function bindFb(x){on("[data-er]",e=>{const v=+e.dataset.er;S.er=S.er||{};if(x.er)S.er[x.er]--;x.er=v;S.er[v]=(S.er[v]||0)+1;save();$$("[data-er]").forEach(b=>b.classList.toggle("on",+b.dataset.er===v))});if($("#nt"))$("#nt").oninput=e=>{const v=e.target.value.trim();if(v)S.notes[x.it.id]=v;else delete S.notes[x.it.id];save()}}
function nxt(){if(RUN.i<p1()){RUN.i++;draw()}else if(!RUN.timed)done()}
function leave(){const T=RUN.timed;dialog(`<h2>${t(T?"leaveT":"leaveS")}</h2><p>${t(T?"leaveP":RUN.items.some(x=>x.it.df===1)?"leaveBa":"leaveSP")}</p><button class="btn p" data-x>${t("stay")}</button><button class="btn o" id="lv">${t(T?"leaveY":"leaveB")}</button>${T?`<button class="btn" id="dc2" style="color:var(--no)">${t("discard")}</button>`:""}`);
  const out=()=>{closeD();clearInterval(TIMER);RUN=null;tab(TAB)};$("#lv").onclick=()=>{spent();keep();out()};if(T)$("#dc2").onclick=()=>{out();drop();tab(TAB)}}
function qmap(){const a=p0(),b=p1();dialog(`<h2>${t("mapT")}</h2><p>${t("mapP")}</p><div class="qmap">${RUN.items.slice(a,b+1).map((y,k)=>`<button data-j="${a+k}" class="${full(y)?"d":""} ${y.f?"f":""} ${a+k===RUN.i?"c":""}">${N(k+1)}</button>`).join("")}</div><button class="btn o" data-x>${t("close")}</button>`);on("[data-j]",e=>{RUN.i=+e.dataset.j;closeD();draw()})}
document.addEventListener("keydown",e=>{if(/TEXTAREA|INPUT/.test((document.activeElement||{}).tagName)||!RUN||RUN.res||RUN.brk||$(".dlg")||!$(".run")||e.metaKey||e.ctrlKey||e.altKey)return;const k="1234".indexOf(e.key),k2="abcd".indexOf(e.key.toLowerCase());const n=k>=0?k:k2;if(n>=0&&e.key){choose(RUN.items[RUN.i].o[n])}else if(e.key==="Enter"&&!(document.activeElement&&document.activeElement.tagName==="BUTTON")){if($("[data-cf]"))chk(1);else if($("#nxt"))nxt()}});

/* ---------- results ---------- */
function tally(){const R=RUN;let s=0,m=0;const by={},sp={k:[0,0],m:[0,0],l:[0,0]};R.items.forEach(x=>{const a=area(x.it),p=score(x),q=max(x.it);s+=p;m+=q;by[a]=by[a]||[0,0];by[a][0]+=p;by[a][1]+=q;if(x.it.t==="s"){sp.m[1]++;sp.l[1]++;if(x.m===x.it.b)sp.m[0]++;if(x.l===x.it.w)sp.l[0]++}else{sp.k[1]++;if(p)sp.k[0]++}});
  return R.res={p:Math.round(s/m*100),s,m,by,sp,sec:Math.round((R.act||0)/1000/R.items.length)}}
function done(){
  clearInterval(TIMER);closeD();spent();const R=RUN;if(R.timed){drop();R.items.forEach(record);if(R.ex){S.ans=S.ans||{};S.ans[R.ex]={act:R.act,items:pack(R)}}}else drop(SK);
  const p=tally().p;if(R.mode==="day")tick("day");if(R.mode!=="free")S.hist.push(R.timed?{p,ex:R.ex,d:day()}:{p,d:day()});if(S.hist.length>80)S.hist=S.hist.slice(-80);save();results("miss");window.scrollTo(0,0);
}
/* time on questions only: breaks and time away do not count */
function spent(){const n=Date.now();if(RUN.lt)RUN.act=(RUN.act||0)+Math.min(n-RUN.lt,3e5);RUN.lt=n}
function reopen(n){const m=Object.fromEntries(BANK.map(i=>[i.id,i]));RUN={mode:"exam",ex:n,timed:true,act:S.ans[n].act||0,items:S.ans[n].items.filter(y=>m[y.id]).map(y=>({...y,it:m[y.id]}))};tally();results("miss");window.scrollTo(0,0)}
/* free check: turn the confidence taps into something the visitor can use */
function insight(R){const z=[0,0,0,0],top=[];R.items.forEach(x=>{const ok=score(x)===max(x.it),c=x.cf===undefined?1:x.cf,k=ok?(c===0?1:3):(c===2?0:2);z[k]++;if(k===0&&!top.includes(area(x.it)))top.push(area(x.it))});
  return `<section class="card ci"><h2>${t("ciT")}</h2><ul>${[0,1,2,3].filter(k=>z[k]).map(k=>`<li class="k${k}"><b>${N(z[k])}</b><span><strong>${t("ci"+k)}</strong>${t("ci"+k+"p")}</span></li>`).join("")}</ul><p><b>${z[0]?t("ciB",{a:top.map(a=>t(a)).join(ar()?"، ":", ")}):z[1]||z[2]?"":t("ciN")}</b> ${t("ciF")}</p></section>`}
function results(fl){
  sub();  VIEW=()=>results(fl);const R=RUN,r=R.res,bad=R.items.filter(x=>score(x)<max(x.it)),fr=R.mode==="free",band=fr?"rF":r.p>=80?"rG":r.p>=65?"rA":"rR";
  const list=fl==="miss"?bad:fl==="flag"?R.items.filter(x=>x.f):R.items;
  frame(`<section class="rs"><div class="big">${P(r.p)}</div><div><h1>${R.ex?t("examN",{n:R.ex})+": ":""}${t(band)}</h1><div class="scale" style="margin:16px 0 14px"><i style="width:${r.p}%"></i><u></u></div><p class="mut">${t("target")}</p><div class="nums"><div><b>${N(r.s)}/${N(r.m)}</b>${t("pts")}</div><div><b>${N(r.sec)}${ar()?" ث":"s"}</b>${t("perQ")}</div><div><b>${N(bad.length)}</b>${t("toFix")}</div></div>${r.sp.m[1]&&r.sp.k[1]?`<div class="nums">${[["m","spS"],["l","spL"],["k","spK"]].map(([k,x])=>`<div><b>${N(r.sp[k][0])}/${N(r.sp[k][1])}</b>${t(x)}</div>`).join("")}</div>`:""}</div></section>
  <div class="grid c2"><div class="grid">${fr&&!has()?insight(R)+lock():`${R.mode==="day"||R.mode==="set"?`<section class="card"><h2>${t("clT")}</h2><p class="mut" style="margin-bottom:10px">${t("clP")}</p><textarea id="cl" rows="2" aria-label="${t("clT")}"></textarea><button class="btn o w" id="cs">${t("clS")}</button><p class="mut" style="margin-top:12px">${coming()}</p></section>`:""}<div class="grid">${bad.length&&R.mode!=="day"?`<button class="btn a w" id="fx">${t("fixNow")}</button>`:""}<button class="btn ${R.mode==="day"?"p":"o"} w" id="hm">${t("home")}</button></div>`}<section class="card"><h2>${t("byTopic")}</h2>${AREAS.filter(a=>r.by[a]).map(a=>{const p=Math.round(r.by[a][0]/r.by[a][1]*100);return `<div class="sk"><span>${t(a)}</span><span class="v">${P(p)}</span><span class="bar"><i class="${col(p)}" style="width:${p}%"></i></span></div>`}).join("")}</section></div>
  <section><div class="row" style="margin:4px 0 12px;flex-wrap:wrap"><h2 style="font-size:21px">${t("review")}</h2><span class="sp"></span><div class="seg" style="background:#e9ecef">${[["miss","fMiss"],["all","fAll"]].concat(R.timed?[["flag","fFlag"]]:[]).map(([v,k])=>`<button data-f="${v}" class="${fl===v?"on":""}" style="padding:9px 14px">${t(k)}</button>`).join("")}</div></div>${list.length?list.map(x=>`<article class="rv"><div class="tp">${t(area(x.it))}</div><h3 class="ask ${x.it.t==="s"?"sc":""}">${X(x.it.q)}</h3>${x.o.map((oi,k)=>opt(x,oi,k,true,"div")).join("")}${x.it.k?`<p class="kk"><b>${t("rem")}</b> ${X(x.it.k)}</p>`:""}${x.it.r?"":`<p class="x">${X(x.it.x)}</p>`}</article>`).join(""):`<p class="card">${t(fl==="miss"?"allRight":"none")}</p>`}</section></div>${foot()}`);
  if($("#cs"))$("#cs").onclick=()=>{const v=$("#cl").value.trim();if(!v)return;S.pr.unshift({w:v,d:day()});save();$("#cl").value="";$("#cs").disabled=true;toast(t("clD"))};bindLock();on("[data-f]",b=>results(b.dataset.f));if($("#hm"))$("#hm").onclick=()=>{RUN=null;tab("today")};if($("#fx"))$("#fx").onclick=()=>start({mode:R.mode==="free"?"free":"set",items:shuf(bad.map(x=>x.it)).slice(0,20)});
}

const coming=()=>{const a=BANK.filter(i=>S.q[i.id]&&S.q[i.id].d<=add(1)&&(S.q[i.id].s||0)<4).length,b=BANK.filter(i=>S.q[i.id]&&S.q[i.id].d>add(1)&&S.q[i.id].d<=add(7)).length;return t("coming",{a:QN(a),b:QN(b)})};
/* ---------- cards ---------- */
const GAP=b=>b?gap(b):0;
function cardsT(){
  if(!has()){frame(`<div class="narrow"><h1>${t("cardsT")}</h1><p class="lede">${t("cardsP")}</p><button class="btn p w" id="tc" style="margin-bottom:14px">${t("tryCards")}</button>${lock()}</div>${foot()}`);bindLock();$("#tc").onclick=()=>deck(CARDS);return}
  const d=due().length;
  frame(`<h1>${t("cardsT")}</h1><p class="lede">${t("cardsP")}</p><button class="btn a w" id="du" style="margin-bottom:14px" ${d?"":"disabled"}>${d?t("reviewDue")+" ("+N(d)+")":t("doneD")}</button><div class="grid c2">${["comp","code","def","exam"].map(g=>{const l=CARDS.filter(c=>c.g===g),k=l.filter(c=>S.cards[c.id]&&S.cards[c.id].b>=2).length,u=l.filter(c=>due().includes(c)).length;return `<button class="deck" data-g="${g}"><span class="row"><b>${t("d_"+g)}</b><span class="sp"></span><span class="mut">${u?t("due",{n:CN(u)}):t("doneD")}</span></span><span class="bar"><i style="width:${k/l.length*100}%"></i></span></button>`}).join("")}</div><button class="gt b" id="nb" style="margin-top:14px"><b>${t("nbT")}</b><span>${t("nbP")}</span></button>${foot()}`);$("#nb").onclick=book;
  $("#du").onclick=()=>deck(shuf(due()).slice(0,20),"cards");on("[data-g]",b=>{const l=CARDS.filter(c=>c.g===b.dataset.g),u=l.filter(c=>due().includes(c));deck(shuf(u.length?u:l),"cards")});
}
function deck(l,k){const D={q:l.slice(),n:l.length,ok:0,seen:{},f:false};sub();const dr=()=>{VIEW=dr;const c=D.q[0];
  if(!c){if(k)tick(k);frame(`<div class="narrow"><section class="rs" style="display:block"><h1 style="font-size:30px;margin-bottom:8px">${t("deckEnd")}</h1><p class="mut">${t("deckEndP",{a:D.ok,b:D.n})}</p></section>${has()?`<button class="btn p w" id="hm">${t("home")}</button>`:lock()}</div>`);bindLock();if($("#hm"))$("#hm").onclick=()=>tab("today");return}
  TAB="cards";frame(`<div class="narrow"><div class="row" style="margin-bottom:10px"><button class="back" id="bk" style="margin:0">${t("back")}</button><span class="sp"></span><span class="mut">${t("qOf",{a:Math.min(D.n,D.n-new Set(D.q).size+1),b:D.n})}</span></div><button class="fc ${D.f?"fl":""}" id="fc" aria-live="polite"><span class="f">${X(c.f)}</span>${D.f?`<span class="bk"><b>${X(c.b)}</b>${c.e?X(c.e):""}</span>`:`<span class="t">${t("flip")}</span>`}</button><div class="two" ${D.f?"":'style="visibility:hidden"'}><button class="btn o" id="no">${t("missed")}</button><button class="btn p" id="ye">${t("knew")}</button></div></div>`);
  $("#bk").onclick=()=>tab(has()?"cards":"today");$("#fc").onclick=()=>{D.f=!D.f;dr()};
  const g=ok=>{const s=S.cards[c.id]||{b:0};const b=ok&&!D.seen[c.id]?Math.min(5,s.b+1):ok?Math.max(1,s.b):0;const mt=!ok||s.md===day();S.cards[c.id]={b,d:add(!ok?0:mt?1:GAP(b)),...(mt?{md:day()}:{})};save();D.q.shift();if(ok){if(!D.seen[c.id])D.ok++}else D.q.push(c);D.seen[c.id]=1;D.f=false;dr()};
  $("#no").onclick=()=>g(false);$("#ye").onclick=()=>g(true)};dr()}

function book(){sub();VIEW=book;TAB="cards";const m=Object.fromEntries(BANK.map(i=>[i.id,i]));const l=S.pr.filter(p=>p.w||m[p]);frame(`<div class="narrow prose"><button class="back" id="bk">${t("back")}</button><h1>${t("nbT")}</h1><p class="lede">${t("nbP")}</p>${l.length?`<div class="tiles">${l.map(p=>p.w?`<div class="own"><span style="color:var(--ink)">${esc(p.w)}</span></div>`:`<div><b>${X(m[p].k)}</b><span>${t(area(m[p]))}${S.notes[p]?"<br>“"+esc(S.notes[p])+"”":""}</span></div>`).join("")}</div>`:`<p class="card">${t("nbE")}</p>`}</div>`);window.scrollTo(0,0);$("#bk").onclick=()=>tab("cards")}

/* ---------- guide ---------- */
function guideT(){frame(`<h1>${t("guideT")}</h1><div class="grid" style="margin-top:16px"><button class="gt" data-gd="code"><b>${t("gCode")}</b><span>${t("gCodeP")}</span></button><div class="grid c2"><button class="gt b" data-gd="exam"><b>${t("gExam")}</b><span>${t("gExamP")}</span></button><button class="gt b" data-gd="plan"><b>${t("gPlan")}</b><span>${t("gPlanP")}</span></button></div><button class="gt b" data-gd="method"><b>${t("mtT")}</b><span>${t("mtP")}</span></button></div>${foot()}`);on("[data-gd]",b=>gd(b.dataset.gd))}
const ul=l=>`<ul>${l.map(x=>`<li>${X(x)}</li>`).join("")}</ul>`,tl=(l,c)=>`<div class="tiles ${c||""}">${l.map(v=>`<div><b>${X(v.t)}</b><span>${X(v.d)}</span></div>`).join("")}</div>`;
function gd(k,open){
  sub();VIEW=()=>gd(k,open);let h="";const G=GUIDE;
  if(k==="code"){const c=G.code;h=`<h1>${t("gCode")}</h1><p class="lede">${X(c.intro)}</p><p class="note">${X(c.version)}</p>${c.situations.map((s,i)=>`<details class="sit" ${i===open?"open":""}><summary><b>${X(s.t)}</b><span>${X(s.s)}</span>${ic("down")}</summary><div class="in"><p>${X(s.c)}</p><p class="rf">${X(s.n)}</p><p class="tr" style="margin:0"><b>${t("trap")}</b> ${X(s.x)}</p></div></details>`).join("")}<h2>${t("codeMap")}</h2>${tl(c.map)}<p class="mut" style="margin-top:10px">${X(c.mapNote)}</p><h2>${t("values")}</h2>${tl(c.values,"t2")}<p class="mut" style="margin-top:10px">${X(c.valuesNote)}</p><h2>${t("changed")}</h2>${ul(c.changes)}<p class="foot">${X(c.source)}</p>`}
  else if(k==="exam"){const e=G.exam;h=`<h1>${t("gExam")}</h1><h2>${t("fmt")}</h2>${ul(e[LV])}<p class="note">${X(e.check)}</p><h2>${t("pace")}</h2>${ul(ACC?e.pace.slice(0,1):e.pace.slice(1))}${ACC?"":`<h2>${t("sj")}</h2><p>${X(e.sj)}</p>`}<h2>${t("rules")}</h2>${tl(e.rules)}<h2>${t("traps")}</h2>${ul(e.traps)}`}
  else if(k==="method"){h=`<h1>${t("mtT")}</h1><p class="lede">${X(G.method.intro)}</p>${G.method.items.map(m=>`<section class="card" style="margin-bottom:11px"><h2 style="margin:0 0 6px;font-size:20px">${X(m.t)}</h2><p>${X(m.d)}</p><p class="mut" style="margin-top:8px">${X(m.s)}</p></section>`).join("")}<p class="foot">${X(G.method.end)}</p>`}
  else{const D=left(),un=has()&&(D===null||D>3)?PR().filter(i=>!S.q[i.id]).length:0,ph=D===null?0:D<=3?2:D<=14?1:0,sd=D===null?null:Math.max(1,Math.round((D-3)*(S.dpw||5)/7)),need=sd?Math.ceil(un/sd):null,can=size()-Math.ceil(size()*share());
    h=`<h1>${t("plT")}</h1><p class="lede">${D===null?t(has()?"noDate":"noDateV"):`<b style="color:var(--p)">${N(D)}</b> ${t("daysTo",{w:DW(left()||0)})}${ar()?"،":","} ${fmtD(new Date(S.date+"T00:00"))}.`}${S.when?" "+t("plWhen",{w:esc(S.when)}):""}</p>${need!==null&&un?`<section class="card" style="margin-bottom:14px"><p>${t("paceN",{n:QG(need),m:N(can)})} <b>${t(need<=can?"paceOk":"paceNo")}</b></p></section>`:""}
    <div class="ph">${["L","S","T"].map((x,i)=>`<section class="${i===ph?"on":""}"><h2>${t("ph"+x)}${i===ph?`<em>${t("here")}</em>`:""}</h2><p>${t("ph"+x+"P")}</p></section>`).join("")}</div>${has()?`<button class="btn o w" id="ed" style="margin-top:14px">${t("edit")}</button>`:""}`}
  frame(`<div class="narrow prose"><button class="back" id="bk">${t("back")}</button>${h}</div>`);window.scrollTo(0,0);
  if($("#ed"))$("#ed").onclick=onboard;$("#bk").onclick=()=>tab("guide");$$("[data-p]").forEach(b=>b.onchange=()=>{if(b.checked)S.plan[b.dataset.p]=1;else delete S.plan[b.dataset.p];save();const y=scrollY;gd("plan");window.scrollTo(0,y)});
  if(open!==undefined&&$(".sit[open]"))$(".sit[open]").scrollIntoView({block:"center"});
}

/* ---------- purchase ---------- */
const api=(p,o)=>fetch(C.api+p,o).then(async r=>{const j=await r.json();if(!r.ok)throw j;return j});
async function claim(sid,n=0){app.innerHTML=`<p style="padding:80px 20px;text-align:center">${t("load")}</p>`;
  try{const j=await api("/claim?session_id="+encodeURIComponent(sid));clean();if(j.lv!==LV){location.replace(C.other+"study/?session_id="+encodeURIComponent(sid));return}S.access={token:j.token,exp:j.exp};delete S.pend;save();await tab("today");link()}
  catch(e){const er=e&&e.error,wait=!er||er==="not_paid"||er==="server_error";
    if(wait&&n<3){await new Promise(r=>setTimeout(r,C.retry||2500));return claim(sid,n+1)}
    if(!wait)clean();await tab("today");
    dialog(`<h2>${t("ncT")}</h2><p>${er==="expired"?t("expd"):er==="device_limit"?t("rsLim"):t("ncP")}</p><p class="mut">${t("ncM")} <a href="mailto:hisham@hishamelsaied.com" style="text-decoration:underline"><bdi>hisham@hishamelsaied.com</bdi></a></p>${wait?`<button class="btn p" id="ca">${t("retry")}</button>`:""}<button class="btn o" data-x>${t("close")}</button>`);
    if($("#ca"))$("#ca").onclick=()=>{closeD();claim(sid)}}}
const clean=()=>history.replaceState(null,"",location.pathname);
function link(){$$(".toast").forEach(x=>x.remove());const u=location.origin+location.pathname+"?k="+S.access.token;dialog(`<h2>${t("okT")}</h2><p>${t("okP")}</p><input readonly value="${esc(u)}" id="lk" dir="ltr"><button class="btn p" id="cp">${t("copy")}</button>${A.on||C.preview?"":`<button class="btn a" id="ap">${ic("phone")}${t("apB")}</button><p class="mut">${t(C.ref?"okA":"okR")}</p>`}<button class="btn o" data-x>${t("close")}</button>`);bindApp();$("#cp").onclick=async()=>{$("#lk").select();try{await navigator.clipboard.writeText(u)}catch(e){document.execCommand("copy")}$("#cp").textContent=t("copied")}}
function restore(){dialog(`<h2>${t("rsT")}</h2><p>${t("rsP")}</p><label for="em" style="font-weight:500">${t("emL")}</label><input type="email" id="em" placeholder="name@email.com" autocomplete="email" dir="ltr"><input id="l4" inputmode="numeric" maxlength="4" placeholder="${t("l4d")}" aria-label="${t("l4d")}"><p id="re" role="alert" style="color:var(--no);margin:0"></p><button class="btn p" id="rg">${t("rsB")}</button><button class="btn o" data-x>${t("close")}</button>`);
  $("#rg").onclick=async()=>{const email=$("#em").value.trim(),last4=$("#l4").value.trim();if(!/.@./.test(email)||!/^\d{4}$/.test(last4)){$("#re").textContent=t("rsBad");return}$("#rg").disabled=true;try{const j=await api("/restore",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({email,last4})}),a=j.access.find(x=>x.lv===LV);if(!a)throw{error:"no_match"};S.access={token:a.token,exp:a.exp};delete S.pend;save();closeD();await tab("today");toast(t("rsOk"))}catch(e){closeD();toast(t({no_match:"rsNone",too_many:"rsMany",device_limit:"rsLim"}[e&&e.error]||"err"))}}}

/* paying opens Stripe outside the app. When the buyer comes back, ask whether that payment went through */
let BUSY=false,LOCKED=!has();
async function checkPend(ask){
  if(C.preview||BUSY||(RUN&&!RUN.res))return;const was=!LOCKED;save();
  if(has()){if(was)return;delete S.pend;save();RUN=null;closeD();return tab("today")}
  const p=S.pend;if(!p||!C.ref)return;if(Date.now()-p.t>2592e5){delete S.pend;save();return}
  if(!ask&&Date.now()-p.t<4000)return;
  BUSY=true;let j=null,er="";const fresh=Date.now()-p.t<18e5;if(ask)toast(t("pdC"));
  for(let n=0;n<(ask||fresh?4:1)&&!j;n++){if(n)await new Promise(r=>setTimeout(r,C.retry||3000));if(has()||(RUN&&!RUN.res))break;
    for(const x of [p.r,p.old])if(x&&!j)try{j=await api("/ref?ref="+x)}catch(e){er=e&&e.error}
    if(er==="device_limit"||er==="expired")break}
  BUSY=false;
  if(j&&j.lv===LV){S.access={token:j.token,exp:j.exp};delete S.pend;save();RUN=null;closeD();await tab("today");link()}
  else if(ask)toast(t(er==="device_limit"?"rsLim":er==="expired"?"expd":"pdN"));
  else if(TAB==="today"&&!RUN&&!$(".dlg")&&!$("#pc")&&$("#by"))VIEW();
}
addEventListener("visibilitychange",()=>{if(!document.hidden)checkPend()});addEventListener("pageshow",()=>checkPend());addEventListener("focus",()=>checkPend());

/* ---------- boot ---------- */
setLang(L);
if(QS.get("session_id"))claim(QS.get("session_id"));
else if(QS.get("k")){const k=QS.get("k");if(k!==S.dead&&(!S.access||S.access.token!==k)){if(!(QS.get("app")&&has()))S.access={token:k,exp:Math.floor(Date.now()/1000)+5184e3};save()}clean();tab("today").then(()=>{if(QS.get("app")&&A.ios&&!A.on&&!C.preview)getApp()})}
else{const fr=location.hash==="#free";if(QS.get("lang")||fr||QS.get("app"))clean();tab("today").then(()=>{if((QS.get("app")==="get"||(QS.get("app")&&A.ios))&&!A.on)getApp();else if(fr&&!has())freeCheck();else checkPend()})}
})();
