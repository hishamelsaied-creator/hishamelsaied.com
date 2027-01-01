# -*- coding: utf-8 -*-
"""FirstSit search pages: four extra guides in English and Arabic, plus links, FAQ data and dates
on the FirstSit pages that are built elsewhere. Called from build.py. Safe to run again.

Every ICF fact here was checked on ICF's own pages on CHECKED. Check them again before changing the date.
"""
import html as H
import json
import os
import re

SITE = "https://hishamelsaied.com"
CHECKED = "2027-01-01"
ACC_URL = "https://coachingfederation.org/credentialing/icf-credential-exams/acc-exam/"
PCC_URL = "https://coachingfederation.org/credentialing/icf-credential-exams/pcc-mcc-exam/"
RATES_URL = "https://coachingfederation.org/wp-content/uploads/2026/08/icf-cs-exam-pass-rates.pdf"
GUIDE_URL = "https://coachingfederation.org/wp-content/uploads/2024/12/icf-cs-acc-candidate-guide.pdf"
BOOK_URL = "https://coachingfederation.org/credentialing/icf-credential-exams/how-to-schedule-your-exam/"
RETAKE_URL = "https://icfsupport.freshdesk.com/support/solutions/articles/5000881157-what-happens-if-a-candidate-does-not-pass-the-icf-credentialing-exam-on-their-first-attempt-"

CHEV = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
        'stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>')
PM = '<bdi style="white-space:nowrap">PCC-MCC</bdi>'

# key -> (level used for the look, English path, Arabic path)
PATHS = {
    "rate": ("acc", "/exam-prep/pass-rate/", "/exam-prep/ar/pass-rate/"),
    "arabic": ("acc", "/exam-prep/icf-exam-in-arabic/", "/exam-prep/ar/icf-exam-in-arabic/"),
    "ethics": ("acc", "/exam-prep/acc/code-of-ethics/", "/exam-prep/acc/ar/code-of-ethics/"),
    "worst": ("pcc", "/exam-prep/pcc/best-and-worst-answers/", "/exam-prep/pcc/ar/best-and-worst-answers/"),
}
FOOT = {"rate": ("ICF exam pass rates", "نسب النجاح في اختبارات ICF"),
        "arabic": ("ICF exams in Arabic", "اختبارات ICF بالعربية"),
        "ethics": ("Code of Ethics for the ACC Exam", "مدونة الأخلاقيات في اختبار ACC"),
        "worst": ("Best and worst answers in PCC", "أفضل استجابة وأسوؤها في PCC")}


def table(rows, head=None):
    if head:
        h = "<thead><tr><th></th>" + "".join(f'<th scope="col">{x}</th>' for x in head) + "</tr></thead>"
        plain = [re.sub(r"<[^>]+>", "", x) for x in head]
        b = "".join(f'<tr><th scope="row">{r[0]}</th>' + "".join(
            f'<td data-l="{H.escape(plain[i])}"><span>{c}</span></td>' for i, c in enumerate(r[1:])) + "</tr>" for r in rows)
    else:
        h, b = "", "".join(f'<tr><th scope="row">{a}</th><td class="one">{c}</td></tr>' for a, c in rows)
    return f'<div class="vs"><table>{h}<tbody>{b}</tbody></table></div>'


def sec(inner, soft=False):
    return f'<section class="s{" soft" if soft else ""}"><div class="wrap">{inner}</div></section>\n'


def prose(*parts):
    return '<div class="tm">' + "".join(parts) + "</div>"


def faq(items):
    return '<div class="fq">' + "".join(
        f"<details><summary><span>{q}</span>{CHEV}</summary><p>{a}</p></details>" for q, a in items) + "</div>"


def a(href, text):
    ext = ' rel="noopener"' if href.startswith("http") else ""
    return f'<a href="{href}"{ext}>{text}</a>'


FREE = {"acc": ("/exam-prep/acc/free-practice-exam/", "/exam-prep/acc/ar/free-practice-exam/"),
        "pcc": ("/exam-prep/pcc/free-practice-exam/", "/exam-prep/pcc/ar/free-practice-exam/")}

CHECK_EN = ("Checked against ICF’s website on 1 January 2027. ICF can change its rules, so confirm the details with ICF before you book. ")
CHECK_AR = ("راجعنا هذه المعلومات على موقع ICF في ١ يناير ٢٠٢٧. وقد تغيّر ICF قواعدها، فتأكد من التفاصيل لديها قبل الحجز. ")


def note(text):
    return f'<p class="ld" style="font-size:15px">{text}</p>'


def situation(ar, title, scene, code, trap):
    L = ("ما تطلبه المدونة:", "الفخ:") if ar else ("What the Code asks:", "The trap:")
    return f"<h2>{title}</h2><p>{scene}</p><p><b>{L[0]}</b> {code}</p><p><b>{L[1]}</b> {trap}</p>"


def scenario(ar, stem, ask, opts, ans, whys):
    L = "أظهر الإجابة والأسباب" if ar else "Show the answer and reasons"
    K = ("أ", "ب", "ج", "د") if ar else "ABCD"
    li = lambda xs: "<ol>" + "".join(f"<li><b>{K[i]}</b><span>{x}</span></li>" for i, x in enumerate(xs)) + "</ol>"
    return (f'<article class="sq"><h3>{stem}</h3><p class="aq">{ask}</p>{li(opts)}<details><summary>{L}{CHEV}</summary>'
            f"<p>{ans}</p>{li(whys)}</details></article>")


PAGES = {}

# ------------------------------------------------------------------ pass rates
PAGES["rate"] = {
    "en": dict(
        title="ICF Exam Pass Rate and Passing Score: ACC and PCC",
        desc="ICF exam pass rates for ACC and PCC: 83% passed the ACC Exam first time in 2025. What the 460 passing score means, and what a retake costs.",
        h1="ICF exam pass rates and passing score, for ACC and PCC",
        sub="In 2025, 83% of ACC candidates passed first time. For the exam PCC and MCC candidates took, it was 79%. Both need a scaled score of 460.",
        cta=[("/exam-prep/acc/free-practice-exam/", "Free timed ACC exam"), ("/exam-prep/pcc/free-practice-exam/", "Free timed PCC exam")],
        body=lambda: (
            sec("<h2>First-attempt pass rates</h2>" + table([
                ["2025", "83%", "79%"],
                ["2024", "82% (the exam opened on 18 November)", "77% (ACC candidates sat it too)"],
                ["Exams taken in 2025", "9,729", "5,929"],
                ["Passing score", "460", "460"],
            ], ["ACC Exam", "ICF Credentialing Exam (PCC and MCC)"]) + note(
                CHECK_EN + a(RATES_URL, "ICF’s pass rate statistics (PDF)")), True)
            + sec(prose(
                "<h2>There is no pass rate yet for the new " + PM + " Exam</h2>",
                f"<p>The 79% is for the earlier ICF Credentialing Exam, which closes on 31 March 2027. The new {PM} Exam started on 10 November 2026, and ICF says it will publish figures when it has enough data. If a site gives you a pass rate for the new exam today, ask where it came from.</p>",
                "<h2>What the 460 passing score means</h2>",
                "<p>ICF reports a scaled score from 200 to 600, and you need 460. That isn’t 460 marks, and it isn’t 77% of the questions. ICF doesn’t publish how many correct answers it takes.</p>",
                "<p>So treat any practice score as a guide to your weak topics. It can’t tell you whether you’d pass, and that includes the score from our own free exam.</p>",
                "<h2>What the numbers tell you</h2>",
                "<p>Most people pass. But about one in six ACC candidates, and about one in five on the earlier PCC and MCC exam, didn’t pass the first time. They had all finished their training before they sat it. Good coaches can still lose marks by choosing what they’d normally do instead of what the ICF standard asks for.</p>",
                "<p>For ACC, look at ethics and boundaries first: together they’re 60% of the exam. For PCC and MCC, practise choosing the worst response as well as the best, because both earn points.</p>",
                "<h2>If you don’t pass the first time</h2>",
                "<p>You wait 14 days, then you can sit it again. After a second attempt, the wait is 30 days each time, with up to six attempts in a year. Each retake costs $105. Your score report shows how you did in each area, so start there.</p>",
                f"<p>If you’re taking the earlier exam for PCC or MCC, leave room for a retake before 31 March 2027. After that, only the new one is offered. Our {a('/exam-prep/pcc/exam-guide/', 'PCC-MCC exam guide')} helps you choose between them.</p>"))
            + sec('<h2 style="margin-bottom:22px">Questions people ask</h2>' + faq(PAGES["rate"]["en"]["faq"]), True)),
        faq=[("What is the pass rate for the ICF ACC exam?", "83% of candidates passed on their first attempt in 2025, according to ICF. In 2024 it was 82%, but that covers only the last six weeks of the year, because the exam opened on 18 November 2024."),
             ("What is the pass rate for the ICF PCC exam?", "79% passed the earlier ICF Credentialing Exam on their first attempt in 2025. In 2024 it was 77%, but ACC candidates sat that exam too for most of the year. PCC and MCC candidates take the same exam. ICF hasn’t published a figure for the new PCC-MCC Exam."),
             ("What score do I need to pass the ICF exam?", "460, on a scale of 200 to 600, for both the ACC Exam and the PCC-MCC Exam. There is no penalty for wrong answers, so answer every question."),
             ("How much does it cost to retake the ICF exam?", "$105 for each retake. You also pay it if you miss your appointment, or cancel or move it less than 48 hours before."),
             ("Is the ACC exam easier than the PCC exam?", "They test different things. The ACC Exam has 60 knowledge questions in 90 minutes. The PCC-MCC Exam has 80 items in 150 minutes, and 44 of them are scenarios where you judge the best and the worst response.")],
        end=("See where you stand", "The free timed exams run at the pace of the real ones and show you which topics cost you marks.")),
    "ar": dict(
        title="نسبة النجاح في اختبار ICF ودرجة النجاح: ACC وPCC",
        desc="نسب النجاح في اختبارات ICF: نجح ٨٣٪ في اختبار ACC من المحاولة الأولى عام ٢٠٢٥. ماذا تعني درجة النجاح ٤٦٠، وكم تكلّف الإعادة.",
        h1="نسبة النجاح في اختبارات ICF ودرجة النجاح، لاعتمادي ACC وPCC",
        sub="في عام ٢٠٢٥ نجح ٨٣٪ من مرشحي ACC من المحاولة الأولى. وبلغت النسبة ٧٩٪ في الاختبار الذي أداه مرشحو PCC وMCC. ودرجة النجاح في الاختبارين ٤٦٠.",
        cta=[("/exam-prep/acc/ar/free-practice-exam/", "اختبار ACC مجاني بالوقت"), ("/exam-prep/pcc/ar/free-practice-exam/", "اختبار PCC مجاني بالوقت")],
        body=lambda: (
            sec("<h2>نسب النجاح من المحاولة الأولى</h2>" + table([
                ["٢٠٢٥", "٨٣٪", "٧٩٪"],
                ["٢٠٢٤", "٨٢٪ (بدأ الاختبار في ١٨ نوفمبر)", "٧٧٪ (شملت مرشحي ACC أيضاً)"],
                ["عدد الاختبارات في ٢٠٢٥", "٩٬٧٢٩", "٥٬٩٢٩"],
                ["درجة النجاح", "٤٦٠", "٤٦٠"],
            ], ["اختبار ACC", "اختبار ICF السابق (PCC وMCC)"]) + note(
                CHECK_AR + a(RATES_URL, "إحصاءات نسب النجاح من ICF (ملف PDF بالإنجليزية)")), True)
            + sec(prose(
                "<h2>لا توجد بعد نسبة نجاح لاختبار " + PM + " الجديد</h2>",
                f"<p>نسبة ٧٩٪ تخص الاختبار السابق الذي ينتهي في ٣١ مارس ٢٠٢٧. أما اختبار {PM} الجديد فبدأ في ١٠ نوفمبر ٢٠٢٦، وتقول ICF إنها ستنشر أرقامه عندما تتوفر لديها بيانات كافية. فإذا وجدت موقعاً يذكر نسبة نجاح للاختبار الجديد اليوم، فاسأل عن مصدرها.</p>",
                "<h2>ماذا تعني درجة النجاح ٤٦٠</h2>",
                "<p>تصدر ICF درجة على مقياس من ٢٠٠ إلى ٦٠٠، وتحتاج إلى ٤٦٠ للنجاح. وهذا لا يعني ٤٦٠ علامة، ولا يعني ٧٧٪ من الأسئلة. ولا تعلن ICF عدد الإجابات الصحيحة المطلوبة.</p>",
                "<p>لذلك تعامل مع أي نتيجة تدريبية على أنها دليل إلى الموضوعات التي تحتاج إلى مراجعة. فهي لا تخبرك إن كنت ستنجح أم لا، وهذا ينطبق على نتيجة اختبارنا المجاني أيضاً.</p>",
                "<h2>ماذا تقول لك الأرقام</h2>",
                "<p>معظم المرشحين ينجحون. لكن نحو واحد من كل ستة في اختبار ACC، وواحد من كل خمسة في اختبار PCC وMCC السابق، لم ينجحوا من المحاولة الأولى، مع أنهم جميعاً أنهوا تدريبهم قبل الاختبار. فقد يخسر الكوتش الجيد درجات حين يختار ما يفعله عادةً بدلاً مما يطلبه معيار ICF.</p>",
                "<p>في اختبار ACC ابدأ بالأخلاقيات وحدود الكوتشينج، فهما معاً ٦٠٪ من الاختبار. وفي اختبار PCC وMCC تدرّب على اختيار أسوأ استجابة كما تتدرب على اختيار أفضلها، فلكل منهما نقاط.</p>",
                "<h2>إذا لم تنجح من المرة الأولى</h2>",
                "<p>تنتظر ١٤ يوماً ثم يمكنك إعادة الاختبار. وبعد المحاولة الثانية تصبح المدة ٣٠ يوماً في كل مرة، وبحد أقصى ست محاولات في السنة. وتكلّف كل إعادة ١٠٥ دولارات. ويوضح تقرير النتيجة أداءك في كل مجال، فابدأ منه.</p>",
                f"<p>وإذا اخترت الاختبار السابق لاعتماد PCC أو MCC، فاترك وقتاً للإعادة قبل ٣١ مارس ٢٠٢٧، فبعد هذا التاريخ لن يبقى إلا الاختبار الجديد. ويساعدك {a('/exam-prep/pcc/ar/exam-guide/', 'دليل اختبار PCC-MCC')} على الاختيار بينهما.</p>"))
            + sec('<h2 style="margin-bottom:22px">أسئلة شائعة</h2>' + faq(PAGES["rate"]["ar"]["faq"]), True)),
        faq=[("ما نسبة النجاح في اختبار ICF ACC؟", "نجح ٨٣٪ من المرشحين من المحاولة الأولى في عام ٢٠٢٥ بحسب ICF. وكانت النسبة ٨٢٪ في ٢٠٢٤، لكنها تغطي آخر ستة أسابيع من السنة فقط، لأن الاختبار بدأ في ١٨ نوفمبر ٢٠٢٤."),
             ("ما نسبة النجاح في اختبار ICF PCC؟", "نجح ٧٩٪ في الاختبار السابق من المحاولة الأولى في ٢٠٢٥. وكانت النسبة ٧٧٪ في ٢٠٢٤، لكن مرشحي ACC كانوا يؤدون الاختبار نفسه معظم ذلك العام. ويؤدي مرشحو PCC وMCC الاختبار نفسه. ولم تنشر ICF نسبة لاختبار PCC-MCC الجديد بعد."),
             ("ما الدرجة المطلوبة للنجاح في اختبار ICF؟", "٤٦٠ على مقياس من ٢٠٠ إلى ٦٠٠، في اختبار ACC واختبار PCC-MCC. ولا تُخصم درجات على الإجابات الخاطئة، فأجب عن كل سؤال."),
             ("كم تكلّف إعادة اختبار ICF؟", "١٠٥ دولارات لكل إعادة. وتدفعها أيضاً إذا تغيّبت عن موعدك، أو ألغيته أو غيّرته قبل أقل من ٤٨ ساعة."),
             ("هل اختبار ACC أسهل من اختبار PCC؟", "كل منهما يقيس شيئاً مختلفاً. في اختبار ACC ستون سؤالاً معرفياً في ٩٠ دقيقة. وفي اختبار PCC-MCC ثمانون سؤالاً في ١٥٠ دقيقة، منها ٤٤ سيناريو تختار في كل منها أفضل استجابة وأسوأها.")],
        end=("اعرف مستواك الآن", "الاختباران المجانيان بإيقاع الاختبار الحقيقي، ويوضحان لك الموضوعات التي تخسر فيها الدرجات.")),
}

# ------------------------------------------------------------------ exams in Arabic
TERMS = [("Core Competencies", "الكفاءات الجوهرية"), ("Code of Ethics", "مدونة الأخلاقيات"), ("Demonstrates Ethical Practice", "الممارسة الأخلاقية"),
         ("Embodies a Coaching Mindset", "عقلية الكوتشينج"), ("Establishes and Maintains Agreements", "الاتفاقيات"), ("Cultivates Trust and Safety", "الثقة والأمان"),
         ("Maintains Presence", "الحضور"), ("Listens Actively", "الإنصات الفعّال"), ("Evokes Awareness", "استحضار الوعي"), ("Facilitates Client Growth", "نمو العميل"),
         ("Sponsor", "الجهة الراعية"), ("Confidentiality", "السرية")]

PAGES["arabic"] = {
    "en": dict(
        title="Can You Take the ICF Exam in Arabic? ACC and PCC",
        desc="Yes, both ICF exams are offered in Arabic. What to arrange before you book, the 30 extra minutes, the online proctor rule, and key terms in both languages.",
        h1="Taking the ICF exam in Arabic: ACC and PCC",
        sub="Yes, you can. ICF offers both the ACC Exam and the PCC-MCC Exam in Arabic. Sort out the language before you book, because it may not be possible to add it afterwards.",
        cta=[("/exam-prep/acc/ar/free-practice-exam/", "Free ACC exam in Arabic"), ("/exam-prep/pcc/ar/free-practice-exam/", "Free PCC exam in Arabic")],
        body=lambda: (
            sec("<h2>The Arabic exam at a glance</h2>" + table([
                ["Offered in Arabic", "Yes", "Yes"],
                ["On screen", "Arabic, with a button to see the English", "Confirm with ICF"],
                ["Extra time", "30 minutes, added automatically", "30 minutes in ICF’s PCC guide; confirm for the new exam"],
                ["Arrange it", "Before you confirm a date", "Before you confirm a date"],
                ["Online proctor", "English only", "English only"],
            ], ["ACC Exam", PM + " Exam"]) + note(
                CHECK_EN + a(ACC_URL, "ICF’s ACC Exam page") + " · " + a(PCC_URL, "ICF’s PCC-MCC Exam page") + " · " + a(GUIDE_URL, "ACC Candidate Guide (PDF)")), True)
            + sec(prose(
                "<h2>How to get the Arabic version</h2>",
                "<p><b>1. Wait for your invitation.</b> ICF emails you after it accepts your application. From then you have 60 days to schedule and sit the exam.</p>",
                f"<p><b>2. Sort out the language first.</b> Look for Arabic when you schedule. ICF says it can’t add language support to an appointment you’ve already made, so don’t leave this until later. Read {a(BOOK_URL, 'ICF’s scheduling page')}, and if anything is unclear, write to support@coachingfederation.org before you choose a date.</p>",
                "<p><b>3. Check it in your booking.</b> Make sure Arabic and the extra time show on your appointment. If they don’t, contact ICF straight away. Moving an appointment is free only until 48 hours before.</p>",
                "<h2>Test centre or online?</h2>",
                "<p>Online proctors speak English only, even when your exam is in Arabic. If that worries you, a Pearson VUE test centre may be calmer. Arrive 30 minutes early, because people who come late aren’t let in.</p>",
                "<h2>Should you choose Arabic or English?</h2>",
                "<p>Choose the language you read fastest under pressure, which may not be the one you coach in. The ACC Exam gives you about 78 seconds a question, and PCC scenarios take about two minutes each.</p>",
                "<p>If you trained in English, don’t assume Arabic will be easier. The coaching terms can look unfamiliar. Try ten questions in each language with a timer and see where you hesitate.</p>"))
            + sec("<h2>Key terms in both languages</h2>" + table([[f'<bdi>{e}</bdi>', f'<bdi lang="ar">{r}</bdi>'] for e, r in TERMS]) + note(
                "These are short forms we use in FirstSit, not ICF’s official translation. ICF’s wording in the exam may differ, which is one more reason to learn the idea as well as the phrase."), True)
            + sec('<h2 style="margin-bottom:22px">Questions people ask</h2>' + faq(PAGES["arabic"]["en"]["faq"]))),
        faq=[("Is the ICF ACC exam available in Arabic?", "Yes. ICF lists Arabic among the 16 languages for the ACC Exam. Questions appear in Arabic, and a button shows you the English."),
             ("Is the ICF PCC exam available in Arabic?", "Yes. ICF lists Arabic among the 16 languages for the PCC-MCC Exam, which PCC and MCC candidates take."),
             ("Do I get extra time in Arabic?", "For the ACC Exam, ICF’s candidate guide says people using a language aid get 30 extra minutes automatically. Its PCC guide gives the same 30 minutes, in a section written for the earlier exam, so confirm it with ICF if you’re taking the new one."),
             ("Can I practise for the ICF exam in Arabic?", "Yes. Every FirstSit question is in Arabic and English, and you can switch any question with one tap. The free timed exams and the sample questions are in both languages.")],
        end=("Try it in Arabic", "The free exams run in Arabic and English. Switch any question and see which language you’re faster in.")),
    "ar": dict(
        title="اختبار ICF بالعربية: هل يمكنك أداء ACC وPCC بالعربية؟",
        desc="نعم، اختبارا ICF متاحان بالعربية. ما ترتّبه قبل الحجز، والـ٣٠ دقيقة الإضافية، ولغة المراقب عبر الإنترنت، وأهم المصطلحات باللغتين.",
        h1="أداء اختبار ICF بالعربية: ACC وPCC",
        sub="نعم، يمكنك ذلك. تتيح ICF اختبار ACC واختبار PCC-MCC بالعربية. لكن رتّب أمر اللغة قبل أن تحجز، فقد لا تتمكن من إضافتها بعد الحجز.",
        cta=[("/exam-prep/acc/ar/free-practice-exam/", "اختبار ACC مجاني بالعربية"), ("/exam-prep/pcc/ar/free-practice-exam/", "اختبار PCC مجاني بالعربية")],
        body=lambda: (
            sec("<h2>الاختبار بالعربية باختصار</h2>" + table([
                ["متاح بالعربية", "نعم", "نعم"],
                ["على الشاشة", "بالعربية، مع زر لعرض النص الإنجليزي", "تأكد من ICF"],
                ["الوقت الإضافي", "٣٠ دقيقة تُضاف تلقائياً", "٣٠ دقيقة بحسب دليل PCC من ICF، وتأكد منها للاختبار الجديد"],
                ["متى ترتّبه", "قبل تأكيد الموعد", "قبل تأكيد الموعد"],
                ["المراقب عبر الإنترنت", "بالإنجليزية فقط", "بالإنجليزية فقط"],
            ], ["اختبار ACC", "اختبار " + PM]) + note(
                CHECK_AR + a(ACC_URL, "صفحة اختبار ACC لدى ICF") + " · " + a(PCC_URL, "صفحة اختبار PCC-MCC لدى ICF") + " · " + a(GUIDE_URL, "دليل مرشح ACC (ملف PDF بالإنجليزية)")), True)
            + sec(prose(
                "<h2>كيف تحصل على النسخة العربية</h2>",
                "<p><b>١. انتظر الدعوة.</b> تراسلك ICF بعد قبول طلبك. ومن وقتها لديك ٦٠ يوماً لحجز الاختبار وأدائه.</p>",
                f"<p><b>٢. رتّب أمر اللغة أولاً.</b> ابحث عن خيار العربية عند حجز الموعد. وتقول ICF إنها لا تستطيع إضافة الدعم اللغوي إلى موعد محجوز، فلا تؤجل ذلك. اقرأ {a(BOOK_URL, 'صفحة الحجز لدى ICF')}، وإن لم يتضح لك شيء فراسل <bdi>support@coachingfederation.org</bdi> قبل أن تختار التاريخ.</p>",
                "<p><b>٣. راجع حجزك.</b> تأكد من ظهور العربية والوقت الإضافي في موعدك. وإن لم يظهرا فتواصل مع ICF فوراً. فتغيير الموعد مجاني حتى ٤٨ ساعة قبله فقط.</p>",
                "<h2>في مركز الاختبار أم عبر الإنترنت؟</h2>",
                "<p>يتحدث المراقبون عبر الإنترنت بالإنجليزية فقط، حتى لو كان اختبارك بالعربية. فإن كان ذلك يقلقك، فقد يكون مركز Pearson VUE أريح لك. واحضر قبل الموعد بنصف ساعة، لأن من يتأخر لا يُسمح له بالدخول.</p>",
                "<h2>هل تختار العربية أم الإنجليزية؟</h2>",
                "<p>اختر اللغة التي تقرأ بها أسرع تحت الضغط، وقد لا تكون اللغة التي تمارس بها الكوتشينج. فأمامك نحو ٧٨ ثانية لكل سؤال في اختبار ACC، ونحو دقيقتين لكل سيناريو في PCC.</p>",
                "<p>وإن كنت قد تدربت بالإنجليزية، فلا تفترض أن العربية ستكون أسهل، فقد تبدو لك المصطلحات غير مألوفة. جرّب عشرة أسئلة بكل لغة مع مؤقّت، ولاحظ أين تتردد.</p>"))
            + sec("<h2>أهم المصطلحات باللغتين</h2>" + table([[f'<bdi>{r}</bdi>', f'<bdi lang="en">{e}</bdi>'] for e, r in TERMS]) + note(
                "هذه صيغ مختصرة نستخدمها في FirstSit، وليست الترجمة الرسمية من ICF. وقد تختلف الصياغة في الاختبار، وهذا سبب إضافي لتتعلم الفكرة لا العبارة وحدها."), True)
            + sec('<h2 style="margin-bottom:22px">أسئلة شائعة</h2>' + faq(PAGES["arabic"]["ar"]["faq"]))),
        faq=[("هل اختبار ICF ACC متاح بالعربية؟", "نعم. تدرج ICF العربية ضمن ١٦ لغة لاختبار ACC. وتظهر الأسئلة بالعربية، مع زر يعرض لك النص الإنجليزي."),
             ("هل اختبار ICF PCC متاح بالعربية؟", "نعم. تدرج ICF العربية ضمن ١٦ لغة لاختبار PCC-MCC الذي يؤديه مرشحو PCC وMCC."),
             ("هل أحصل على وقت إضافي إذا اخترت العربية؟", "في اختبار ACC، يذكر دليل المرشح من ICF أن من يستخدم المساعدة اللغوية يحصل على ٣٠ دقيقة إضافية تلقائياً. ويذكر دليل PCC المدة نفسها في جزء كُتب للاختبار السابق، فتأكد منها لدى ICF إن كنت ستؤدي الاختبار الجديد."),
             ("هل يمكنني التدرب على اختبار ICF بالعربية؟", "نعم. كل أسئلة FirstSit بالعربية والإنجليزية، ويمكنك تبديل لغة أي سؤال بلمسة واحدة. والاختبارات المجانية والأسئلة التجريبية متاحة باللغتين.")],
        end=("جرّب الاختبار بالعربية", "الاختباران المجانيان بالعربية والإنجليزية. بدّل لغة أي سؤال، واعرف أي لغة أسرع لك.")),
}

# ------------------------------------------------------------------ ethics for ACC
PAGES["ethics"] = {
    "en": dict(
        title="ICF Code of Ethics for the ACC Exam: 6 Situations",
        desc="Ethics is 30% of the ICF ACC Exam, and it uses the 2020 Code. Six situations worth knowing, what the Code asks for in each, and the answer that traps people.",
        h1="The ICF Code of Ethics for the ACC Exam, in six situations",
        sub="Ethics is 30% of the ACC Exam. You need to know what the Code asks you to do in real moments, and which answer only sounds ethical.",
        cta=[("/exam-prep/acc/free-practice-exam/", "Take the free timed exam"), ("/exam-prep/acc/sample-questions/", "ACC sample questions")],
        body=lambda: (
            sec("<h2>Which version of the Code is in the exam?</h2>" + table([
                ["Code of Ethics", "2020", "2025"],
                ["Core Competencies", "2019", "2025"],
                ["Share for ethics", "30%, as its own area", "13%, as the competency Demonstrates Ethical Practice"],
            ], ["ACC Exam", PM + " Exam"]) + note(
                "In your practice, follow the 2025 Code, which has been in force since 1 April 2025. For the ACC Exam, study the 2020 one. " + CHECK_EN + a(ACC_URL, "ICF’s ACC Exam page")), True)
            + sec(prose(
                situation(False, "1. The sponsor asks how she’s doing", "Your client’s manager pays for the coaching. He emails to ask what the two of you are working on.",
                          "Share only what the three of you agreed at the start. If nothing was agreed, suggest a three-way conversation. (2020 Code, standards 2, 3 and 4)",
                          "Sharing “just the themes” to keep the sponsor happy."),
                situation(False, "2. The client mentions something illegal", "In the middle of a session your client mentions something illegal, or a real risk to himself or others. Then he asks to move on.",
                          "Confidentiality has limits, and you agree them in advance. Say what you heard and remind him of those limits. If someone is in immediate danger, you may need to inform the right authorities. (Standard 5)",
                          "Ignoring it, or reporting it without being open with the client first when nobody is in immediate danger."),
                situation(False, "3. You have two roles", "You coach someone and also consult for her company. Or you’re an internal coach.",
                          "Two roles aren’t banned. Talk about them openly with everyone involved and manage them through your agreements. If you can’t, get help, pause or end. (Standards 6, 10 and 18)",
                          "“Keep the roles separate and say nothing.” Saying nothing is the problem."),
                situation(False, "4. Someone offers you a referral fee", "A training company offers you money for every client you send.",
                          "Tell your clients about any payment or other benefit you may receive for referring them. The Code doesn’t ban the fee. (Standard 12)",
                          "“Refuse all commissions.” It sounds more ethical, but the Code doesn’t ask for it."),
                situation(False, "5. The coaching has stopped helping", "The sessions have turned into venting and nothing changes, but the client keeps booking.",
                          "Notice it and raise it with the client. That includes the option of another coach or a different kind of support. (Standard 8)",
                          "“They’re happy to pay, so keep going.”"),
                situation(False, "6. You’re attracted to a client", "You realise you’re attracted to a client, or to the HR manager who arranges the coaching.",
                          "No sexual or romantic relationship with clients or sponsors. If the relationship starts to shift, act now: get support, keep the boundary, and end the coaching if you need to. (Standard 24)",
                          "Waiting until the coaching ends. That leaves today’s problem where it is."),
                "<h2>The pattern behind the answers</h2>",
                "<p>Most of the time the Code wants you to disclose and agree. Outright bans are rare. When two options look right, prefer the one where the coach is open with the client, over the one that quotes a rule or quietly fixes the problem alone.</p>",
                f"<p>Read the 2020 Code itself too. ICF lists it with the study material on {a(ACC_URL, 'its ACC Exam page')}. The Code on {a('https://coachingfederation.org/credentialing/coaching-ethics/icf-code-of-ethics/', 'ICF’s main ethics page')} is the 2025 one, so check the year before you start.</p>"))
            + sec('<h2 style="margin-bottom:22px">Questions people ask</h2>' + faq(PAGES["ethics"]["en"]["faq"]), True)),
        faq=[("How much of the ACC exam is ethics?", "30%. The definition and boundaries of coaching is another 30%, and the competencies are 40%."),
             ("Does the ACC exam use the 2020 or the 2025 Code of Ethics?", "The 2020 Code, according to ICF’s exam page. The new PCC-MCC Exam uses the 2025 Code."),
             ("Do I need to memorise the standard numbers?", "We don’t think so. None of ICF’s ten published ACC sample questions asks for one. Know what each standard asks you to do. The numbers here are so you can find the text.")],
        end=("Test yourself on ethics", "The free timed exam mixes ethics with boundaries and competencies, as the real one does, and explains every option.")),
    "ar": dict(
        title="مدونة أخلاقيات ICF لاختبار ACC في ستة مواقف",
        desc="الأخلاقيات ٣٠٪ من اختبار ICF ACC، ويعتمد الاختبار مدونة ٢٠٢٠. ستة مواقف تستحق أن تعرفها، وما تطلبه المدونة في كل منها، والإجابة التي توقع كثيرين.",
        h1="مدونة أخلاقيات ICF لاختبار ACC في ستة مواقف",
        sub="الأخلاقيات ٣٠٪ من اختبار ACC. تحتاج إلى أن تعرف ما تطلبه منك المدونة في المواقف الفعلية، وأي إجابة تبدو أخلاقية فقط.",
        cta=[("/exam-prep/acc/ar/free-practice-exam/", "جرّب الاختبار المجاني بالوقت"), ("/exam-prep/acc/ar/sample-questions/", "أسئلة ACC تجريبية")],
        body=lambda: (
            sec("<h2>أي إصدار من المدونة في الاختبار؟</h2>" + table([
                ["مدونة الأخلاقيات", "٢٠٢٠", "٢٠٢٥"],
                ["الكفاءات الجوهرية", "٢٠١٩", "٢٠٢٥"],
                ["وزن الأخلاقيات", "٣٠٪، وهي مجال مستقل", "١٣٪، ضمن كفاءة الممارسة الأخلاقية"],
            ], ["اختبار ACC", "اختبار " + PM]) + note(
                "في ممارستك اتبع مدونة ٢٠٢٥ السارية منذ ١ أبريل ٢٠٢٥. أما لاختبار ACC فادرس مدونة ٢٠٢٠. " + CHECK_AR + a(ACC_URL, "صفحة اختبار ACC لدى ICF")), True)
            + sec(prose(
                situation(True, "١. الجهة الراعية تسأل عن حال العميلة", "مدير عميلتك هو من يدفع تكلفة الكوتشينج. ويراسلك ليسأل عمّا تعملان عليه.",
                          "لا تشارك إلا ما اتفقتم عليه أنتم الثلاثة في البداية. وإن لم تتفقوا على شيء، فاقترح حواراً ثلاثياً. (مدونة ٢٠٢٠، المعايير ٢ و٣ و٤)",
                          "مشاركة «الموضوعات العامة فقط» لإرضاء الجهة الراعية."),
                situation(True, "٢. العميل يذكر أمراً غير قانوني", "في منتصف الجلسة يذكر عميلك أمراً غير قانوني، أو خطراً حقيقياً عليه أو على غيره، ثم يطلب الانتقال إلى موضوع آخر.",
                          "للسرية حدود تتفقان عليها مسبقاً. قل له ما سمعته وذكّره بتلك الحدود. وإن كان أحد في خطر داهم، فقد يلزم إبلاغ الجهات المختصة. (المعيار ٥)",
                          "تجاهل الأمر، أو الإبلاغ عنه دون مصارحة العميل أولاً مع أن أحداً ليس في خطر داهم."),
                situation(True, "٣. لديك دوران", "تقدّم الكوتشينج لشخص وتعمل مستشاراً لشركته أيضاً، أو أنت كوتش داخلي.",
                          "الجمع بين دورين ليس ممنوعاً. ناقشه بصراحة مع جميع المعنيين وأدِره عبر الاتفاقات. وإن تعذّر ذلك فاطلب المساعدة أو علّق العلاقة أو أنهِها. (المعايير ٦ و١٠ و١٨)",
                          "«افصل بين الدورين ولا تقل شيئاً». فالصمت هو المشكلة."),
                situation(True, "٤. عرض عمولة إحالة", "تعرض عليك شركة تدريب مبلغاً عن كل عميل ترسله إليها.",
                          "أفصح لعملائك عن أي مقابل أو منفعة قد تحصل عليها لقاء إحالتهم. فالمدونة لا تمنع العمولة. (المعيار ١٢)",
                          "«ارفض كل العمولات». تبدو أكثر أخلاقية، لكن المدونة لا تطلب ذلك."),
                situation(True, "٥. الكوتشينج لم يعد مفيداً", "تحوّلت الجلسات إلى تنفيس ولا شيء يتغير، لكن العميل يواصل الحجز.",
                          "انتبه إلى ذلك وناقشه مع العميل، بما فيه خيار الانتقال إلى كوتش آخر أو نوع آخر من الدعم. (المعيار ٨)",
                          "«العميل راضٍ ويدفع، فلنستمر»."),
                situation(True, "٦. انجذاب إلى عميل", "تدرك أنك منجذب إلى عميلة، أو إلى مديرة الموارد البشرية التي ترتّب الكوتشينج.",
                          "لا علاقة جنسية أو عاطفية مع العملاء أو الجهات الراعية. وإن بدأت العلاقة تتغير فتصرّف الآن: اطلب الدعم، والتزم بالحدود، وأنهِ الكوتشينج عند الحاجة. (المعيار ٢٤)",
                          "الانتظار حتى ينتهي الكوتشينج. فهذا يترك مشكلة اليوم كما هي."),
                "<h2>النمط وراء الإجابات</h2>",
                "<p>تطلب المدونة منك في الغالب أن تُفصح وأن تتفق، والمنع التام فيها قليل. وعندما يبدو لك خياران صحيحين، فرجّح الخيار الذي يصارح فيه الكوتش عميله، على الخيار الذي يستشهد بقاعدة أو يحل المشكلة وحده بصمت.</p>",
                f"<p>واقرأ مدونة ٢٠٢٠ نفسها أيضاً. تدرجها ICF ضمن مواد الاستعداد في {a(ACC_URL, 'صفحة اختبار ACC')}. أما المدونة المنشورة في {a('https://coachingfederation.org/credentialing/coaching-ethics/icf-code-of-ethics/', 'صفحة الأخلاقيات الرئيسية لدى ICF')} فهي إصدار ٢٠٢٥، فتأكد من السنة قبل أن تبدأ.</p>"))
            + sec('<h2 style="margin-bottom:22px">أسئلة شائعة</h2>' + faq(PAGES["ethics"]["ar"]["faq"]), True)),
        faq=[("كم تمثل الأخلاقيات من اختبار ACC؟", "٣٠٪. ويمثل تعريف الكوتشينج وحدوده ٣٠٪ أخرى، والكفاءات ٤٠٪."),
             ("هل يعتمد اختبار ACC مدونة ٢٠٢٠ أم ٢٠٢٥؟", "مدونة ٢٠٢٠ بحسب صفحة الاختبار لدى ICF. أما اختبار PCC-MCC الجديد فيعتمد مدونة ٢٠٢٥."),
             ("هل أحتاج إلى حفظ أرقام المعايير؟", "لا نرى ذلك. فلا يسأل أي من أسئلة ACC التجريبية العشرة التي تنشرها ICF عن رقم معيار. والأنفع أن تعرف ما يطلبه منك كل معيار. وقد ذكرنا الأرقام هنا لتجد النص بسهولة.")],
        end=("اختبر نفسك في الأخلاقيات", "يمزج الاختبار المجاني الأخلاقيات بالحدود والكفاءات كما في الاختبار الحقيقي، ويشرح كل خيار.")),
}

# ------------------------------------------------------------------ best and worst answers, PCC
PAGES["worst"] = {
    "en": dict(
        title="ICF PCC Scenario Questions: Best and Worst Answers",
        desc="44 of the 80 items in the ICF PCC-MCC Exam ask for the best and the worst response. A four-step way to answer them, with a worked example.",
        h1="How to answer ICF PCC scenarios: the best and the worst response",
        sub="44 of the 80 items in the new PCC-MCC Exam are scenarios. Each asks for two choices, and people usually prepare for only one of them.",
        cta=[("/exam-prep/pcc/free-practice-exam/", "Take the free timed exam"), ("/exam-prep/pcc/sample-questions/", "PCC sample questions")],
        body=lambda: (
            sec("<h2>How the scenarios work</h2>" + table([
                ["How many", "44, in two parts of 22"],
                ["Time", "46 minutes for each part, so about two minutes a scenario"],
                ["Options", "Four. You pick the single best and the single worst"],
                ["Points", "You earn points for correct choices, and wrong ones cost nothing"],
                ["Judged by", "The 2025 Core Competencies and the 2025 Code of Ethics"],
            ]) + note(CHECK_EN + a(PCC_URL, "ICF’s PCC-MCC Exam page")), True)
            + sec(prose(
                "<h2>Four steps for every scenario</h2>",
                "<p><b>1. Read the last thing the client said twice.</b> The answer usually turns on it, or on something that changed in front of the coach.</p>",
                "<p><b>2. Ask what this moment needs.</b> Is it an agreement, trust, listening, awareness or a next step? Most scenarios lean on one of these.</p>",
                "<p><b>3. Find the worst one first.</b> Look for the response that takes the thinking away from the client or breaks an agreement. Taking it out leaves you three options.</p>",
                "<p><b>4. Choose the best of the rest.</b> Two will be reasonable but come too early, or answer the words and miss the person.</p>",
                "<h2>What the worst response looks like</h2>",
                "<p>It’s rarely rude. It may sound caring, and that’s why people miss it.</p>",
                "<p><b>The rescue.</b> Reassurance, advice or a quick fix that stops the client thinking.</p>",
                "<p><b>Advice dressed as a question.</b> “Have you thought about delegating?”</p>",
                "<p><b>The interpretation.</b> “So you’re avoiding your team”, when the coach could have said “You haven’t mentioned your team.”</p>",
                "<p><b>The well-meant leak.</b> Telling a sponsor “just the themes”.</p>",
                "<p>A response that only misses an opening is usually one of the two in the middle. The worst one does some harm to the client’s choice, to trust or to the agreement.</p>"))
            + sec('<h2 style="margin-bottom:22px">A worked example</h2>' + scenario(False,
                "Rania is a finance director, and this is her third session. Last time she said she wanted to be CFO of this company within two years. Today she sits down and says, ‘I’ve decided. I’m resigning on Sunday.’ She speaks fast and looks at the door. ‘So let’s use today to write the letter.’",
                "Which response is most effective, and which is least effective?",
                ["Ask what she wants the first line of the letter to say, and work through it with her from there.",
                 "Say it sounds like a decision made in anger, and suggest that she waits a week before she sends anything.",
                 "Say that last time she talked about becoming CFO here, and ask what has happened since.",
                 "Ask how she’d like to feel when she walks out of the building on Sunday."],
                "<strong>Most effective: C. Least effective: B.</strong> Share what you noticed and let the client make sense of it.",
                ["It respects her request. But it goes straight to the wording, and her change of direction passes without a word.",
                 "It sounds protective. The coach has decided what she feels and what she should do, and both belong to her.",
                 "It gives back two things she said herself and asks an open question. She can explore the change, or explain it and go on to the letter.",
                 "A good question about the future. It takes the decision as settled and leaves out what has changed."])
                + note("This is our own question, not a real exam item."), True)
            + sec('<h2 style="margin-bottom:22px">Questions people ask</h2>' + faq(PAGES["worst"]["en"]["faq"]))),
        faq=[("Does the worst answer count as much as the best?", "ICF says you earn points for correctly choosing the best and the worst action, so practise both. In FirstSit each one is worth a point."),
             ("Should I choose what I would do as a coach?", "No. ICF says responses are judged against its Core Competencies and Code of Ethics, not personal preference. Your own style may be good and still not be the keyed answer."),
             ("Are all the PCC exam questions scenarios?", "Not in the new exam. It has 44 scenarios and 36 knowledge questions with three options each. The earlier exam, which closes on 31 March 2027, is all scenarios, 78 of them.")],
        end=("Practise both choices", "The free timed exam has 11 scenarios and 9 knowledge questions in the new format, and explains every option.")),
    "ar": dict(
        title="سيناريوهات اختبار ICF PCC: أفضل استجابة وأسوؤها",
        desc="٤٤ سؤالاً من ٨٠ في اختبار ICF PCC-MCC تطلب منك أفضل استجابة وأسوأها. طريقة من أربع خطوات للإجابة عنها، مع مثال محلول.",
        h1="كيف تجيب عن سيناريوهات ICF PCC: أفضل استجابة وأسوؤها",
        sub="في اختبار PCC-MCC الجديد ٤٤ سيناريو من أصل ٨٠ سؤالاً. ويطلب منك كل سيناريو اختيارين، بينما يستعد كثيرون لواحد منهما فقط.",
        cta=[("/exam-prep/pcc/ar/free-practice-exam/", "جرّب الاختبار المجاني بالوقت"), ("/exam-prep/pcc/ar/sample-questions/", "أسئلة PCC تجريبية")],
        body=lambda: (
            sec("<h2>كيف تسير السيناريوهات</h2>" + table([
                ["العدد", "٤٤ سيناريو، في جزأين من ٢٢"],
                ["الوقت", "٤٦ دقيقة لكل جزء، أي نحو دقيقتين لكل سيناريو"],
                ["الخيارات", "أربعة، تختار منها الأفضل والأسوأ"],
                ["النقاط", "تحصل على نقاط عن الاختيارات الصحيحة، ولا تُخصم نقاط على الخاطئة"],
                ["المعيار", "الكفاءات الجوهرية ومدونة الأخلاقيات لعام ٢٠٢٥"],
            ]) + note(CHECK_AR + a(PCC_URL, "صفحة اختبار PCC-MCC لدى ICF")), True)
            + sec(prose(
                "<h2>أربع خطوات لكل سيناريو</h2>",
                "<p><b>١. اقرأ آخر ما قاله العميل مرتين.</b> فالإجابة تعتمد عليه في الغالب، أو على شيء تغيّر أمام الكوتش.</p>",
                "<p><b>٢. اسأل عمّا تحتاجه هذه اللحظة.</b> هل هو اتفاق أم ثقة أم إنصات أم وعي أم خطوة تالية؟ فمعظم السيناريوهات تميل إلى واحد منها.</p>",
                "<p><b>٣. ابحث عن الأسوأ أولاً.</b> ابحث عن الاستجابة التي تأخذ التفكير من العميل أو تخالف اتفاقاً. وباستبعادها تبقى أمامك ثلاثة خيارات.</p>",
                "<p><b>٤. اختر الأفضل مما بقي.</b> ستجد خيارين معقولين، لكنهما يأتيان مبكراً، أو يجيبان عن الكلمات ويفوّتان الشخص.</p>",
                "<h2>كيف تبدو أسوأ استجابة</h2>",
                "<p>نادراً ما تكون فظّة. وقد تبدو مليئة بالاهتمام، ولهذا لا ينتبه إليها كثيرون.</p>",
                "<p><b>الإنقاذ.</b> طمأنة أو نصيحة أو حل سريع يوقف تفكير العميل.</p>",
                "<p><b>نصيحة في ثوب سؤال.</b> «هل فكرت في التفويض؟»</p>",
                "<p><b>التفسير.</b> «إذن أنت تتجنب فريقك»، وكان يمكن للكوتش أن يقول: «لم تذكر فريقك».</p>",
                "<p><b>التسريب حسن النية.</b> إخبار الجهة الراعية بـ«الموضوعات العامة فقط».</p>",
                "<p>أما الاستجابة التي تفوّت فرصة فقط فتكون غالباً أحد الخيارين الأوسطين. فالأسوأ يضر باختيار العميل أو بالثقة أو بالاتفاق.</p>"))
            + sec('<h2 style="margin-bottom:22px">مثال محلول</h2>' + scenario(True,
                "رانيا مديرة مالية، وهذه جلستها الثالثة. في الجلسة الماضية قالت إنها تريد أن تصبح المديرة المالية التنفيذية لهذه الشركة خلال عامين. واليوم تجلس وتقول: «قررت. سأستقيل يوم الأحد». تتكلم بسرعة وتنظر إلى الباب. «فلنستغل اليوم في كتابة الخطاب».",
                "ما الاستجابة الأكثر فاعلية، وما الأقل فاعلية؟",
                ["تسألها عمّا تريد أن يقوله السطر الأول من الخطاب، وتعمل معها عليه من هناك.",
                 "تقول لها إن هذا يبدو قراراً اتُّخذ في لحظة غضب، وتقترح أن تنتظر أسبوعاً قبل أن ترسل أي شيء.",
                 "تقول لها إنها تحدثت في المرة الماضية عن منصب المديرة المالية التنفيذية هنا، وتسألها عمّا حدث منذ ذلك الوقت.",
                 "تسألها كيف تحب أن تشعر وهي تغادر المبنى يوم الأحد."],
                "<strong>الأكثر فاعلية: ج. الأقل فاعلية: ب.</strong> شارك ما لاحظته واترك للعميلة أن تفسّره.",
                ["تحترم طلبها. لكنها تدخل مباشرة في الصياغة، ويمر تغيّر اتجاهها دون أي كلمة.",
                 "تبدو حماية لها. لكن الكوتش قرر ما تشعر به وما عليها أن تفعله، وكلاهما من شأنها هي.",
                 "تعيد إليها أمرين قالتهما بنفسها، وتطرح سؤالاً مفتوحاً. فيمكنها أن تستكشف التغيّر، أو أن تشرحه ثم تنتقل إلى الخطاب.",
                 "سؤال جيد عن المستقبل. لكنه يعدّ القرار محسوماً ويترك ما تغيّر."])
                + note("هذا سؤال من إعدادنا، وليس من الاختبار الحقيقي."), True)
            + sec('<h2 style="margin-bottom:22px">أسئلة شائعة</h2>' + faq(PAGES["worst"]["ar"]["faq"]))),
        faq=[("هل لاختيار الأسوأ قيمة اختيار الأفضل نفسها؟", "تقول ICF إنك تحصل على نقاط عن الاختيار الصحيح لأفضل تصرف وأسوأ تصرف، فتدرّب على الاثنين. وفي FirstSit لكل منهما نقطة."),
             ("هل أختار ما أفعله عادةً بصفتي كوتشاً؟", "لا. تقول ICF إن الاستجابات تُقيَّم وفق كفاءاتها الجوهرية ومدونة أخلاقياتها، لا وفق التفضيل الشخصي. وقد يكون أسلوبك جيداً ولا يكون هو الإجابة المعتمدة."),
             ("هل كل أسئلة اختبار PCC سيناريوهات؟", "ليس في الاختبار الجديد. ففيه ٤٤ سيناريو و٣٦ سؤالاً معرفياً لكل منها ثلاثة خيارات. أما الاختبار السابق الذي ينتهي في ٣١ مارس ٢٠٢٧ فكله سيناريوهات، وعددها ٧٨.")],
        end=("تدرّب على الاختيارين", "في الاختبار المجاني ١١ سيناريو و٩ أسئلة معرفية بالصيغة الجديدة، مع شرح كل خيار.")),
}

# ------------------------------------------------------------------ hub additions
HUB = {
    "en": dict(
        cards="<h2>Short guides to the hard parts</h2><p class=\"ld\">Each one answers a question candidates ask, with the facts checked against ICF’s website.</p><div class=\"how\">"
              "<div><h3>Pass rates and scores</h3><p>83% passed the ACC Exam first time in 2025. What 460 means.</p><p class=\"lks\">{rate}</p></div>"
              "<div><h3>Taking it in Arabic</h3><p>Both exams are offered in Arabic. What to do before you book.</p><p class=\"lks\">{arabic}</p></div>"
              "<div><h3>Ethics for ACC</h3><p>30% of the ACC Exam, in six situations.</p><p class=\"lks\">{ethics}</p></div>"
              "<div><h3>Scenarios for PCC</h3><p>How to find the best and the worst response.</p><p class=\"lks\">{worst}</p></div></div>",
        fh="Questions people ask",
        faq=[("Which ICF exam do I need?", "For ACC you take the ACC Exam. For PCC or MCC you take the PCC-MCC Exam, or the earlier ICF Credentialing Exam until 31 March 2027."),
             ("What is the pass mark?", "460 on a scale of 200 to 600, for both exams. ICF doesn’t publish what percentage of questions that equals."),
             ("Is there a free practice exam?", "Yes, one for each credential, with 20 questions against the clock and a reason for every option. You enter your email to start. The sample questions need no email."),
             ("How long should I prepare?", "ICF doesn’t set a time. Our ACC guide has a four-week plan, and the full version builds one around your exam date.")]),
    "ar": dict(
        cards="<h2>أدلة قصيرة للأجزاء الصعبة</h2><p class=\"ld\">يجيب كل دليل عن سؤال يطرحه المرشحون، بمعلومات راجعناها على موقع ICF.</p><div class=\"how\">"
              "<div><h3>نسب النجاح والدرجات</h3><p>نجح ٨٣٪ في اختبار ACC من المحاولة الأولى عام ٢٠٢٥. وماذا تعني درجة ٤٦٠.</p><p class=\"lks\">{rate}</p></div>"
              "<div><h3>الاختبار بالعربية</h3><p>الاختباران متاحان بالعربية. وهذا ما تفعله قبل الحجز.</p><p class=\"lks\">{arabic}</p></div>"
              "<div><h3>الأخلاقيات في ACC</h3><p>٣٠٪ من اختبار ACC، في ستة مواقف.</p><p class=\"lks\">{ethics}</p></div>"
              "<div><h3>سيناريوهات PCC</h3><p>كيف تجد أفضل استجابة وأسوأها.</p><p class=\"lks\">{worst}</p></div></div>",
        fh="أسئلة شائعة",
        faq=[("أي اختبار من ICF أحتاج؟", "لاعتماد ACC تؤدي اختبار ACC. ولاعتماد PCC أو MCC تؤدي اختبار PCC-MCC، أو الاختبار السابق حتى ٣١ مارس ٢٠٢٧."),
             ("ما درجة النجاح؟", "٤٦٠ على مقياس من ٢٠٠ إلى ٦٠٠ في الاختبارين. ولا تعلن ICF النسبة المئوية التي تقابلها."),
             ("هل يوجد اختبار تجريبي مجاني؟", "نعم، واحد لكل اعتماد، فيه ٢٠ سؤالاً بالوقت مع سبب لكل خيار. تُدخل بريدك الإلكتروني لتبدأ. أما الأسئلة التجريبية فلا تحتاج إلى بريد."),
             ("كم أحتاج من الوقت للاستعداد؟", "لا تحدد ICF مدة. وفي دليل ACC خطة من أربعة أسابيع، أما النسخة الكاملة فتبني لك خطة حسب موعد اختبارك.")]),
}

PERSON = {"@type": "Person", "@id": SITE + "/#person", "name": "Hisham Elsaied", "url": SITE + "/hisham-elsaied/",
          "jobTitle": "Executive coach", "hasCredential": {"@type": "EducationalOccupationalCredential", "name": "Professional Certified Coach (PCC)",
          "recognizedBy": {"@type": "Organization", "name": "International Coaching Federation", "url": "https://coachingfederation.org/"}}}
CITES = {"rate": [RATES_URL, ACC_URL, PCC_URL, RETAKE_URL], "arabic": [ACC_URL, PCC_URL, GUIDE_URL, BOOK_URL], "ethics": [ACC_URL], "worst": [PCC_URL]}


def ld(obj, mark=""):
    return f'<script type="application/ld+json"{mark}>{json.dumps(obj, ensure_ascii=False)}</script>'


def strip(x):
    return H.unescape(re.sub(r"<[^>]+>", "", x))


def faq_ld(t, ar):
    qs = re.findall(r'<details><summary><span>(.*?)</span>.*?</summary><p>(.*?)</p></details>', t, flags=re.S)
    if not qs:
        return ""
    return ld({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "ar" if ar else "en", "mainEntity": [
        {"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(x)}} for q, x in qs]}, ' data-k="faq"')


def foot_links(ar):
    return "<!--more-->" + "".join(f'<a href="{PATHS[k][2 if ar else 1]}">{FOOT[k][1 if ar else 0]}</a>' for k in PATHS) + "<!--/more-->"


def put(path, t):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
    if old != t:
        open(path, "w", encoding="utf-8").write(t)


def new_page(root, key, ar):
    lv, en_p, ar_p = PATHS[key]
    p = PAGES[key]["ar" if ar else "en"]
    me = ar_p if ar else en_p
    url = SITE + me
    # the exam guide for the same level and language is the template for the header, footer and styles
    g = f"/exam-prep/{lv}/{'ar/' if ar else ''}exam-guide/"
    t = open(os.path.join(root, g.strip("/"), "index.html"), encoding="utf-8").read()
    up = lambda m: m.group(1) + os.path.normpath(os.path.join(g, m.group(2))).rstrip("/") + ("/" if m.group(2).endswith("/") else "") + m.group(3)
    t = re.sub(r'((?:href|src)=")(\.\.?/[^"?]*)("|\?)', up, t)
    t = t.replace(SITE + f"/exam-prep/{lv}/exam-guide/", SITE + en_p).replace(SITE + f"/exam-prep/{lv}/ar/exam-guide/", SITE + ar_p)
    t = t.replace(f'href="/exam-prep/{lv}/{"" if ar else "ar/"}exam-guide/"', f'href="{en_p if ar else ar_p}"', 1)
    if f"/{lv}/" not in me:  # pages about both exams go back to the exam-prep home, not to one exam
        prep, hub_p = f"/exam-prep/{lv}/{'ar/' if ar else ''}", "/exam-prep/ar/" if ar else "/exam-prep/"
        t = t.replace(f'href="{prep}"', f'href="{hub_p}"')
        t = re.sub(r'(<a class="logo".*?</svg>).*?</a>', lambda m: m.group(1) + "</a>", t, count=1, flags=re.S)
    ti, de = H.escape(p["title"]), H.escape(p["desc"])
    t = re.sub(r"<title>.*?</title>", lambda m: f"<title>{ti}</title>", t)
    t = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + de, t)
    t = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + ti, t)
    t = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + de, t)
    t = t.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">')
    by = "إعداد هشام السعيد، كوتش محترف معتمد (PCC) من ICF" if ar else "By Hisham Elsaied, ICF Professional Certified Coach (PCC)"
    c = p["cta"]
    hero = (f'<section class="hero gdh"><div class="wrap"><div><h1>{p["h1"]}</h1><p class="sub">{p["sub"]}</p><div class="cta">'
            f'<a class="btn a" href="{c[0][0]}">{c[0][1]}</a><a class="btn g" href="{c[1][0]}">{c[1][1]}</a></div><small>{by}</small></div></div></section>\n')
    end = (f'<section class="s pr"><div class="wrap" style="display:block"><h2>{p["end"][0]}</h2><p class="ld" style="margin-bottom:24px">{p["end"][1]}</p>'
           f'<div class="cta"><a class="btn a" href="{c[0][0]}">{c[0][1]}</a><a class="btn g" href="{c[1][0]}">{c[1][1]}</a></div></div></section>')
    main = "<main>" + hero + p["body"]() + end + "</main>"
    t = re.sub(r"<main>.*</main>", lambda m: main, t, flags=re.S)
    t = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>', "", t, flags=re.S)
    home = "/exam-prep/ar/" if ar else "/exam-prep/"
    crumbs = [("التحضير لاختبارات ICF" if ar else "ICF exam prep", SITE + home)]
    if f"/{lv}/" in me:
        crumbs.append(((f"التحضير لاختبار {lv.upper()}") if ar else f"ICF {lv.upper()} exam prep", SITE + f"/exam-prep/{lv}/{'ar/' if ar else ''}"))
    crumbs.append((strip(p["h1"]), url))
    data = ld({"@context": "https://schema.org", "@type": "Article", "headline": strip(p["h1"]), "description": p["desc"], "url": url,
               "mainEntityOfPage": url, "image": f"{SITE}/exam-prep/assets/og-{lv}.jpg", "inLanguage": "ar" if ar else "en",
               "datePublished": CHECKED, "dateModified": CHECKED, "author": PERSON, "citation": CITES[key],
               "publisher": {"@type": "Organization", "name": "FirstSit", "url": SITE + "/exam-prep/"}})
    data += ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]})
    t = t.replace("</footer>", "</footer>\n" + data, 1)
    return os.path.join(root, me.strip("/"), "index.html"), t


def old_pages():
    for d in ("", "ar/"):
        yield f"exam-prep/{d}index.html", bool(d)
        for lv in ("acc", "pcc"):
            yield f"exam-prep/{lv}/{d}index.html", bool(d)
            for u in ("free-practice-exam", "sample-questions", "exam-guide"):
                yield f"exam-prep/{lv}/{d}{u}/index.html", bool(d)


def finish(t, ar):
    """Footer links, FAQ data and the author link, on every FirstSit page."""
    t = re.sub(r"<!--more-->.*?<!--/more-->", "", t, flags=re.S)
    t = re.sub(r'(<p class="fxf">.*?)(</p>)', lambda m: m.group(1) + foot_links(ar) + m.group(2), t, count=1, flags=re.S)
    t = re.sub(r'<script type="application/ld\+json" data-k="faq">.*?</script>', "", t, flags=re.S)
    return t.replace("</footer>", "</footer>" + faq_ld(t, ar), 1)


def hub(t, ar):
    h = HUB["ar" if ar else "en"]
    links = {k: f'<a href="{PATHS[k][2 if ar else 1]}">{FOOT[k][1 if ar else 0]}</a>' for k in PATHS}
    t = re.sub(r"<!--guides-->.*?<!--/guides-->", "", t, flags=re.S)
    t = re.sub(r"<!--hubfaq-->.*?<!--/hubfaq-->", "", t, flags=re.S)
    f = f'<section class="s soft"><div class="wrap"><h2 style="margin-bottom:22px">{h["fh"]}</h2>{faq(h["faq"])}</div></section>'
    # both go before the testers' comments: build.py puts those before the last section on the page
    return t.replace("<!--tried-->", "<!--guides-->" + sec(h["cards"].format(**links)).strip() + f + "<!--/guides--><!--tried-->", 1)


def guide_edits(t, f, ar):
    """Small factual additions to the two exam guides, and links from the four main prep pages."""
    lv = "acc" if "/acc/" in f else "pcc"
    i = 2 if ar else 1
    if f.endswith("exam-guide/index.html"):
        t = t.replace("on 22 December 2026. ICF can", "on 1 January 2027. ICF can").replace("في ٢٢ ديسمبر ٢٠٢٦. وقد", "في ١ يناير ٢٠٢٧. وقد")
        t = t.replace('"dateModified": "2026-12-22"', f'"dateModified": "{CHECKED}"')
        t = re.sub(r"<!--pr-->.*?<!--/pr-->", "", t, flags=re.S)
        rate = {("acc", False): ("Passed first time", "83% in 2025"), ("acc", True): ("النجاح من المحاولة الأولى", "٨٣٪ في ٢٠٢٥")}.get((lv, ar))
        if rate:
            t = t.replace("</tbody>", f'<!--pr--><tr><th scope="row">{rate[0]}</th><td class="one">{a(PATHS["rate"][i], rate[1])}</td></tr><!--/pr--></tbody>', 1)
        else:
            r = ("النجاح من المحاولة الأولى", "لم تُنشر بعد", "٧٩٪ في ٢٠٢٥") if ar else ("Passed first time", "Not published yet", "79% in 2025")
            hd = [strip(x) for x in re.findall(r'<th scope="col">(.*?)</th>', t)[:2]]
            t = t.replace("</tbody>", f'<!--pr--><tr><th scope="row">{r[0]}</th><td data-l="{hd[0]}"><span>{r[1]}</span></td><td data-l="{hd[1]}"><span>{a(PATHS["rate"][i], r[2])}</span></td></tr><!--/pr--></tbody>', 1)
            t = t.replace("ICF’s candidate guide says it comes with 30 extra minutes.", "ICF’s PCC candidate guide gives 30 extra minutes, in a section written for the earlier exam, so confirm it for the new one.")
            t = t.replace("ويذكر دليل المرشح أنه يأتي مع ٣٠ دقيقة إضافية.", "ويذكر دليل مرشح PCC من ICF مدة ٣٠ دقيقة إضافية، في جزء كُتب للاختبار السابق، فتأكد منها للاختبار الجديد.")
        x = re.search(r'<h2>(Taking the exam in Arabic|أداء الاختبار بالعربية)</h2><p>.*?</p>', t, flags=re.S)
        more = {"acc": ("arabic", "ethics"), "pcc": ("arabic", "worst")}[lv]
        t = re.sub(r"<!--gl-->.*?<!--/gl-->", "", t, flags=re.S)
        x = re.search(r'<h2>(Taking the exam in Arabic|أداء الاختبار بالعربية)</h2><p>.*?</p>', t, flags=re.S)
        s1 = (f"الخطوات كاملة في {a(PATHS['arabic'][2], 'دليل أداء اختبار ICF بالعربية')}." if ar else f"The steps are in our {a(PATHS['arabic'][1], 'guide to taking the ICF exam in Arabic')}.")
        t = t[:x.end()] + f"<!--gl--><p>{s1}</p><!--/gl-->" + t[x.end():]
        y = re.search(r"<h2>(What the ACC Exam covers|ماذا يغطي اختبار ACC|How the new exam runs|كيف يسير الاختبار الجديد)</h2>(<p>.*?</p>){2}", t, flags=re.S)
        s2 = {("ethics", False): f"Start with {a(PATHS['ethics'][1], 'the Code of Ethics for the ACC Exam, in six situations')}.",
              ("ethics", True): f"ابدأ من {a(PATHS['ethics'][2], 'مدونة الأخلاقيات لاختبار ACC في ستة مواقف')}.",
              ("worst", False): f"See {a(PATHS['worst'][1], 'how to find the best and the worst response')}, with a worked example.",
              ("worst", True): f"اقرأ {a(PATHS['worst'][2], 'كيف تجد أفضل استجابة وأسوأها')}، مع مثال محلول."}[(more[1], ar)]
        t = t[:y.end()] + f"<!--gl--><p>{s2}</p><!--/gl-->" + t[y.end():]
    elif f.count("/") <= 3 and f != "exam-prep/index.html" and f != "exam-prep/ar/index.html" and "sample" not in f and "free-" not in f:
        t = re.sub(r"<!--gl-->.*?<!--/gl-->", "", t, flags=re.S)
        ks = ("ethics" if lv == "acc" else "worst", "rate", "arabic")
        box = '<!--gl--><p class="lks" style="margin-top:18px">' + "".join(f'<a href="{PATHS[k][i]}">{FOOT[k][1 if ar else 0]}</a>' for k in ks) + "</p><!--/gl-->"
        t = re.sub(r'(<a class="btn o"[^>]*href="exam-guide/">[^<]*</a>)', lambda m: m.group(1) + box, t, count=1)
    return t


def pdf_link(t, f):
    """Free PDF of the ten Arabic ACC questions (made by exam_pdf.py)."""
    if f != "exam-prep/acc/ar/sample-questions/index.html":
        return t
    t = re.sub(r"<!--pdf-->.*?<!--/pdf-->", "", t, flags=re.S)
    x = ('<!--pdf--><section class="s soft"><div class="wrap" style="display:block"><h2>خذ الأسئلة معك</h2><p class="ld" style="margin-bottom:22px">الأسئلة العشرة وإجاباتها في ملف PDF، مجاناً ودون تسجيل. يمكنك طباعته أو إرساله إلى زملائك.</p>'
         '<div class="cta"><a class="btn a" style="flex:0 1 320px" href="/exam-prep/assets/icf-acc-sample-questions-arabic.pdf">نزّل ملف PDF</a></div></div></section><!--/pdf-->')
    i = t.index("</section>", t.rindex("</article>")) + len("</section>")
    return t[:i] + x + t[i:]


def build_exam_pages(root):
    for f, ar in old_pages():
        p = os.path.join(root, f)
        t = open(p, encoding="utf-8").read()
        t = pdf_link(guide_edits(t, f, ar), f)
        if f in ("exam-prep/index.html", "exam-prep/ar/index.html"):
            t = hub(t, ar)
        t = t.replace('{"@type": "Person", "name": "Hisham Elsaied", "url": "https://hishamelsaied.com/about/"}', json.dumps(PERSON, ensure_ascii=False))
        put(p, finish(t, ar))
    for key in PATHS:
        for ar in (False, True):
            p, t = new_page(root, key, ar)
            put(p, finish(t, ar))
    return [(PATHS[k][1], PATHS[k][2]) for k in PATHS]
