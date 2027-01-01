"""Builds hishamelsaied.com from src/ into the repository root.

Run:  python3 build.py
Edit page content in src/<page>.html, shared styles in src/site.css,
shared script in src/site.js, and page titles/descriptions below.
"""
import json
import os
import re
import shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "src")
SITE = "https://hishamelsaied.com"
import hashlib as _h
UPDATED = "2" + _h.md5(b"".join(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "src", f), "rb").read() for f in ("site.css", "rtl.css", "site.js", "selfcheck.js", "resources.js", "shop-download.js", "shop-library.js"))).hexdigest()[:9]
# Cloudflare Web Analytics (free, no cookies, no personal data). Paste the site token to switch visitor counting on.
CF_TOKEN = "d1a2b371a36f49f2816c70159565f88a"
BEACON = ("\n<script type=\"module\" defer src=\"https://static.cloudflareinsights.com/beacon.min.js\" data-cf-beacon='{\"token\": \"" + CF_TOKEN + "\"}'></script>") if CF_TOKEN else ""

PERSON_ID = SITE + "/#person"
BUSINESS_ID = SITE + "/#business"
GCC = ["United Arab Emirates", "Saudi Arabia", "Oman", "Kuwait", "Qatar", "Bahrain"]

ART_DATES = {"art-ai-blame": "2027-01-01", "art-choose-speaker": "2026-12-28", "art-coaching-cost": "2026-12-28", "art-transition-plan": "2026-12-25", "art-passed-over": "2026-12-25", "art-succession": "2026-12-21", "art-strategic": "2026-12-21", "art-hipo": "2026-12-15", "art-hrbp": "2026-12-15", "art-choose-trainer": "2026-12-14", "art-leadership-training": "2026-12-14", "art-training-impact": "2026-12-14", "art-first-90-days": "2026-11-16", "art-coaching-mentoring": "2026-11-16", "art-future-of-work": "2026-11-16", "art-ai-coaching": "2026-11-16", "art-ceo-ai": "2026-11-16", "art-first-gm": "2026-11-16", "art-numbers": "2026-11-17", "art-evidence": "2026-11-18", "art-feedback": "2026-11-18", "art-psych-safety": "2026-11-18", "art-hr-director": "2026-11-25", "art-presence": "2026-11-25", "art-imposter": "2026-11-25", "art-boss": "2026-11-25", "art-peers": "2026-12-04", "art-delegation": "2026-12-04", "art-multicultural": "2026-12-04", "art-icf": "2026-12-04", "art-coaching-process": "2026-12-09", "art-hogan": "2026-12-09", "art-seat-table": "2026-12-09", "art-director-promo": "2026-12-09"}

PAGES = [
    {
        "key": "home", "path": "/", "nav": None,
        "title": "Hisham Elsaied | Executive Coach and Trainer in Dubai",
        "desc": "Executive coach, trainer and speaker in Dubai on leadership in the age of AI. For leaders and HR across the GCC. ICF PCC, FCIPD. Arabic and English.",
    },
    {
        "key": "coaching", "path": "/coaching/", "nav": "Coaching",
        "title": "Executive Coach in the UAE | Coaching for Leaders and HR",
        "desc": "Executive coaching in the UAE for leaders and HR directors whose job is changing with AI. ICF PCC coach in Dubai, in Arabic and English.",
    },
    {
        "key": "organisations", "path": "/coaching-for-organisations/", "nav": "For organisations",
        "title": "Executive Coaching for Organisations in the UAE | Hisham Elsaied",
        "desc": "How Hisham Elsaied, ICF PCC executive coach in Dubai, coaches leaders for organisations: three-way goals, clear confidentiality, and measured change.",
    },
    {
        "key": "speaking", "path": "/speaking/", "nav": "Speaking and workshops",
        "title": "HR and Leadership Keynote Speaker, Dubai and Abu Dhabi",
        "desc": "HR and leadership speaker in Dubai and Abu Dhabi on how AI is changing the workplace. Former regional HR director. Keynotes and masterclasses in Arabic and English.",
    },
    {
        "key": "media", "path": "/media/", "nav": "Media",
        "title": "Media: Articles, Podcasts and Interviews | Hisham Elsaied",
        "desc": "Articles, podcasts and talks by Hisham Elsaied on leadership, HR and working across cultures: Campaign Middle East, HBR Arabia, The HR Observer, greytFM.",
    },
    {
        "key": "about", "path": "/about/", "nav": "About",
        "title": "About Hisham Elsaied, FCIPD, ICF PCC | Executive Coach, Dubai",
        "desc": "Former regional HR director, 20+ years across the GCC, Europe and North America. ICF PCC, FCIPD, Hogan Certified. Adjunct Faculty at PwC Academy and EY.",
    },
    {
        "key": "profile", "path": "/hisham-elsaied/", "nav": "Profile and sources",
        "title": "Hisham Elsaied: Biography, Career, Books and Sources",
        "desc": "Who is Hisham Elsaied? Biography of the Dubai executive coach, trainer, speaker and author: career, credentials, books, talks, photos and outside sources.",
    },
    {
        "key": "arabic-coach", "path": "/arabic-speaking-executive-coach-uae/", "nav": "Arabic-speaking coach",
        "title": "Arabic-Speaking Executive Coach in Dubai | Hisham Elsaied",
        "desc": "ICF PCC executive coach in Dubai who coaches in Arabic and English. For HR leaders and senior leaders across the UAE, Saudi Arabia and the Gulf.",
    },
    {
        "key": "loc-abu-dhabi", "path": "/executive-coach-abu-dhabi/", "nav": "Executive coach in Abu Dhabi",
        "title": "Executive and Leadership Coach in Abu Dhabi | ICF PCC",
        "desc": "Executive and leadership coaching in Abu Dhabi for senior leaders and HR leaders, in person and online, in Arabic and English. ICF PCC coach, 20 years in HR.",
    },
    {
        "key": "loc-saudi", "path": "/executive-coach-saudi-arabia/", "nav": "Executive coach in Saudi Arabia",
        "title": "Executive Coach in Riyadh and Saudi Arabia | Hisham Elsaied",
        "desc": "Executive coaching for HR leaders and senior leaders in Riyadh, Jeddah and across Saudi Arabia, online and in person, in Arabic and English. ICF PCC.",
    },
    {
        "key": "presence-coach", "path": "/executive-presence-coach-uae/", "nav": "Executive presence coaching",
        "title": "Executive Presence Coach in Dubai, UAE | Hisham Elsaied",
        "desc": "Executive presence and communication coaching in Dubai, Abu Dhabi and the GCC. Prepare for boards, senior meetings and talks, in Arabic and English. ICF PCC.",
    },
    {
        "key": "new-leaders", "path": "/leadership-coach-new-directors-general-managers/", "nav": "Coaching for new directors and GMs",
        "title": "Leadership Coach for New Directors and GMs | Dubai, UAE",
        "desc": "One-to-one coaching for first-time directors, heads of function and general managers in the UAE and GCC. ICF PCC coach, 20 years in HR. Arabic and English.",
    },
    {
        "key": "hr-career", "path": "/career-coach-hr-professionals/", "nav": "Career coaching for HR professionals",
        "title": "Career Coach for HR Professionals | Dubai, UAE and GCC",
        "desc": "Career coaching for HR professionals moving into manager, business partner and director roles. Former regional HR director, ICF PCC. Arabic and English.",
    },
    {
        "key": "ai-speaker", "path": "/ai-leadership-keynote-speaker/", "nav": "AI and leadership keynote speaker",
        "title": "AI Keynote Speaker in Dubai and Abu Dhabi | Hisham Elsaied",
        "desc": "AI keynote speaker in Dubai for HR conferences, leadership and corporate events in Abu Dhabi, the UAE and the GCC. Talks in Arabic and English.",
    },
    {
        "key": "training", "path": "/training/", "nav": "Training",
        "title": "Corporate Trainer in Dubai | Leadership and HR Training",
        "desc": "Corporate trainer in Dubai. In-house leadership and HR training, including for managers whose teams use AI. UAE and GCC, in Arabic and English.",
    },
    {
        "key": "tr-leadership", "path": "/leadership-training-uae/", "nav": "Leadership training in Dubai and Abu Dhabi",
        "title": "Leadership Training in Dubai and Abu Dhabi | In-House Programmes",
        "desc": "In-house leadership and management training in Dubai, Abu Dhabi and the GCC for new managers, experienced managers and senior leaders. Arabic and English.",
    },
    {
        "key": "tr-hr", "path": "/hr-training-uae/", "nav": "HR training in the UAE",
        "title": "HR Training in the UAE | In-House Courses for HR Teams",
        "desc": "In-house HR training in the UAE and GCC: strategic HR, HR business partnering, workforce planning, interviewing, talent and AI in HR. By a former HR director.",
    },
    {
        "key": "tr-arabic", "path": "/arabic-speaking-corporate-trainer-uae/", "nav": "Arabic-speaking corporate trainer",
        "title": "Arabic-Speaking Corporate Trainer in Dubai and the UAE",
        "desc": "Arabic-speaking corporate trainer in Dubai for leadership, management and HR training. Sessions in Arabic, English or both, across the UAE and the GCC.",
    },
    {
        "key": "tr-saudi", "path": "/leadership-training-saudi-arabia/", "nav": "Leadership training in Saudi Arabia",
        "title": "Leadership and HR Training in Riyadh and Saudi Arabia",
        "desc": "In-house leadership, management and HR training in Riyadh, Jeddah and across Saudi Arabia, in Arabic and English, in person or live online.",
    },
    {
        "key": "tr-cq", "path": "/cultural-intelligence-training-uae/", "nav": "Cultural intelligence (CQ) training",
        "title": "Cultural Intelligence (CQ) Training in Dubai and the UAE",
        "desc": "Cultural intelligence (CQ) training for managers and multicultural teams in the UAE and GCC, by a CQ Certified Trainer. Workshops in Arabic and English.",
    },
    {
        "key": "self-check", "path": "/hr-self-check/", "nav": "HR self-check",
        "title": "How Does Your CEO See HR? Free Self-Check | Hisham Elsaied",
        "desc": "A free 3-minute self-check for HR managers and directors in the Gulf. 15 questions, with a results dashboard and heat map sent to you by email.",
    },
    {
        "key": "shop", "path": "/shop/", "nav": "Shop",
        "title": "Leadership Ebooks, Audiobooks and Exam Prep | Hisham Elsaied",
        "desc": "Leadership ebooks and audiobooks from $4.99, FirstSit exam prep for the ICF ACC and PCC exams, and single coaching sessions with Hisham Elsaied.",
    },
    {
        "key": "newsletter", "path": "/newsletter/", "nav": "Newsletter",
        "title": "Can I close the door? | Newsletter by Hisham Elsaied",
        "desc": "A free weekly leadership newsletter by Hisham Elsaied, executive coach in Dubai and former HR director. One honest conversation about work, every week.",
    },
    {
        "key": "books", "path": "/books/", "nav": "Books",
        "title": "Books by Hisham Elsaied | The Moving Line, The Hidden Board",
        "desc": "Seven books by Hisham Elsaied, executive coach in Dubai, on leading people, work and AI, from The Old Job and Ask, Then Tell to The Moving Line.",
    },
    {
        "key": "insights", "path": "/insights/", "nav": "Insights",
        "title": "Coaching, Leadership and HR Insights | Hisham Elsaied",
        "desc": "Articles by Hisham Elsaied, ICF PCC executive coach in Dubai, on choosing a coach, coaching in Arabic, and what AI changes for leaders in the Gulf.",
    },
    {
        "key": "art-choose-coach", "path": "/insights/how-to-choose-an-executive-coach-uae/", "nav": "How to choose an executive coach in the UAE",
        "title": "How to Choose an Executive Coach in the UAE: 6 Checks",
        "desc": "Six checks before hiring an executive coach in Dubai or the UAE: credential, coaching hours, business experience, culture, language and fit.",
    },
    {
        "key": "art-coaching-in-arabic", "path": "/insights/coaching-in-arabic/", "nav": "Coaching in Arabic",
        "title": "Coaching in Arabic: Why the Language of the Session Matters",
        "desc": "Why coaching in Arabic and English helps leaders in the Gulf, what research says about language and decisions, and how a bilingual coach uses both.",
    },
    {
        "key": "art-ai-leaders", "path": "/insights/ai-and-leadership-gulf/", "nav": "What AI changes for leaders in the Gulf, and what it doesn't",
        "title": "What AI Changes for Leaders in the Gulf, and What It Doesn't",
        "desc": "AI is changing work fastest in the Gulf. What leaders bring to coaching now, and the parts of leadership a machine can't carry.",
    },
    {
        "key": "art-first-90-days", "path": "/insights/first-90-days-hr-director-gulf/", "nav": "Your first 90 days as an HR director in the Gulf",
        "title": "Your First 90 Days as an HR Director in the Gulf",
        "desc": "What to do and what to avoid in your first three months as an HR director in the UAE or GCC, from a former regional HR director turned executive coach.",
    },
    {
        "key": "art-coaching-mentoring", "path": "/insights/coaching-mentoring-or-training/", "nav": "Coaching, mentoring or training: which do you need?",
        "title": "Coaching, Mentoring or Training: Which Do You Need?",
        "desc": "The difference between executive coaching, mentoring and training, when each one works, and how to choose for yourself or a leader in your team.",
    },
    {
        "key": "art-future-of-work", "path": "/insights/future-of-work-gcc-hr-leaders/", "nav": "The future of work in the GCC: what changes for HR leaders",
        "title": "Future of Work in the GCC: What Changes for HR Leaders by 2030",
        "desc": "What the research says about jobs, skills and AI in the Gulf to 2030, and what it means for HR leaders in the UAE and the GCC in practice.",
    },
    {
        "key": "art-ai-coaching", "path": "/insights/will-ai-replace-human-coaches/", "nav": "Will AI coaching replace human coaches?",
        "title": "Will AI Coaching Replace Human Coaches? A Coach's Answer",
        "desc": "What the research says about AI coaching versus human coaching, where AI helps, where it falls short, and what that means if you are choosing a coach.",
    },
    {
        "key": "art-ceo-ai", "path": "/insights/leading-when-the-ceo-wants-ai-results/", "nav": "Leading people when the CEO wants AI results yesterday",
        "title": "Leading People When the CEO Wants AI Results Yesterday",
        "desc": "How leaders and HR can handle pressure for fast AI results without losing their people: what research says about AI returns, and a practical way through.",
    },
    {
        "key": "art-first-gm", "path": "/insights/first-time-general-manager-mistakes/", "nav": "First-time general manager: the mistakes I see most",
        "title": "First-Time General Manager: The Mistakes I See Most",
        "desc": "The common mistakes leaders make in their first general manager or enterprise role, why they happen, and what helps, from an executive coach in Dubai.",
    },
    {
        "key": "art-numbers", "path": "/insights/executive-coaching-gulf-statistics/", "nav": "Executive coaching in the Gulf: what the numbers say",
        "title": "Executive Coaching in the Gulf: Statistics and What They Mean",
        "desc": "Key figures on coaching in the Middle East from the ICF 2025 Global Coaching Study, and what they mean for HR leaders hiring an executive coach.",
    },
    {
        "key": "art-evidence", "path": "/insights/does-executive-coaching-work/", "nav": "Does executive coaching work? What the research says",
        "title": "Does Executive Coaching Work? What the Research Actually Says",
        "desc": "What randomised trials and meta-analyses show about executive coaching: a moderate positive effect, where the evidence is weaker, and what it means for HR.",
    },
    {
        "key": "art-feedback", "path": "/insights/why-feedback-backfires/", "nav": "Why a third of feedback makes performance worse",
        "title": "Why a Third of Feedback Makes Performance Worse (and What Works)",
        "desc": "In studies of 607 feedback effects, over a third made performance worse. Why it happens, five checks before you give feedback, and the Gulf context.",
    },
    {
        "key": "art-psych-safety", "path": "/insights/psychological-safety-gulf-teams/", "nav": "Psychological safety in Gulf teams",
        "title": "Psychological Safety in Gulf Teams: What Leaders Can Actually Do",
        "desc": "What psychological safety means, what the research shows, why it's harder in hierarchical workplaces, and six things leaders in the Gulf can do this month.",
    },
    {
        "key": 'art-hr-director', "path": '/insights/how-to-become-hr-director-uae/', "nav": 'How to become an HR director in the UAE and the Gulf',
        "title": 'How to Become an HR Director in the UAE and Gulf',
        "desc": 'What gets HR managers appointed to director roles in the UAE and GCC, the common routes, the mistakes that hold people back, and a 12-month plan.',
    },
    {
        "key": 'art-presence', "path": '/insights/executive-presence-gulf/', "nav": 'Executive presence in the Gulf: what it is and how to build it',
        "title": 'Executive Presence: What It Is and How to Build It in the Gulf',
        "desc": 'What research says executive presence is made of, why it affects promotions, what changes in Gulf boardrooms, and six practical ways to build it.',
    },
    {
        "key": 'art-imposter', "path": '/insights/imposter-syndrome-after-promotion/', "nav": 'Imposter syndrome after a promotion',
        "title": 'Imposter Syndrome After a Promotion: What Helps',
        "desc": 'Why imposter feelings often peak in a new senior role, what the research says, and practical steps that help, from an executive coach in Dubai.',
    },
    {
        "key": 'art-boss', "path": '/insights/how-to-manage-a-difficult-boss/', "nav": 'How to manage a difficult boss',
        "title": 'How to Manage a Difficult Boss: A Guide for Gulf Leaders',
        "desc": "How to work with a difficult manager: understand what drives them, raise it the right way in a Gulf workplace, what to say, and when it's time to leave.",
    },
    {
        "key": 'art-peers', "path": '/insights/managing-former-peers-after-promotion/', "nav": 'Promoted above your former peers',
        "title": 'Managing Former Peers After a Promotion: A Practical Guide',
        "desc": 'How to lead people who used to be your colleagues: the first two weeks, friendship and fairness, Gulf workplace nuances, and how to handle the first test.',
    },
    {
        "key": 'art-delegation', "path": '/insights/how-to-delegate-senior-leaders/', "nav": 'How to delegate when you step up',
        "title": 'How to Delegate as a New Director or Senior Leader',
        "desc": 'Why capable leaders hold on to work, the four levels of delegation, how to hand over outcomes, and what changes when delegating in Gulf organisations.',
    },
    {
        "key": 'art-multicultural', "path": '/insights/leading-multicultural-teams-uae/', "nav": 'Leading multicultural teams in the UAE',
        "title": 'Leading Multicultural Teams in the UAE: What Works',
        "desc": 'What cultural intelligence research shows, where diverse teams in the UAE and Gulf trip up, and six practical things leaders can do this month.',
    },
    {
        "key": 'art-icf', "path": '/insights/icf-acc-pcc-mcc-coach-credentials/', "nav": 'ICF coach credentials explained: ACC, PCC and MCC',
        "title": 'ACC, PCC and MCC Explained: Which ICF Credential Do I Need?',
        "desc": 'ICF ACC, PCC and MCC compared: training hours, coaching hours, exams and renewal. Which credential to apply for, and how to check a coach before hiring.',
    },
    {
        "key": 'art-coaching-process', "path": '/insights/what-to-expect-executive-coaching/', "nav": 'What to expect from executive coaching',
        "title": 'What to Expect From Executive Coaching, Step by Step',
        "desc": 'How executive coaching works from first call to last session: goals, confidentiality, feedback, what happens in a session, and how to make the most of it.',
    },
    {
        "key": 'art-hogan', "path": '/insights/hogan-assessment-explained/', "nav": 'Hogan assessments explained: HPI, HDS and MVPI',
        "title": 'Hogan Assessments Explained: HPI, HDS and MVPI',
        "desc": 'What the Hogan HPI, HDS and MVPI measure, the eleven derailers, how to read your report, and how organisations in the Gulf can use Hogan well.',
    },
    {
        "key": 'art-seat-table', "path": '/insights/hr-seat-at-the-table/', "nav": 'How HR leaders earn a seat at the table',
        "title": 'How HR Leaders Earn a Seat at the Table',
        "desc": 'What CEOs want from their HR leader, why capable HR leaders miss out on influence, and six ways to build credibility with the executive team in the Gulf.',
    },
    {
        "key": 'art-transition-plan', "path": '/insights/leadership-transition-plan/', "nav": 'Leadership transition plan',
        "title": 'Leadership Transition Plan: Moving Into a Bigger Role',
        "desc": 'A leadership transition plan and checklist for new directors and GMs: before you start, the first 30 and 90 days, the first year, and what to stop doing.',
    },
    {
        "key": 'art-passed-over', "path": '/insights/passed-over-for-promotion/', "nav": 'Passed over for promotion',
        "title": 'Passed Over for Promotion? What to Do Next',
        "desc": 'Why strong performers get passed over for promotion, the four questions to ask the person who decided, and how to choose between staying and leaving.',
    },
    {
        "key": 'art-director-promo', "path": '/insights/how-to-get-promoted-to-director/', "nav": 'How to get promoted to director',
        "title": "How to Get Promoted to Director: A Former HR Director's Plan",
        "desc": 'The manager to director transition from someone who sat on the HR side: what decision-makers look for, a 12-month plan, and why good managers stay stuck.',
    },
    {
        "key": 'art-choose-trainer', "path": '/insights/how-to-choose-a-corporate-trainer-uae/', "nav": 'How to choose a corporate trainer in the UAE',
        "title": 'How to Choose a Corporate Trainer in the UAE: 8 Questions',
        "desc": 'Eight questions to ask before hiring a corporate trainer in Dubai or the UAE: needs analysis, experience, practice, language, follow-up and measuring impact.',
    },
    {
        "key": 'art-leadership-training', "path": '/insights/does-leadership-training-work/', "nav": 'Does leadership training work?',
        "title": 'Does Leadership Training Work? What the Research Says',
        "desc": 'What a meta-analysis of 300+ studies shows about leadership training, the design choices that make it work, and what changes for programmes in the Gulf.',
    },
    {
        "key": 'art-training-impact', "path": '/insights/how-to-measure-training-impact/', "nav": 'How to measure training impact',
        "title": "Measuring Training Impact: Kirkpatrick's Four Levels in Practice",
        "desc": "A practical way to measure whether training changed behaviour at work, using Kirkpatrick's four levels, manager ratings and a simple three-month check.",
    },
    {
        "key": 'art-hipo', "path": '/insights/how-to-identify-high-potential-employees/', "nav": 'How to identify high-potential employees',
        "title": 'How to Identify High-Potential Employees: A Practical Guide',
        "desc": "Why high performers aren't always high potentials, what the research shows, what to look for beyond results, and a fair process for Gulf organisations.",
    },
    {
        "key": 'art-hrbp', "path": '/insights/how-to-become-strategic-hr-business-partner/', "nav": 'How to become a strategic HR business partner',
        "title": 'How to Become a Strategic HR Business Partner',
        "desc": 'What an HR business partner does, why so many get stuck in operations, six ways to become more strategic, and what changes for HRBPs in the UAE and the Gulf.',
    },
    {
        "key": 'art-succession', "path": '/insights/succession-planning-uae/', "nav": 'Succession planning in the UAE',
        "title": 'Succession Planning in the UAE: A Practical Guide for HR',
        "desc": 'How to build a succession plan in six steps, why many plans fail, what the research says about hiring from outside, and what to consider in UAE organisations.',
    },
    {
        "key": 'art-strategic', "path": '/insights/how-to-think-more-strategically/', "nav": 'How to think more strategically',
        "title": 'How to Think More Strategically as a Leader',
        "desc": "What 'be more strategic' really means, the six skills behind strategic thinking, and seven habits for new directors and senior leaders in the Gulf.",
    },
    {
        "key": 'art-ai-blame', "path": '/insights/who-is-responsible-when-ai-gets-it-wrong/', "nav": 'Who is responsible when AI gets it wrong at work?',
        "title": 'Who Is Responsible When AI Gets It Wrong at Work?',
        "desc": 'When AI makes a mistake at work, a person still answers for it. What UAE and Saudi guidance says, what research shows, and four things to agree first.',
    },
    {
        "key": 'art-choose-speaker', "path": '/insights/how-to-choose-a-keynote-speaker-uae/', "nav": 'How to choose a keynote speaker in the UAE',
        "title": 'How to Choose a Keynote Speaker for a UAE Event',
        "desc": 'What to check before booking a keynote or AI speaker for a conference or leadership event in Dubai or Abu Dhabi, how to brief them, and the red flags.',
    },
    {
        "key": 'art-coaching-cost', "path": '/insights/executive-coaching-cost-uae/', "nav": 'What executive coaching costs in the UAE',
        "title": 'Executive Coaching Cost in the UAE: How to Budget',
        "desc": 'What drives executive coaching fees in Dubai and the UAE, what the published data shows, hourly versus engagement pricing, and how HR can build a budget.',
    },
    {
        "key": "resources", "path": "/resources/", "nav": "Resources",
        "title": "Free Tools and Templates for Leaders and HR | Hisham Elsaied",
        "desc": "Free tools, templates and guides for HR leaders and senior leaders in the Gulf, in English and Arabic: planners, checklists, coaching questions and more.",
    },
    {
        "key": "res-picker", "path": "/resources/which-support/", "nav": "Coaching, mentoring or training?",
        "title": "Coaching, Mentoring or Training? A Free 2-Minute Tool",
        "desc": "Six questions to work out whether you, or a leader in your team, needs coaching, mentoring or training, with clear next steps.",
    },
    {
        "key": "res-planner", "path": "/resources/90-day-planner/", "nav": "First 90 days planner",
        "title": "First 90 Days Planner for New Leaders (Free Tool)",
        "desc": "A free planner for your first three months in a new leadership role: who to meet, early wins and what success looks like. Save it as a PDF.",
    },
    {
        "key": "res-feedback", "path": "/resources/feedback-builder/", "nav": "Feedback conversation builder",
        "title": "Feedback Conversation Builder for Managers (Free Tool)",
        "desc": "A free tool that turns your notes into a clear, respectful feedback conversation, for praise or for something you'd like to change. In English and Arabic.",
    },
    {
        "key": "res-transition", "path": "/resources/leadership-transition-check/", "nav": "Leadership transition check",
        "title": "Leadership Transition Check for New Directors and GMs (Free)",
        "desc": "Eighteen statements for anyone in their first year as a director, head of function or GM. See where you're on track and where to focus next. Free.",
    },
    {
        "key": 'res-hrd', "path": '/resources/hr-director-readiness/', "nav": 'HR director readiness check',
        "title": 'HR Director Readiness Check: Are You Ready for the Role? (Free)',
        "desc": 'A free 4-minute check for HR managers and business partners. Score six areas that decide director appointments in the Gulf, and see where to focus next.',
    },
    {
        "key": "contact", "path": "/contact/", "nav": "Contact",
        "title": "Contact Hisham Elsaied | Coaching, Training and Speaking, Dubai",
        "desc": "Enquire about executive coaching, in-house training, keynotes or workshops. Based in Dubai, working across the UAE and the GCC in Arabic and English.",
    },
]

PAGES_AR = [
    {
        "key": "home", "path": "/ar/", "nav": None,
        "title": "هشام السعيد | كوتش تنفيذي ومدرب للشركات في دبي",
        "desc": "كوتش تنفيذي ومدرب ومتحدث في دبي عن القيادة في عصر الذكاء الاصطناعي، للقادة والموارد البشرية في الخليج. معتمد ICF PCC وFCIPD. بالعربية والإنجليزية.",
    },
    {
        "key": "coaching", "path": "/ar/coaching/", "nav": "الكوتشينج",
        "title": "كوتش تنفيذي في الإمارات | الكوتشينج التنفيذي في دبي",
        "desc": "كوتشينج تنفيذي في الإمارات للقادة ومديري الموارد البشرية الذين يغيّر الذكاء الاصطناعي وظائفهم. كوتش معتمد ICF PCC في دبي، بالعربية والإنجليزية.",
    },
    {
        "key": "organisations", "path": "/ar/coaching-for-organisations/", "nav": "للمؤسسات",
        "title": "كوتشينج تنفيذي للمؤسسات في الإمارات | هشام السعيد",
        "desc": "كيف يعمل هشام السعيد، الكوتش التنفيذي المعتمد في دبي، مع المؤسسات: أهداف في لقاء ثلاثي، وسرية واضحة، وقياس لما تغيّر.",
    },
    {
        "key": "speaking", "path": "/ar/speaking/", "nav": "المحاضرات وورش العمل",
        "title": "متحدث رئيسي في القيادة والموارد البشرية | دبي وأبوظبي",
        "desc": "متحدث رئيسي في القيادة والموارد البشرية في دبي وأبوظبي، عن الطريقة التي يغيّر بها الذكاء الاصطناعي بيئة العمل. مدير إقليمي سابق للموارد البشرية. بالعربية والإنجليزية.",
    },
    {
        "key": "media", "path": "/ar/media/", "nav": "الإعلام",
        "title": "الإعلام: مقالات وبودكاست ومقابلات | هشام السعيد",
        "desc": "مقالات وبودكاست وكلمات ومقابلات لهشام السعيد حول القيادة والموارد البشرية والعمل بين الثقافات: هارفارد بزنس ريفيو العربية وCampaign Middle East وغيرها.",
    },
    {
        "key": "about", "path": "/ar/about/", "nav": "نبذة عني",
        "title": "هشام السعيد، FCIPD وICF PCC | كوتش ومدرب تنفيذي في دبي",
        "desc": "مدير إقليمي سابق للموارد البشرية بخبرة تزيد على ٢٠ عاماً في الخليج وأوروبا وأمريكا الشمالية. معتمد ICF PCC وFCIPD وHogan. عضو هيئة تدريس في أكاديمية PwC وEY.",
    },
    {
        "key": "profile", "path": "/ar/hisham-elsaied/", "nav": "السيرة والمصادر",
        "title": "هشام السعيد: السيرة والمسيرة المهنية والكتب والمصادر",
        "desc": "من هو هشام السعيد؟ سيرة الكوتش التنفيذي والمدرب والمتحدث والمؤلف المقيم في دبي: مسيرته واعتماداته وكتبه ومحاضراته وصوره ومصادر خارجية.",
    },
    {
        "key": "arabic-coach", "path": "/ar/arabic-speaking-executive-coach-uae/", "nav": "كوتش تنفيذي عربي",
        "title": "كوتش ومدرب تنفيذي عربي في دبي والإمارات | هشام السعيد",
        "desc": "كوتش تنفيذي ومدرب قيادات معتمد ICF PCC في دبي يعمل بالعربية والإنجليزية مع قادة الموارد البشرية والقيادات العليا في الإمارات والسعودية ودول الخليج.",
    },
    {
        "key": "loc-abu-dhabi", "path": "/ar/executive-coach-abu-dhabi/", "nav": "كوتش تنفيذي في أبوظبي",
        "title": "كوتش تنفيذي وقيادي في أبوظبي | هشام السعيد",
        "desc": "كوتشينج تنفيذي وقيادي في أبوظبي لكبار القادة وقادة الموارد البشرية، حضورياً وعن بُعد، بالعربية والإنجليزية. كوتش معتمد ICF PCC بخبرة ٢٠ عاماً.",
    },
    {
        "key": "loc-saudi", "path": "/ar/executive-coach-saudi-arabia/", "nav": "كوتش تنفيذي في السعودية",
        "title": "كوتش ومدرب تنفيذي في الرياض والسعودية | هشام السعيد",
        "desc": "كوتشينج تنفيذي لقادة الموارد البشرية وكبار القادة في الرياض وجدة وأنحاء السعودية، عبر الإنترنت وحضورياً، بالعربية والإنجليزية. معتمد ICF PCC.",
    },
    {
        "key": "presence-coach", "path": "/ar/executive-presence-coach-uae/", "nav": "كوتشينج الحضور القيادي",
        "title": "كوتش الحضور القيادي في دبي والإمارات | هشام السعيد",
        "desc": "كوتشينج الحضور القيادي والتواصل في دبي وأبوظبي والخليج: استعد لمجلس الإدارة والاجتماعات العليا والكلمات، بالعربية والإنجليزية. معتمد ICF PCC.",
    },
    {
        "key": "new-leaders", "path": "/ar/leadership-coach-new-directors-general-managers/", "nav": "كوتشينج لمديري الإدارات الجدد والمديرين العامين",
        "title": "كوتش ومدرب قيادات لمديري الإدارات الجدد والمديرين العامين",
        "desc": "كوتشينج فردي لمن يتولى منصب مدير إدارة أو رئيس قطاع أو مدير عام لأول مرة في الإمارات ودول الخليج. كوتش معتمد ICF PCC بخبرة ٢٠ عاماً في الموارد البشرية.",
    },
    {
        "key": "hr-career", "path": "/ar/career-coach-hr-professionals/", "nav": "كوتشينج مهني لمتخصصي الموارد البشرية",
        "title": "كوتش ومدرب مهني لمتخصصي الموارد البشرية | دبي والخليج",
        "desc": "كوتشينج مهني لمتخصصي الموارد البشرية الساعين إلى منصب مدير أو شريك أعمال أو مدير إدارة. مدير إقليمي سابق للموارد البشرية وكوتش معتمد ICF PCC.",
    },
    {
        "key": "ai-speaker", "path": "/ar/ai-leadership-keynote-speaker/", "nav": "متحدث عن الذكاء الاصطناعي والقيادة",
        "title": "متحدث عن الذكاء الاصطناعي في دبي وأبوظبي | هشام السعيد",
        "desc": "متحدث رئيسي عن الذكاء الاصطناعي في دبي لمؤتمرات الموارد البشرية وفعاليات القيادات والشركات في أبوظبي والإمارات والخليج، بالعربية والإنجليزية.",
    },
    {
        "key": "training", "path": "/ar/training/", "nav": "التدريب",
        "title": "مدرب للشركات في دبي | تدريب القيادات والموارد البشرية",
        "desc": "مدرب للشركات في دبي. برامج تدريبية داخلية في القيادة والموارد البشرية، ومنها ورش للمديرين الذين تستخدم فرقهم الذكاء الاصطناعي. في الإمارات والخليج، بالعربية والإنجليزية.",
    },
    {
        "key": "tr-leadership", "path": "/ar/leadership-training-uae/", "nav": "تدريب القيادات في دبي وأبوظبي",
        "title": "تدريب القيادات في دبي وأبوظبي | برامج تدريبية للمديرين",
        "desc": "برامج تدريبية داخلية في القيادة والإدارة في دبي وأبوظبي ودول الخليج للمديرين الجدد والمديرين ذوي الخبرة والقيادات العليا، بالعربية والإنجليزية.",
    },
    {
        "key": "tr-hr", "path": "/ar/hr-training-uae/", "nav": "تدريب الموارد البشرية في الإمارات",
        "title": "دورات تدريبية في الموارد البشرية في الإمارات | تدريب داخلي",
        "desc": "تدريب داخلي في الموارد البشرية في الإمارات والخليج: الموارد البشرية الاستراتيجية، وشراكة الأعمال، وتخطيط القوى العاملة، والمقابلات، والمواهب، والذكاء الاصطناعي.",
    },
    {
        "key": "tr-arabic", "path": "/ar/arabic-speaking-corporate-trainer-uae/", "nav": "مدرب عربي للشركات",
        "title": "مدرب عربي للشركات في دبي والإمارات | هشام السعيد",
        "desc": "مدرب عربي في دبي لتدريب القيادات والإدارة والموارد البشرية. جلسات بالعربية أو الإنجليزية أو كلتيهما في الإمارات ودول الخليج.",
    },
    {
        "key": "tr-saudi", "path": "/ar/leadership-training-saudi-arabia/", "nav": "تدريب القيادات في السعودية",
        "title": "تدريب القيادات والموارد البشرية في الرياض والسعودية",
        "desc": "برامج تدريبية داخلية في القيادة والإدارة والموارد البشرية في الرياض وجدة وأنحاء السعودية، بالعربية والإنجليزية، حضورياً أو مباشرة عبر الإنترنت.",
    },
    {
        "key": "tr-cq", "path": "/ar/cultural-intelligence-training-uae/", "nav": "تدريب الذكاء الثقافي (CQ)",
        "title": "تدريب الذكاء الثقافي (CQ) في دبي والإمارات | هشام السعيد",
        "desc": "تدريب الذكاء الثقافي (CQ) للمديرين والفرق متعددة الثقافات في الإمارات والخليج، على يد مدرب معتمد في CQ. ورش عمل بالعربية والإنجليزية.",
    },
    {
        "key": "self-check", "path": "/ar/hr-self-check/", "nav": "تقييم ذاتي لقادة الموارد البشرية",
        "title": "كيف يرى رئيسك التنفيذي الموارد البشرية؟ تقييم ذاتي مجاني",
        "desc": "تقييم ذاتي مجاني في ٣ دقائق لمديري الموارد البشرية في الخليج. ١٥ سؤالاً، وتصلك لوحة النتائج والخريطة الحرارية على بريدك الإلكتروني.",
    },
    {
        "key": "shop", "path": "/ar/shop/", "nav": "المتجر",
        "title": "المتجر: كتب وتحضير لاختبارات ICF وكوتشينج | هشام السعيد",
        "desc": "كتب إلكترونية وصوتية في القيادة ابتداءً من ٤٫٩٩ دولار، وتطبيق FirstSit لاختباري ACC وPCC، وجلسات كوتشينج فردية مع هشام السعيد.",
    },
    {
        "key": "newsletter", "path": "/ar/newsletter/", "nav": "النشرة الأسبوعية",
        "title": "ممكن أقفل الباب؟ | نشرة هشام السعيد عن القيادة والعمل",
        "desc": "نشرة أسبوعية مجانية عن القيادة والموارد البشرية يكتبها هشام السعيد، كوتش تنفيذي في دبي ومدير موارد بشرية سابق. حديث صريح واحد عن العمل كل أسبوع.",
    },
    {
        "key": "books", "path": "/ar/books/", "nav": "الكتب",
        "title": "كتب هشام السعيد | The Moving Line و The Hidden Board",
        "desc": "كتب هشام السعيد، الكوتش التنفيذي في دبي، عن القيادة والعمل والذكاء الاصطناعي والعقل البشري.",
    },
    {
        "key": "insights", "path": "/ar/insights/", "nav": "مقالات",
        "title": "مقالات عن الكوتشينج والقيادة والموارد البشرية في الخليج",
        "desc": "مقالات لهشام السعيد، الكوتش التنفيذي المعتمد في دبي، عن اختيار الكوتش، والكوتشينج بالعربية، وأثر الذكاء الاصطناعي على القادة.",
    },
    {
        "key": "art-choose-coach", "path": "/ar/insights/how-to-choose-an-executive-coach-uae/", "nav": "كيف تختار كوتش تنفيذي في الإمارات",
        "title": "كيف تختار كوتش تنفيذي في الإمارات: ٦ أمور تتحقق منها",
        "desc": "ستة أمور تتحقق منها قبل التعاقد مع كوتش تنفيذي في دبي أو الإمارات: الاعتماد والساعات والخبرة والثقافة واللغة والملاءمة.",
    },
    {
        "key": "art-coaching-in-arabic", "path": "/ar/insights/coaching-in-arabic/", "nav": "الكوتشينج بالعربية",
        "title": "الكوتشينج بالعربية: لماذا تهم لغة الجلسة",
        "desc": "لماذا يفيد الكوتشينج بالعربية والإنجليزية القادة في الخليج، وماذا تقول الأبحاث عن اللغة والقرار، وكيف يستخدم الكوتش اللغتين.",
    },
    {
        "key": "art-ai-leaders", "path": "/ar/insights/ai-and-leadership-gulf/", "nav": "ما الذي يغيّره الذكاء الاصطناعي للقادة في الخليج",
        "title": "ما الذي يغيّره الذكاء الاصطناعي للقادة في الخليج",
        "desc": "الذكاء الاصطناعي يغيّر العمل في الخليج بسرعة. ما الذي يحمله القادة إلى الكوتشينج اليوم، وما الذي لا تستطيع الآلة حمله.",
    },
    {
        "key": "art-first-90-days", "path": "/ar/insights/first-90-days-hr-director-gulf/", "nav": "أول ٩٠ يوماً لك كمدير موارد بشرية في الخليج",
        "title": "أول ٩٠ يوماً لك كمدير موارد بشرية في الخليج",
        "desc": "ما الذي تفعله وما الذي تتجنبه في أشهرك الثلاثة الأولى كمدير موارد بشرية في الإمارات أو الخليج، من مدير موارد بشرية إقليمي سابق أصبح كوتشاً تنفيذياً.",
    },
    {
        "key": "art-coaching-mentoring", "path": "/ar/insights/coaching-mentoring-or-training/", "nav": "الكوتشينج أم الإرشاد أم التدريب؟",
        "title": "الكوتشينج التنفيذي أم الإرشاد أم التدريب: أيها تحتاج فعلاً؟",
        "desc": "الفرق بين الكوتشينج التنفيذي والإرشاد (المنتورينج) والتدريب، ومتى ينفع كل منها، وكيف تختار لنفسك أو لقائد في مؤسستك في الخليج.",
    },
    {
        "key": "art-future-of-work", "path": "/ar/insights/future-of-work-gcc-hr-leaders/", "nav": "مستقبل العمل في الخليج: ما الذي يتغير لقادة الموارد البشرية",
        "title": "مستقبل العمل في الخليج: ما الذي يتغير لقادة الموارد البشرية",
        "desc": "ماذا تقول الأبحاث عن الوظائف والمهارات والذكاء الاصطناعي في الخليج حتى ٢٠٣٠، وماذا يعني ذلك عملياً لقادة الموارد البشرية في الإمارات ودول الخليج.",
    },
    {
        "key": "art-ai-coaching", "path": "/ar/insights/will-ai-replace-human-coaches/", "nav": "هل يحل الكوتش الآلي محل الكوتش البشري؟",
        "title": "هل سيحل الكوتشينج بالذكاء الاصطناعي محل الكوتش البشري؟",
        "desc": "ماذا تقول الأبحاث عن الكوتشينج بالذكاء الاصطناعي مقارنة بالكوتش البشري، وأين يفيد وأين يقصر، وماذا يعني ذلك إذا كنت تختار كوتشاً.",
    },
    {
        "key": "art-ceo-ai", "path": "/ar/insights/leading-when-the-ceo-wants-ai-results/", "nav": "قيادة الناس حين يريد الرئيس التنفيذي نتائج الذكاء الاصطناعي فوراً",
        "title": "قيادة الناس حين يريد الرئيس التنفيذي نتائج الذكاء الاصطناعي فوراً",
        "desc": "كيف يتعامل القادة والموارد البشرية مع الضغط لتحقيق نتائج سريعة من الذكاء الاصطناعي دون خسارة فرقهم: ماذا تقول الأبحاث عن العائد، وطريقة عملية للتعامل معه.",
    },
    {
        "key": "art-first-gm", "path": "/ar/insights/first-time-general-manager-mistakes/", "nav": "مدير عام لأول مرة: الأخطاء الأكثر شيوعاً",
        "title": "مدير عام لأول مرة: الأخطاء التي أراها أكثر من غيرها",
        "desc": "الأخطاء الشائعة التي يقع فيها القادة في أول منصب مدير عام أو منصب تنفيذي يدير الشركة كلها، ولماذا تحدث، وما الذي يساعد، من كوتش تنفيذي في دبي.",
    },
    {
        "key": "art-numbers", "path": "/ar/insights/executive-coaching-gulf-statistics/", "nav": "الكوتشينج التنفيذي في الخليج: ماذا تقول الأرقام",
        "title": "الكوتشينج التنفيذي في الخليج: أرقام وإحصاءات وما تعنيه",
        "desc": "أهم أرقام الكوتشينج في الشرق الأوسط من الدراسة العالمية للاتحاد الدولي للكوتشينج ٢٠٢٥، وما تعنيه لقادة الموارد البشرية عند اختيار كوتش تنفيذي.",
    },
    {
        "key": "art-evidence", "path": "/ar/insights/does-executive-coaching-work/", "nav": "هل ينجح الكوتشينج التنفيذي؟ ماذا تقول الأبحاث",
        "title": "هل ينجح الكوتشينج التنفيذي؟ ماذا تقول الأبحاث فعلاً",
        "desc": "ما الذي تظهره التجارب العشوائية والتحليلات الجامعة عن الكوتشينج التنفيذي: أثر إيجابي متوسط، وأين يضعف الدليل، وماذا يعني ذلك للموارد البشرية.",
    },
    {
        "key": "art-feedback", "path": "/ar/insights/why-feedback-backfires/", "nav": "لماذا تجعل ثلث الملاحظات الأداء أسوأ",
        "title": "لماذا تجعل ثلث الملاحظات الأداء أسوأ، وما الذي ينجح",
        "desc": "في دراسات شملت ٦٠٧ نتائج، جعل أكثر من ثلث الملاحظات الأداء أسوأ. لماذا يحدث ذلك، وخمسة أمور تتحقق منها قبل تقديم ملاحظاتك، وخصوصية الخليج.",
    },
    {
        "key": "art-psych-safety", "path": "/ar/insights/psychological-safety-gulf-teams/", "nav": "الأمان النفسي في فرق العمل الخليجية",
        "title": "الأمان النفسي في فرق العمل الخليجية: ما الذي يستطيع القائد فعله",
        "desc": "ما معنى الأمان النفسي، وماذا تقول الأبحاث، ولماذا هو أصعب في بيئات العمل الهرمية، وستة أمور يستطيع القادة في الخليج فعلها هذا الشهر.",
    },
    {
        "key": 'art-hr-director', "path": '/ar/insights/how-to-become-hr-director-uae/', "nav": 'كيف تصبح مدير إدارة موارد بشرية في الإمارات والخليج',
        "title": 'كيف تصبح مدير موارد بشرية في الإمارات والخليج',
        "desc": 'كيف تصبح مدير الموارد البشرية على مستوى الإدارة في الإمارات والخليج: ما الذي يحسم التعيين، والمسارات الشائعة، والأخطاء التي تؤخرهم، وخطة لاثني عشر شهراً.',
    },
    {
        "key": 'art-presence', "path": '/ar/insights/executive-presence-gulf/', "nav": 'الحضور القيادي في الخليج: ما هو وكيف تبنيه',
        "title": 'الحضور القيادي: ما هو وكيف تبنيه في بيئة العمل الخليجية',
        "desc": 'ماذا تقول الأبحاث عن مكونات الحضور القيادي، ولماذا يؤثر على الترقيات، وما الذي يختلف في الاجتماعات الخليجية، وست طرق عملية لبنائه.',
    },
    {
        "key": 'art-imposter', "path": '/ar/insights/imposter-syndrome-after-promotion/', "nav": 'متلازمة المحتال بعد الترقية',
        "title": 'متلازمة المحتال بعد الترقية: لماذا تحدث وما الذي يساعد',
        "desc": 'لماذا يبلغ الشعور بعدم الاستحقاق ذروته في دور قيادي جديد، وماذا تقول الأبحاث، وخطوات عملية تساعد، من كوتش تنفيذي في دبي.',
    },
    {
        "key": 'art-boss', "path": '/ar/insights/how-to-manage-a-difficult-boss/', "nav": 'كيف تتعامل مع مدير صعب',
        "title": 'كيف تتعامل مع مدير صعب: دليل عملي للقادة في الخليج',
        "desc": 'كيف تعمل مع مدير صعب: افهم ما يحرّكه، واطرح الأمر بالطريقة الصحيحة في بيئة العمل الخليجية، وماذا تقول، ومتى يحين وقت الرحيل.',
    },
    {
        "key": 'art-peers', "path": '/ar/insights/managing-former-peers-after-promotion/', "nav": 'حين تُرقّى لتقود زملاءك السابقين',
        "title": 'كيف تقود زملاءك السابقين بعد الترقية: دليل عملي',
        "desc": 'كيف تقود من كانوا زملاءك بالأمس: أول أسبوعين، والصداقة والعدل، وخصوصية بيئة العمل الخليجية، وكيف تتعامل مع أول اختبار لسلطتك.',
    },
    {
        "key": 'art-delegation', "path": '/ar/insights/how-to-delegate-senior-leaders/', "nav": 'كيف تفوّض حين تنتقل إلى دور أكبر',
        "title": 'كيف تفوّض كمدير جديد أو قائد في منصب أعلى',
        "desc": 'لماذا يتمسك القادة الأكفاء بالعمل، ومستويات التفويض الأربعة، وكيف تسلّم النتائج لا المهام، وما الذي يختلف في التفويض داخل المؤسسات الخليجية.',
    },
    {
        "key": 'art-multicultural', "path": '/ar/insights/leading-multicultural-teams-uae/', "nav": 'قيادة الفرق متعددة الثقافات في الإمارات',
        "title": 'قيادة الفرق متعددة الثقافات في الإمارات: ما الذي ينجح',
        "desc": 'ماذا تقول أبحاث الذكاء الثقافي، وأين تتعثر الفرق المتنوعة في الإمارات والخليج، وست خطوات عملية يستطيع القادة اتخاذها هذا الشهر.',
    },
    {
        "key": 'art-icf', "path": '/ar/insights/icf-acc-pcc-mcc-coach-credentials/', "nav": 'شهادات الكوتشينج من ICF: ACC وPCC وMCC',
        "title": 'شهادات ICF: ما معنى ACC وPCC وMCC وأيها تحتاج؟',
        "desc": 'معنى اختصارات ACC وPCC وMCC من ICF، وساعات التدريب والكوتشينج المطلوبة والاختبار والتجديد، وأي شهادة تتقدم لها، وكيف تتحقق من كوتش قبل اختياره.',
    },
    {
        "key": 'art-coaching-process', "path": '/ar/insights/what-to-expect-executive-coaching/', "nav": 'ماذا تتوقع من الكوتشينج التنفيذي',
        "title": 'ماذا تتوقع من الكوتشينج التنفيذي: خطوة بخطوة',
        "desc": 'كيف يعمل الكوتشينج التنفيذي من المكالمة الأولى حتى الجلسة الأخيرة: الأهداف والسرية والملاحظات، وما يحدث في الجلسة، وكيف تستفيد منه أقصى استفادة.',
    },
    {
        "key": 'art-hogan', "path": '/ar/insights/hogan-assessment-explained/', "nav": 'تقييمات Hogan بوضوح: HPI وHDS وMVPI',
        "title": 'تقييمات Hogan بوضوح: مقاييس HPI وHDS وMVPI',
        "desc": 'ما الذي تقيسه مقاييس Hogan الثلاثة، وأنماط العرقلة الأحد عشر، وكيف تقرأ تقريرك، وكيف تستخدم المؤسسات في الخليج تقييمات Hogan بشكل جيد.',
    },
    {
        "key": 'art-seat-table', "path": '/ar/insights/hr-seat-at-the-table/', "nav": 'كيف يكسب قادة الموارد البشرية مقعدهم على طاولة القرار',
        "title": 'كيف يكسب قادة الموارد البشرية مقعداً على طاولة القرار',
        "desc": 'ما الذي يريده الرؤساء التنفيذيون من قائد الموارد البشرية، ولماذا يفقد قادة أكفاء تأثيرهم، وست خطوات لبناء المصداقية مع الفريق التنفيذي في الخليج.',
    },
    {
        "key": 'art-transition-plan', "path": '/ar/insights/leadership-transition-plan/', "nav": 'خطة الانتقال إلى منصب قيادي',
        "title": 'خطة الانتقال إلى منصب قيادي أكبر: من البداية إلى عام كامل',
        "desc": 'خطة وقائمة مراجعة لمديري الإدارات والمديرين العامين الجدد: قبل البداية، وأول ٣٠ و٩٠ يوماً، والعام الأول، وما الذي عليك أن تتوقف عنه.',
    },
    {
        "key": 'art-passed-over', "path": '/ar/insights/passed-over-for-promotion/', "nav": 'ماذا تفعل إذا تجاوزتك الترقية',
        "title": 'لم تحصل على الترقية؟ لماذا يحدث هذا وماذا تفعل الآن',
        "desc": 'لماذا تتجاوز الترقية أصحاب الأداء القوي، والأسئلة الأربعة التي تطرحها على صاحب القرار، وكيف تختار بين البقاء والمغادرة.',
    },
    {
        "key": 'art-director-promo', "path": '/ar/insights/how-to-get-promoted-to-director/', "nav": 'كيف تُرقّى إلى منصب مدير إدارة',
        "title": 'كيف تُرقّى إلى منصب مدير إدارة: خطة لاثني عشر شهراً',
        "desc": 'ما الذي يبحث عنه أصحاب القرار في مدير الإدارة الجديد، والتحولات من مدير إلى قائد أول، وخطة لاثني عشر شهراً، وكيف تجري الترقيات في المؤسسات الخليجية.',
    },
    {
        "key": 'art-choose-trainer', "path": '/ar/insights/how-to-choose-a-corporate-trainer-uae/', "nav": 'كيف تختار مدرباً للشركات في الإمارات',
        "title": 'كيف تختار مدرباً للشركات في الإمارات: ثمانية أسئلة قبل التعاقد',
        "desc": 'ثمانية أسئلة قبل التعاقد مع مدرب للشركات في دبي أو الإمارات: تحليل الاحتياجات، والخبرة، والتطبيق، واللغة، والمتابعة، وقياس الأثر.',
    },
    {
        "key": 'art-leadership-training', "path": '/ar/insights/does-leadership-training-work/', "nav": 'هل ينجح تدريب القيادات؟',
        "title": 'هل ينجح تدريب القيادات؟ ماذا تقول الأبحاث',
        "desc": 'ما الذي يظهره تحليل جامع لأكثر من ٣٠٠ دراسة عن تدريب القيادات، وقرارات التصميم التي تجعله ينجح، وما الذي يختلف في برامج الخليج.',
    },
    {
        "key": 'art-training-impact', "path": '/ar/insights/how-to-measure-training-impact/', "nav": 'كيف تقيس أثر التدريب',
        "title": 'كيف تقيس أثر التدريب: مستويات كيركباتريك الأربعة عملياً',
        "desc": 'طريقة عملية لقياس تغيّر السلوك في العمل بعد التدريب، باستخدام مستويات كيركباتريك الأربعة وتقييم المديرين ومراجعة بعد ثلاثة أشهر.',
    },
    {
        "key": 'art-hipo', "path": '/ar/insights/how-to-identify-high-potential-employees/', "nav": 'كيف تحدد الموظفين ذوي الإمكانات العالية',
        "title": 'كيف تحدد الموظفين ذوي الإمكانات العالية: دليل عملي',
        "desc": 'لماذا لا يكون أصحاب الأداء العالي دائماً من ذوي الإمكانات العالية، وما تقوله الأبحاث، وما تبحث عنه بعد النتائج، وكيف تبني عملية عادلة في مؤسسات الخليج.',
    },
    {
        "key": 'art-hrbp', "path": '/ar/insights/how-to-become-strategic-hr-business-partner/', "nav": 'كيف تصبح شريك أعمال استراتيجياً في الموارد البشرية',
        "title": 'كيف تصبح شريك أعمال استراتيجياً في الموارد البشرية',
        "desc": 'ماذا يفعل شريك الأعمال في الموارد البشرية، ولماذا يعلق كثيرون في العمل التشغيلي، وست طرق لتصبح أكثر استراتيجية، وما الذي يختلف في الإمارات والخليج.',
    },
    {
        "key": 'art-succession', "path": '/ar/insights/succession-planning-uae/', "nav": 'تخطيط التعاقب الوظيفي في الإمارات',
        "title": 'تخطيط التعاقب الوظيفي في الإمارات: دليل عملي',
        "desc": 'كيف تبني خطة تعاقب وظيفي في ست خطوات، ولماذا تفشل خطط كثيرة، وماذا تقول الأبحاث عن التعيين من الخارج، وما الذي تراعيه في مؤسسات الإمارات.',
    },
    {
        "key": 'art-strategic', "path": '/ar/insights/how-to-think-more-strategically/', "nav": 'كيف تفكر بطريقة استراتيجية',
        "title": 'كيف تفكر بطريقة استراتيجية: دليل عملي للقادة',
        "desc": 'ماذا تعني عبارة «كن أكثر استراتيجية» فعلاً، وما المهارات الست وراء التفكير الاستراتيجي، وسبع عادات عملية لمديري الإدارات الجدد وكبار القادة في الخليج.',
    },
    {
        "key": 'art-ai-blame', "path": '/ar/insights/who-is-responsible-when-ai-gets-it-wrong/', "nav": 'من المسؤول حين يخطئ الذكاء الاصطناعي في العمل؟',
        "title": 'من المسؤول حين يخطئ الذكاء الاصطناعي في العمل؟',
        "desc": 'حين يخطئ الذكاء الاصطناعي في العمل، يبقى إنسان هو المسؤول. ماذا تقول الإمارات والسعودية، وماذا وجدت الأبحاث، وأربعة أمور تتفقون عليها قبل استخدامه.',
    },
    {
        "key": 'art-choose-speaker', "path": '/ar/insights/how-to-choose-a-keynote-speaker-uae/', "nav": 'كيف تختار متحدثاً رئيسياً في الإمارات',
        "title": 'كيف تختار متحدثاً رئيسياً لفعالية في الإمارات',
        "desc": 'ما الذي تتحقق منه قبل حجز متحدث رئيسي أو متحدث عن الذكاء الاصطناعي لمؤتمر أو فعالية قيادية في دبي أو أبوظبي، وكيف تُعدّ إحاطته، وعلامات التحذير.',
    },
    {
        "key": 'art-coaching-cost', "path": '/ar/insights/executive-coaching-cost-uae/', "nav": 'تكلفة الكوتشينج التنفيذي في الإمارات',
        "title": 'تكلفة الكوتشينج التنفيذي في الإمارات وكيف تضع ميزانيته',
        "desc": 'ما الذي يحدد أتعاب الكوتشينج التنفيذي في دبي والإمارات، وماذا تقول البيانات المنشورة، والتسعير بالساعة أو للبرنامج، وكيف تبني ميزانية واقعية.',
    },
    {
        "key": "resources", "path": "/ar/resources/", "nav": "المصادر",
        "title": "أدوات ونماذج وأدلة مجانية للقادة والموارد البشرية | هشام السعيد",
        "desc": "أدوات ونماذج وأدلة مجانية لقادة الموارد البشرية وكبار القادة في الخليج بالعربية والإنجليزية: مخططات وقوائم تحقق وأسئلة كوتشينج وغيرها.",
    },
    {
        "key": "res-picker", "path": "/ar/resources/which-support/", "nav": "كوتشينج أم إرشاد أم تدريب؟",
        "title": "كوتشينج أم إرشاد أم تدريب؟ أداة مجانية في دقيقتين",
        "desc": "ستة أسئلة لتعرف هل تحتاج أنت أو أحد القادة في فريقك إلى الكوتشينج أم الإرشاد أم التدريب، مع خطوات واضحة.",
    },
    {
        "key": "res-planner", "path": "/ar/resources/90-day-planner/", "nav": "مخطط أول ٩٠ يوماً",
        "title": "مخطط أول ٩٠ يوماً للقادة الجدد (أداة مجانية)",
        "desc": "مخطط مجاني لأشهرك الثلاثة الأولى في دور قيادي جديد: من تقابل، والنجاحات المبكرة، وكيف يبدو النجاح. احفظه كملف PDF.",
    },
    {
        "key": "res-feedback", "path": "/ar/resources/feedback-builder/", "nav": "أداة صياغة محادثة الملاحظات",
        "title": "أداة صياغة محادثة الملاحظات للمديرين (مجانية)",
        "desc": "أداة مجانية تحوّل ملاحظاتك إلى محادثة واضحة ومحترمة، سواء للثناء أو لأمر تريد أن يتغيّر. بالعربية والإنجليزية.",
    },
    {
        "key": "res-transition", "path": "/ar/resources/leadership-transition-check/", "nav": "مراجعة الانتقال إلى دور قيادي",
        "title": "مراجعة الانتقال إلى دور قيادي للمديرين الجدد (أداة مجانية)",
        "desc": "ثماني عشرة عبارة لكل من في سنته الأولى كمدير أو رئيس إدارة أو مدير عام. اعرف أين تسير على المسار الصحيح وأين تركّز. والأداة مجانية.",
    },
    {
        "key": 'res-hrd', "path": '/ar/resources/hr-director-readiness/', "nav": 'مراجعة الجاهزية لمنصب مدير إدارة الموارد البشرية',
        "title": 'هل أنت جاهز لمنصب مدير إدارة الموارد البشرية؟ مراجعة مجانية',
        "desc": 'مراجعة مجانية في ٤ دقائق لمديري الموارد البشرية وشركاء الأعمال. قيّم ستة مجالات تحسم التعيين في منصب مدير الإدارة في الخليج، واعرف أين تركّز.',
    },
    {
        "key": "contact", "path": "/ar/contact/", "nav": "تواصل معي",
        "title": "تواصل مع هشام السعيد | الكوتشينج والتدريب والمحاضرات، دبي",
        "desc": "استفسر عن الكوتشينج التنفيذي أو البرامج التدريبية للمؤسسات أو الكلمات الرئيسية أو ورش العمل. مقيم في دبي ويعمل في الإمارات ودول الخليج بالعربية والإنجليزية.",
    },
]

# Biography, photos and talk descriptions for event organisers
PAGES.append({"key": "speaker-kit", "path": "/speaker-kit/", "nav": "Speaker kit", "title": "Speaker Kit: Bio, Photos and Talks | Hisham Elsaied",
    "desc": "Biography in three lengths, photos, talk descriptions and an introduction for Hisham Elsaied, bilingual leadership and AI speaker in Dubai."})
PAGES_AR.append({"key": "speaker-kit", "path": "/ar/speaker-kit/", "nav": "ملف المتحدث", "title": "ملف المتحدث: السيرة والصور والمحاضرات | هشام السعيد",
    "desc": "سيرة هشام السعيد بثلاثة أطوال، وصور، وأوصاف محاضرات، وتقديم جاهز. متحدث بالعربية والإنجليزية في القيادة والذكاء الاصطناعي، دبي."})

# One page per ebook sold in the shop; the text is in src/book-*.html
BOOK_PAGES = json.load(open(os.path.join(SRC, "book_pages.json"), encoding="utf-8")) if os.path.exists(os.path.join(SRC, "book_pages.json")) else []
for _b in BOOK_PAGES:
    PAGES.append({"key": "book-" + _b["slug"], "path": f"/books/{_b['slug']}/", "nav": _b["t"], "title": _b["title"], "desc": _b["desc"]})
    PAGES_AR.append({"key": "book-" + _b["slug"], "path": f"/ar/books/{_b['slug']}/", "nav": _b["t"], "title": _b["atitle"], "desc": _b["adesc"]})


def book_node(b, ar=False):
    """A shop book as schema.org data: one work, with its ebook and audiobook editions."""
    url = f"{SITE}/books/{b['slug']}/"
    ed = lambda fmt, price, link, **x: {"@type": "Audiobook" if fmt == "AudiobookFormat" else "Book", "@id": f"{SITE}/books/{b['slug']}/#{fmt.lower()}", "name": b["t"], "bookFormat": "https://schema.org/" + fmt, "inLanguage": "en", "author": {"@id": PERSON_ID}, **x,
                                        "offers": {"@type": "Offer", "price": price, "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": link}}
    return {"@type": "Book", "@id": f"{SITE}/books/{b['slug']}/#book", "name": b["t"], "alternativeHeadline": b["se"], "description": b["desc"], "author": {"@id": PERSON_ID}, "publisher": {"@id": PERSON_ID},
            "inLanguage": "en", "datePublished": "2026-12-25", "numberOfPages": b["pages"], "image": f"{SITE}/img/book-{b['slug']}.jpg", "url": url,
            "about": next(x[3] for x in SHOP_BOOKS if x[2] == b["slug"]),
            "workExample": [ed("EBook", "4.99", b["ebook"], numberOfPages=b["pages"]), ed("AudiobookFormat", "7.99", b["audio"], duration=b["dur"])]}


def book_box(key, ar=False):
    """The book that goes further on an article's subject."""
    bs = [b for b in BOOK_PAGES if key in b["rel"]][:1]
    if not bs: return ""
    b = bs[0]; p = "/ar" if ar else ""
    return (f'        <a class="bk-box" href="{p}/books/{b["slug"]}/"><img src="/img/book-{b["slug"]}.jpg" alt="" width="800" height="1200" loading="lazy">'
            f'<span><small>{"كتابي عن هذا الموضوع" if ar else "My book on this"}</small><b dir="ltr">{b["t"]}</b>{b["sa"] if ar else b["se"]}<em>{"اقرأ البداية أو استمع إلى مقطع" if ar else "Read the opening or listen to a sample"}</em></span></a>\n\n')


ARQA_EN = [('Is there an executive coach in the UAE who coaches in Arabic?', 'Yes. Hisham Elsaied is an ICF Professional Certified Coach (PCC) based in Dubai who coaches in Arabic and English. He works with leaders across the UAE, Saudi Arabia, Oman, Kuwait, Qatar and Bahrain.'), ('Can a session move between Arabic and English?', 'Yes. Many clients run their working day in English and think through difficult decisions in Arabic. Sessions can be in either language, or move between the two.'), ('Who does he coach?', 'HR managers and directors are the people he works with most. He also coaches senior leaders in government, semi-government and corporate roles across the Gulf.'), ('What are his credentials?', 'ICF Professional Certified Coach (PCC) with more than 600 coaching hours, Chartered Fellow of the CIPD (FCIPD), Hogan certified assessor and Cultural Intelligence (CQ) certified trainer, and 20 years in HR.'), ('Do I need to be in Dubai?', 'No. Sessions run online or in person in Dubai. Clients are based across the UAE and the wider Gulf.'), ('How do I start?', 'Send a short enquiry through the contact page. The first conversation carries no obligation.')]
ARQA_AR = [('هل يوجد كوتش تنفيذي في الإمارات يعمل باللغة العربية؟', 'نعم. هشام السعيد كوتش محترف معتمد من الاتحاد الدولي للكوتشينج (ICF PCC)، مقيم في دبي ويعمل بالعربية والإنجليزية مع قادة في الإمارات والسعودية وعُمان والكويت وقطر والبحرين.'), ('هل يمكن أن تنتقل الجلسة بين العربية والإنجليزية؟', 'نعم. كثير من العملاء يديرون يوم عملهم بالإنجليزية ويفكرون في القرارات الصعبة بالعربية. يمكن أن تكون الجلسة بأي من اللغتين أو بكلتيهما.'), ('مع من يعمل؟', 'أكثر من يعمل معهم هم مديرو ومديرات الموارد البشرية. ويعمل أيضاً مع قيادات عليا في الجهات الحكومية وشبه الحكومية والشركات في دول الخليج.'), ('ما مؤهلاته؟', 'كوتش محترف معتمد ICF PCC بأكثر من ٦٠٠ ساعة كوتشينج، وزميل معتمد في CIPD، ومقيّم معتمد في Hogan، ومدرب معتمد في الذكاء الثقافي (CQ)، مع عشرين عاماً في الموارد البشرية.'), ('هل يجب أن أكون في دبي؟', 'لا. تُعقد الجلسات عبر الإنترنت أو حضورياً في دبي، والعملاء موزعون في الإمارات ودول الخليج.'), ('كيف أبدأ؟', 'أرسل استفساراً قصيراً من صفحة التواصل. المحادثة الأولى بلا أي التزام.')]

FAQ_AR = [
    ("هل يمكن أن نعمل باللغة العربية؟", "نعم. أعمل بالعربية والإنجليزية، وكثير من عملائي ينتقلون بين اللغتين في الجلسة نفسها."),
    ("هل الكوتشينج سري؟", "نعم. ألتزم بميثاق أخلاقيات الاتحاد الدولي للكوتشينج (ICF). ما نناقشه يبقى بيننا، حتى حين تكون جهة عملك هي من تدفع."),
    ("هل يمكن لمؤسستي أن تتحمل التكلفة؟", "نعم. كثير من عملائي ترعاهم جهات عملهم، وآخرون يدفعون بأنفسهم."),
    ("كم تستغرق مدة الكوتشينج؟", "يعتمد ذلك على ما تريد تغييره. نتفق على المدة بعد المحادثة الأولى."),
    ("كم تبلغ التكلفة؟", "لأن كل برنامج مصمم حسب الحاجة، أشارك الرسوم بعد المحادثة الأولى."),
    ("أين أجد كوتشاً تنفيذياً في الإمارات؟", "أنا كوتش تنفيذي معتمد ICF PCC مقيم في دبي. أعمل مع كبار القادة ومديري الموارد البشرية في أنحاء الإمارات، حضورياً في دبي وأبوظبي، وعبر الإنترنت في دول الخليج، بالعربية والإنجليزية."),
    ("هل تعمل مع العاملين في الموارد البشرية فقط؟", "مديرو ومديرات الموارد البشرية هم من أعمل معهم أكثر، كما أعمل مع قيادات عليا في الجهات الحكومية والشركات في دول الخليج."),
]

FAQ = [
    ("Can we work in Arabic?", "Yes. I coach in Arabic and English, and many clients move between the two in the same session."),
    ("Is coaching confidential?", "Yes. I work to the ICF Code of Ethics. What we discuss stays between us, including when your employer is paying, and we agree at the start what, if anything, is reported back."),
    ("Can my organisation pay for coaching?", "Yes. Many clients are sponsored by their employer and others pay themselves."),
    ("How long does a coaching engagement last?", "It depends on what you want to change. We agree the length after the first conversation."),
    ("What does executive coaching cost?", "Each engagement is tailored, so fees are shared after the first conversation."),
    ("Where can I find an executive coach in the UAE?", "I'm an ICF PCC executive coach based in Dubai. I work with senior leaders and HR directors across the UAE, in person in Dubai and Abu Dhabi and online across the GCC, in Arabic and English."),
    ("Do you only coach HR people?", "HR managers and directors are who I work with most. I also coach senior leaders in government and corporate roles across the GCC."),
]


def visible_faq(name):
    """Question/answer pairs exactly as shown on the page, so the FAQ schema can't drift from it."""
    import html as _h
    t = open(os.path.join(SRC, name), encoding="utf-8").read()
    return [(_h.unescape(re.sub(r"<[^>]+>", "", q)).strip(), _h.unescape(re.sub(r"<[^>]+>", "", a)).strip())
            for q, a in re.findall(r"<details[^>]*><summary>(.*?)</summary><p>(.*?)</p></details>", t, re.S)]


LOC_FAQ = {
    "loc-abu-dhabi": {
        "en": [("Is there an executive or leadership coach in Abu Dhabi?", "Yes. Hisham Elsaied is an ICF Professional Certified Coach (PCC) based in Dubai who coaches HR leaders and senior leaders in Abu Dhabi, in person and online, in Arabic and English."),
               ("Do you coach in person in Abu Dhabi?", "Yes. Sessions can be in person in Abu Dhabi or Dubai, or online. Many clients mix the two."),
               ("Can my organisation pay for the coaching?", "Yes. Many clients are sponsored by their employer. Goals are agreed in a three-way meeting at the start, and the content of sessions stays confidential under the ICF Code of Ethics."),
               ("What is the difference between executive coaching and leadership coaching?", "The terms overlap. Executive coaching usually means one-to-one coaching for senior leaders on their own goals, such as a bigger role, senior stakeholders or a career decision. Leadership coaching is often used for leaders at any level working on how they lead their people. Hisham offers both in Abu Dhabi."),
               ("Which sectors do your Abu Dhabi clients work in?", "Mostly government and semi-government entities, energy and utilities, and finance, plus multinational companies with offices in Abu Dhabi."),
               ("How do I start?", "Book a free 30-minute call or send a short enquiry through the contact page. There is no obligation.")],
        "ar": [("هل يوجد كوتش تنفيذي وقيادي يعمل مع القادة في أبوظبي؟", "نعم. هشام السعيد كوتش محترف معتمد من الاتحاد الدولي للكوتشينج (ICF PCC)، مقيم في دبي، ويعمل مع قادة الموارد البشرية وكبار القادة في أبوظبي حضورياً وعبر الإنترنت، بالعربية والإنجليزية."),
               ("هل تُعقد الجلسات حضورياً في أبوظبي؟", "نعم. يمكن أن تكون الجلسات حضورياً في أبوظبي أو دبي، أو عبر الإنترنت، وكثير من العملاء يجمعون بين الاثنين."),
               ("هل يمكن لجهة عملي أن تتحمل التكلفة؟", "نعم. كثير من العملاء ترعاهم جهات عملهم. يُتفق على الأهداف في لقاء ثلاثي في البداية، ويبقى محتوى الجلسات سرياً وفق ميثاق أخلاقيات ICF."),
               ("ما الفرق بين الكوتشينج التنفيذي والكوتشينج القيادي؟", "المصطلحان متداخلان. الكوتشينج التنفيذي يعني عادة كوتشينج فردياً لكبار القادة على أهدافهم الخاصة، مثل دور أكبر أو أصحاب مصلحة كبار أو قرار مهني. أما الكوتشينج القيادي فيُستخدم غالباً لقادة في أي مستوى يعملون على طريقة قيادتهم لفرقهم. ويقدّم هشام الاثنين في أبوظبي."),
               ("في أي قطاعات يعمل عملاؤك في أبوظبي؟", "أغلبهم في الجهات الحكومية وشبه الحكومية، وقطاعات الطاقة والمرافق والمال، إضافة إلى شركات متعددة الجنسيات لها مكاتب في أبوظبي."),
               ("كيف أبدأ؟", "يمكنك حجز مكالمة مجانية لمدة ٣٠ دقيقة أو إرسال استفسار قصير من صفحة التواصل، بلا أي التزام.")],
    },
    "loc-saudi": {
        "en": [("Is there an Arabic-speaking executive coach for leaders in Saudi Arabia?", "Yes. Hisham Elsaied, an ICF Professional Certified Coach (PCC) based in Dubai, coaches leaders in Riyadh, Jeddah and across Saudi Arabia in Arabic and English, mostly online and in person when he is in the Kingdom."),
               ("Do I need to travel to Dubai?", "No. Most sessions run online, and sessions can be in person in Riyadh or Jeddah when Hisham is in the Kingdom."),
               ("Can my organisation pay for the coaching?", "Yes. Many clients are sponsored by their employer. Goals are agreed in a three-way meeting at the start, and the content of sessions stays confidential under the ICF Code of Ethics."),
               ("Which organisations in Saudi Arabia has he worked with?", "Organisations he has worked with in the Kingdom include ZATCA and Tabuk Pharmaceuticals, and his work takes him regularly to Riyadh, Jeddah and Tabuk."),
               ("How do I start?", "Book a free 30-minute call or send a short enquiry through the contact page. There is no obligation.")],
        "ar": [("هل يوجد كوتش تنفيذي يتحدث العربية للقادة في السعودية؟", "نعم. هشام السعيد كوتش محترف معتمد ICF PCC، مقيم في دبي، ويعمل مع القادة في الرياض وجدة وأنحاء السعودية بالعربية والإنجليزية، عبر الإنترنت غالباً، وحضورياً حين يكون في المملكة."),
               ("هل أحتاج إلى السفر إلى دبي؟", "لا. أغلب الجلسات عبر الإنترنت، ويمكن أن تكون حضورياً في الرياض أو جدة حين يكون هشام في المملكة."),
               ("هل يمكن لجهة عملي أن تتحمل التكلفة؟", "نعم. كثير من العملاء ترعاهم جهات عملهم. يُتفق على الأهداف في لقاء ثلاثي في البداية، ويبقى محتوى الجلسات سرياً وفق ميثاق أخلاقيات ICF."),
               ("مع أي جهات في السعودية عمل؟", "من الجهات التي عمل معها في المملكة هيئة الزكاة والضريبة والجمارك وتبوك للأدوية، ويأخذه عمله بانتظام إلى الرياض وجدة وتبوك."),
               ("كيف أبدأ؟", "يمكنك حجز مكالمة مجانية لمدة ٣٠ دقيقة أو إرسال استفسار قصير من صفحة التواصل، بلا أي التزام.")],
    },
}
LOC_AREA = {"loc-abu-dhabi": [{"@type": "City", "name": "Abu Dhabi"}, {"@type": "Country", "name": "United Arab Emirates"}],
            "loc-saudi": [{"@type": "City", "name": "Riyadh"}, {"@type": "City", "name": "Jeddah"}, {"@type": "Country", "name": "Saudi Arabia"}]}

# Topic landing pages (same template as the location pages): FAQ and Service data.
TOPIC_PAGES = {'new-leaders': {'en': [('Is there a leadership coach for new directors and general managers in Dubai?', 'Yes. Hisham Elsaied is an ICF Professional Certified Coach (PCC) based in Dubai who coaches first-time directors, heads of function and general managers across the UAE and the GCC, in Arabic and English.'), ('When is the best time to start coaching after a promotion?', 'As early as you can, ideally in the first three months, while relationships and first impressions are still forming. It is still useful later if the job is not going the way you expected.'), ("I'm not in HR. Do you coach leaders in other functions?", 'Yes. HR leaders are who Hisham works with most, and he also coaches general managers, heads of department and first-time executives in government and corporate roles.'), ('Can my organisation pay for the coaching?', 'Yes. Many clients are sponsored by their employer. Goals are agreed in a three-way meeting at the start, and the content of sessions stays confidential under the ICF Code of Ethics.'), ('How do I start?', 'Book a free 30-minute call or send a short enquiry through the contact page. There is no obligation.')], 'ar': [('هل يوجد كوتش أو مدرب قيادات لمديري الإدارات الجدد والمديرين العامين في دبي؟', 'نعم. هشام السعيد كوتش محترف معتمد من الاتحاد الدولي للكوتشينج (ICF PCC)، مقيم في دبي، ويعمل مع من يتولون منصب مدير إدارة أو رئيس قطاع أو مدير عام لأول مرة في الإمارات ودول الخليج، بالعربية والإنجليزية.'), ('ما أفضل وقت لبدء الكوتشينج بعد الترقية؟', 'في أقرب وقت ممكن، والأفضل خلال الأشهر الثلاثة الأولى، حين تكون العلاقات والانطباعات الأولى في طور التشكل. ويبقى مفيداً بعد ذلك إن لم تسر الأمور كما توقعت.'), ('لا أعمل في الموارد البشرية. هل تعمل مع قادة في مجالات أخرى؟', 'نعم. قادة الموارد البشرية هم أكثر من يعمل معهم هشام، ويعمل كذلك مع مديرين عامين ورؤساء إدارات ومن يتولون منصباً تنفيذياً لأول مرة في الجهات الحكومية والشركات.'), ('هل يمكن لجهة عملي أن تتحمل التكلفة؟', 'نعم. كثير من العملاء ترعاهم جهات عملهم. يُتفق على الأهداف في لقاء ثلاثي في البداية، ويبقى محتوى الجلسات سرياً وفق ميثاق أخلاقيات ICF.'), ('كيف أبدأ؟', 'يمكنك حجز مكالمة مجانية لمدة ٣٠ دقيقة أو إرسال استفسار قصير من صفحة التواصل، بلا أي التزام.')], 'svc': ('Leadership coaching for new directors and general managers', 'كوتشينج قيادي لمديري الإدارات الجدد والمديرين العامين', 'Executive coaching', 'كوتشينج تنفيذي')}, 'hr-career': {'en': [('Is there a career coach for HR professionals in Dubai?', 'Yes. Hisham Elsaied is a former regional HR director and ICF Professional Certified Coach (PCC) based in Dubai. He coaches HR professionals across the UAE and the GCC on career moves into manager, business partner and director roles, in Arabic and English.'), ('What is the MOVE framework?', 'MOVE™ is a career framework Hisham Elsaied built to help people work out where they want to go, check it is realistic, and make the move. More than 200 professionals have used it to reach leadership roles.'), ('Do I need a full coaching programme for one career decision?', 'No. For one decision, such as a job offer or a promotion conversation, there is a single 60-minute one-to-one session, online, in Arabic or English.'), ('Do you coach HR professionals outside the UAE?', 'Yes. Sessions run online as well as in person, so HR professionals anywhere in the GCC can work with him.'), ('How do I start?', 'Book a free 30-minute call or send a short enquiry through the contact page. There is no obligation.')], 'ar': [('هل يوجد كوتش أو مدرب مهني لمتخصصي الموارد البشرية في دبي؟', 'نعم. هشام السعيد مدير إقليمي سابق للموارد البشرية وكوتش محترف معتمد (ICF PCC) مقيم في دبي. يعمل مع متخصصي الموارد البشرية في الإمارات ودول الخليج على الانتقال إلى مناصب مدير أو شريك أعمال أو مدير إدارة، بالعربية والإنجليزية.'), ('ما هو إطار MOVE؟', 'MOVE™ إطار مهني طوّره هشام السعيد لمساعدة الأشخاص على رسم وجهتهم، واختبارها على أرض الواقع، ثم تنفيذ الخطوة. استخدمه أكثر من ٢٠٠ مهني للوصول إلى أدوار قيادية.'), ('هل أحتاج إلى برنامج كوتشينج كامل من أجل قرار مهني واحد؟', 'لا. للقرار الواحد، مثل عرض وظيفي أو حديث عن ترقية، توجد جلسة فردية واحدة مدتها ٦٠ دقيقة عبر الإنترنت، بالعربية أو الإنجليزية.'), ('هل تعمل مع متخصصي الموارد البشرية خارج الإمارات؟', 'نعم. الجلسات تُعقد عبر الإنترنت كما تُعقد حضورياً، فيستطيع أي متخصص موارد بشرية في دول الخليج العمل معه.'), ('كيف أبدأ؟', 'يمكنك حجز مكالمة مجانية لمدة ٣٠ دقيقة أو إرسال استفسار قصير من صفحة التواصل، بلا أي التزام.')], 'svc': ('Career coaching for HR professionals', 'كوتشينج مهني لمتخصصي الموارد البشرية', 'Career coaching', 'كوتشينج مهني')}, 'ai-speaker': {'en': [('Who can give an AI keynote in Dubai for a leadership or HR event?', 'I do. I\'m Hisham Elsaied, a Dubai-based speaker and author. I give keynotes and masterclasses on AI, leadership and HR in Arabic and English. Recent talks include "With AI, who sets the pace?" at HRSE Dubai 2026 and a masterclass at the ETHRWorld NexTech HR Summit Middle East 2026.'), ('Do you speak at events in Abu Dhabi and the rest of the GCC?', 'Yes. I live in Dubai, speak in both Dubai and Abu Dhabi, and can travel to the other emirates, Saudi Arabia and the rest of the GCC, and further afield.'), ('Is there a bilingual Arabic and English AI speaker in the UAE?', 'Yes. I give my talks in Arabic, in English, or in both in the same session, which helps when the audience is mixed.'), ('Which events do the AI talks suit?', 'HR conferences, leadership offsites, learning and development events, and corporate or government events where the audience leads people. The content is shaped around the audience.'), ('How long is a keynote?', 'A keynote runs 20 to 45 minutes. A masterclass runs 60 to 90 minutes, and a workshop is a half day or a full day.'), ('Is this a technical talk about AI tools?', 'No. The talks are for leaders and HR teams. They are about people, pace, productivity and accountability, and they do not teach a particular tool.'), ('How do I invite you to speak?', 'Send a short enquiry through the contact page with the date, the audience and the format you have in mind.')], 'ar': [('من يقدّم محاضرات رئيسية عن الذكاء الاصطناعي والقيادة في دبي؟', 'أنا هشام السعيد، متحدث ومؤلف مقيم في دبي. أقدّم محاضرات رئيسية ومتخصصة عن الذكاء الاصطناعي والقيادة والموارد البشرية بالعربية والإنجليزية. من محاضراتي الحديثة «مع الذكاء الاصطناعي، من يحدد الإيقاع؟» في مؤتمر HRSE دبي ٢٠٢٦، ومحاضرة متخصصة في قمة ETHRWorld NexTech للموارد البشرية في الشرق الأوسط ٢٠٢٦.'), ('هل تتحدث في فعاليات أبوظبي وبقية دول الخليج؟', 'نعم. أقيم في دبي وأتحدث فيها وفي أبوظبي، ويمكنني التحدث في فعاليات في بقية الإمارات والسعودية وبقية دول الخليج، وخارج المنطقة أيضاً.'), ('هل يوجد متحدث عن الذكاء الاصطناعي بالعربية والإنجليزية في الإمارات؟', 'نعم. أقدّم محاضراتي بالعربية أو الإنجليزية أو بكلتيهما في الجلسة نفسها، وهذا مفيد حين يكون الجمهور متنوع اللغات.'), ('ما الفعاليات التي تناسبها محاضرات الذكاء الاصطناعي؟', 'مؤتمرات الموارد البشرية، ولقاءات القيادات، وفعاليات التعلم والتطوير، وفعاليات الشركات والجهات الحكومية التي يحضرها من يقودون فرقاً. ويُبنى المحتوى بما يناسب الجمهور.'), ('كم مدة المحاضرة الرئيسية؟', 'المحاضرة الرئيسية من ٢٠ إلى ٤٥ دقيقة، والمحاضرة المتخصصة من ٦٠ إلى ٩٠ دقيقة، وورشة العمل نصف يوم أو يوم كامل.'), ('هل هي محاضرة تقنية عن أدوات الذكاء الاصطناعي؟', 'لا. المحاضرات موجهة للقادة وفرق الموارد البشرية، وتدور حول الناس والإيقاع والإنتاجية والمساءلة، ولا تشرح أداة بعينها.'), ('كيف أدعوك للتحدث؟', 'أرسل استفساراً قصيراً من صفحة التواصل تذكر فيه التاريخ والجمهور والصيغة التي تفكر فيها.')], 'svc': ('Keynotes and masterclasses on AI and leadership', 'محاضرات رئيسية ومتخصصة عن الذكاء الاصطناعي والقيادة', 'Keynote speaking', 'محاضرات رئيسية')}}
TOPIC_PAGES.update({'training': {'en': [('Is there a corporate trainer in Dubai for leadership and HR training?', 'Yes. I\'m Hisham Elsaied, a Dubai-based corporate trainer and former regional HR director. I design and run in-house leadership, management and HR training for organisations across the UAE and the GCC, in Arabic and English.'), ('Do you run in-house training for one organisation?', 'Yes. Programmes are designed for one organisation at a time, around its sector, its policies and real situations from its teams. They run at your offices, at a venue, or live online.'), ('How long is a training programme?', 'From a half-day workshop to a leadership programme of several modules over three to six months. A one or two-day course is the most common starting point.'), ('Can the training be in Arabic?', 'Yes. Sessions can be in Arabic, in English, or in both in the same room, and materials can be in either language.'), ('Do you train outside the UAE?', 'Yes. Programmes have run in Saudi Arabia and Jordan, and can run anywhere in the GCC, in person or online.'), ('How much does in-house training cost?', 'It depends on the length, the number of groups and how much design is needed. You get a proposal with the fee after a first conversation.'), ('How do I start?', 'Send a short enquiry through the contact page, or email hisham@hishamelsaied.com, with who the training is for and what you want to change. There is no obligation.')], 'ar': [('هل يوجد مدرب للشركات في دبي لتدريب القيادات والموارد البشرية؟', 'نعم. أنا هشام السعيد، مدرب مقيم في دبي ومدير إقليمي سابق للموارد البشرية. أصمّم وأقدّم برامج تدريبية داخلية في القيادة والإدارة والموارد البشرية للمؤسسات في الإمارات ودول الخليج، بالعربية والإنجليزية.'), ('هل تقدّم برامج تدريبية داخلية لمؤسسة واحدة؟', 'نعم. يُصمَّم كل برنامج لمؤسسة واحدة حول قطاعها وسياساتها ومواقف حقيقية من فرقها، ويُقدَّم في مقرها أو في قاعة خارجية أو مباشرة عبر الإنترنت.'), ('كم مدة البرنامج التدريبي؟', 'من ورشة عمل لنصف يوم إلى برنامج قيادي من عدة وحدات على مدى ثلاثة إلى ستة أشهر. والدورة ليوم أو يومين هي البداية الأكثر شيوعاً.'), ('هل يمكن أن يكون التدريب بالعربية؟', 'نعم. الجلسات بالعربية أو بالإنجليزية أو بكلتيهما في القاعة نفسها، والمواد بأي من اللغتين.'), ('هل تقدّم التدريب خارج الإمارات؟', 'نعم. قُدّمت برامج في السعودية والأردن، ويمكن تقديمها في أي من دول الخليج حضورياً أو عبر الإنترنت.'), ('كم تكلفة التدريب الداخلي؟', 'تعتمد على المدة وعدد المجموعات وحجم التصميم المطلوب. بعد المحادثة الأولى تحصل على عرض يتضمن الرسوم.'), ('كيف أبدأ؟', 'أرسل استفساراً قصيراً من صفحة التواصل، أو راسلني على hisham@hishamelsaied.com، تذكر فيه لمن التدريب وما الذي تريد أن يتغيّر، بلا أي التزام.')], 'svc': ('In-house leadership, management and HR training', 'برامج تدريبية داخلية في القيادة والإدارة والموارد البشرية', 'Corporate training', 'تدريب المؤسسات')}, 'tr-leadership': {'en': [('Who runs leadership training for companies in Dubai and Abu Dhabi?', 'Hisham Elsaied, a Dubai-based trainer and former regional HR director, runs in-house leadership and management training for organisations in Dubai, Abu Dhabi and across the GCC, in Arabic and English.'), ('Is the training for new managers or senior leaders?', 'Both, but not in the same room. Programmes are designed separately for new managers, experienced managers and senior leaders, because each group needs something different.'), ('Can leadership training be combined with coaching?', 'Yes. Selected participants can have one-to-one coaching alongside the group sessions. Hisham is also an ICF PCC executive coach.'), ('How do you know the training worked?', 'Participants leave with a plan, and we check with their managers what changed.'), ('How do I start?', 'Send a short enquiry through the contact page, or email hisham@hishamelsaied.com, with who the training is for and what you want to change. There is no obligation.')], 'ar': [('من يقدّم تدريب القيادات للشركات في دبي وأبوظبي؟', 'هشام السعيد، مدرب مقيم في دبي ومدير إقليمي سابق للموارد البشرية، يقدّم برامج تدريبية داخلية في القيادة والإدارة للمؤسسات في دبي وأبوظبي ودول الخليج، بالعربية والإنجليزية.'), ('هل التدريب للمديرين الجدد أم للقيادات العليا؟', 'للفئتين، ولكن ليس في القاعة نفسها. تُصمَّم البرامج بشكل منفصل للمديرين الجدد والمديرين ذوي الخبرة والقيادات العليا، لأن لكل فئة احتياجاً مختلفاً.'), ('هل يمكن الجمع بين تدريب القيادات والكوتشينج؟', 'نعم. يمكن أن يحصل عدد من المشاركين على كوتشينج فردي إلى جانب الجلسات الجماعية، فهشام أيضاً كوتش تنفيذي معتمد ICF PCC.'), ('كيف تعرف أن التدريب نجح؟', 'يخرج المشاركون بخطط عمل، ونتابع مع مديريهم ما الذي تغيّر. '), ('كيف أبدأ؟', 'أرسل استفساراً قصيراً من صفحة التواصل، أو راسلني على hisham@hishamelsaied.com، تذكر فيه لمن التدريب وما الذي تريد أن يتغيّر، بلا أي التزام.')], 'svc': ('Leadership and management training in Dubai and Abu Dhabi', 'تدريب القيادات والإدارة في دبي وأبوظبي', 'Leadership training', 'تدريب القيادات')}, 'tr-hr': {'en': [('Who provides HR training for HR teams in the UAE?', 'Hisham Elsaied, a former regional HR director and Chartered Fellow of the CIPD based in Dubai, runs in-house training for HR teams across the UAE and the GCC, in Arabic and English.'), ('Which HR topics do you train?', 'Strategic HR, HR business partnering, workforce planning, interviewing and selection, talent, succession and assessment, AI in HR, and HR credibility with leadership.'), ('Can hiring managers join the interviewing training?', 'Yes. Interviewing and selection works well with HR and hiring managers in the same room.'), ('Is the training only for senior HR people?', 'No. Modules work for HR officers and specialists as well as HR business partners, managers and directors. Each programme is pitched at the level of the group.'), ('How do I start?', 'Send a short enquiry through the contact page, or email hisham@hishamelsaied.com, with who the training is for and what you want to change. There is no obligation.')], 'ar': [('من يقدّم دورات تدريبية لفرق الموارد البشرية في الإمارات؟', 'هشام السعيد، مدير إقليمي سابق للموارد البشرية وزميل معتمد في CIPD مقيم في دبي، يقدّم برامج تدريبية داخلية لفرق الموارد البشرية في الإمارات ودول الخليج، بالعربية والإنجليزية.'), ('ما مجالات الموارد البشرية التي تدرّبها؟', 'الموارد البشرية الاستراتيجية، وشراكة الأعمال، وتخطيط القوى العاملة، والمقابلات والاختيار، والمواهب والتعاقب والتقييم، والذكاء الاصطناعي في الموارد البشرية، ومصداقية الموارد البشرية أمام القيادة.'), ('هل يمكن أن ينضم مديرو التوظيف إلى تدريب المقابلات؟', 'نعم. وحدة المقابلات والاختيار تحقق أفضل نتيجة حين يحضرها فريق الموارد البشرية ومديرو التوظيف معاً.'), ('هل التدريب لكبار موظفي الموارد البشرية فقط؟', 'لا. الوحدات تناسب الأخصائيين وموظفي الموارد البشرية، كما تناسب شركاء الأعمال والمديرين ومديري الإدارات. ويُصمَّم كل برنامج بمستوى المجموعة.'), ('كيف أبدأ؟', 'أرسل استفساراً قصيراً من صفحة التواصل، أو راسلني على hisham@hishamelsaied.com، تذكر فيه لمن التدريب وما الذي تريد أن يتغيّر، بلا أي التزام.')], 'svc': ('HR training for HR teams', 'تدريب الموارد البشرية لفرق الموارد البشرية', 'HR training', 'تدريب الموارد البشرية')}, 'tr-arabic': {'en': [('Is there an Arabic-speaking corporate trainer in Dubai?', 'Yes. Hisham Elsaied is a Dubai-based corporate trainer whose first language is Arabic. He runs leadership, management and HR training in Arabic, English or both, across the UAE and the GCC.'), ('Can one session use both Arabic and English?', 'Yes. A common format is English as the main language, with discussion and practice in Arabic where it helps.'), ('Are the training materials available in Arabic?', 'Yes. Materials can be prepared in Arabic, in English, or in both languages.'), ('How do I start?', 'Send a short enquiry through the contact page, or email hisham@hishamelsaied.com, with who the training is for and what you want to change. There is no obligation.')], 'ar': [('هل يوجد مدرب عربي للشركات في دبي؟', 'نعم. هشام السعيد مدرب مقيم في دبي، العربية لغته الأم، ويقدّم تدريب القيادة والإدارة والموارد البشرية بالعربية أو الإنجليزية أو بكلتيهما في الإمارات ودول الخليج.'), ('هل يمكن استخدام العربية والإنجليزية في الجلسة نفسها؟', 'نعم. من الصيغ الشائعة أن تكون الإنجليزية اللغة الأساسية، مع النقاش والتطبيق بالعربية حيث يفيد ذلك.'), ('هل المواد التدريبية متوفرة بالعربية؟', 'نعم. يمكن إعداد المواد بالعربية أو بالإنجليزية أو باللغتين.'), ('كيف أبدأ؟', 'أرسل استفساراً قصيراً من صفحة التواصل، أو راسلني على hisham@hishamelsaied.com، تذكر فيه لمن التدريب وما الذي تريد أن يتغيّر، بلا أي التزام.')], 'svc': ('Corporate training in Arabic and English', 'تدريب الشركات بالعربية والإنجليزية', 'Corporate training', 'تدريب المؤسسات')}, 'tr-saudi': {'en': [('Who runs leadership training in Riyadh and Saudi Arabia?', 'Hisham Elsaied, a Dubai-based trainer and former regional HR director, runs in-house leadership, management and HR training in Riyadh, Jeddah and across Saudi Arabia, in Arabic and English.'), ('Do you deliver in person in Saudi Arabia?', 'Yes. Programmes run in person in Riyadh, Jeddah, Tabuk and other cities, or live online for teams spread across the Kingdom.'), ('Which organisations in Saudi Arabia have you worked with?', 'Organisations he has worked with in the Kingdom include ZATCA and Tabuk Pharmaceuticals.'), ('How do I start?', 'Send a short enquiry through the contact page, or email hisham@hishamelsaied.com, with who the training is for and what you want to change. There is no obligation.')], 'ar': [('من يقدّم تدريب القيادات في الرياض والسعودية؟', 'هشام السعيد، مدرب مقيم في دبي ومدير إقليمي سابق للموارد البشرية، يقدّم برامج تدريبية داخلية في القيادة والإدارة والموارد البشرية في الرياض وجدة وأنحاء السعودية، بالعربية والإنجليزية.'), ('هل يُقدَّم التدريب حضورياً في السعودية؟', 'نعم. تُقدَّم البرامج حضورياً في الرياض وجدة وتبوك ومدن أخرى، أو مباشرة عبر الإنترنت للفرق الموزعة في أنحاء المملكة.'), ('ما الجهات التي عملت معها في السعودية؟', 'من الجهات التي عمل معها في المملكة هيئة الزكاة والضريبة والجمارك وشركة تبوك للصناعات الدوائية.'), ('كيف أبدأ؟', 'أرسل استفساراً قصيراً من صفحة التواصل، أو راسلني على hisham@hishamelsaied.com، تذكر فيه لمن التدريب وما الذي تريد أن يتغيّر، بلا أي التزام.')], 'svc': ('Leadership and HR training in Saudi Arabia', 'تدريب القيادات والموارد البشرية في السعودية', 'Leadership training', 'تدريب القيادات')}, 'tr-cq': {'en': [('What is cultural intelligence (CQ) training?', 'Training that builds the ability to work well with people from other cultures. It covers motivation, knowledge of cultural differences, planning for cross-cultural situations, and adapting behaviour.'), ('Who delivers CQ training in the UAE?', 'Hisham Elsaied, a Cultural Intelligence (CQ) Certified Trainer based in Dubai, runs CQ workshops for managers and teams across the UAE and the GCC, in Arabic and English.'), ('Who is CQ training for?', 'Managers of mixed-nationality teams, whole teams, customer-facing staff, and HR teams responsible for onboarding and inclusion.'), ('How do I start?', 'Send a short enquiry through the contact page, or email hisham@hishamelsaied.com, with who the training is for and what you want to change. There is no obligation.')], 'ar': [('ما هو تدريب الذكاء الثقافي (CQ)؟', 'تدريب يبني القدرة على العمل بفعالية مع أشخاص من ثقافات أخرى، ويغطي الدافع، والمعرفة بالاختلافات الثقافية، والتخطيط للمواقف بين الثقافات، وتكييف السلوك.'), ('من يقدّم تدريب الذكاء الثقافي في الإمارات؟', 'هشام السعيد، مدرب معتمد في الذكاء الثقافي (CQ) مقيم في دبي، يقدّم ورش عمل في الذكاء الثقافي للمديرين والفرق في الإمارات ودول الخليج، بالعربية والإنجليزية.'), ('لمن تدريب الذكاء الثقافي؟', 'لمديري الفرق متعددة الجنسيات، وللفرق كاملة، ولموظفي خدمة المتعاملين، ولفرق الموارد البشرية المسؤولة عن التهيئة والشمول.'), ('كيف أبدأ؟', 'أرسل استفساراً قصيراً من صفحة التواصل، أو راسلني على hisham@hishamelsaied.com، تذكر فيه لمن التدريب وما الذي تريد أن يتغيّر، بلا أي التزام.')], 'svc': ('Cultural intelligence (CQ) training', 'تدريب الذكاء الثقافي (CQ)', 'Cultural intelligence training', 'تدريب الذكاء الثقافي')}})
TOPIC_PAGES.update({'presence-coach': {'en': [('Who offers executive presence coaching in Dubai and the UAE?', 'Hisham Elsaied is an ICF Professional Certified Coach (PCC) and former regional HR director in Dubai. He coaches senior leaders on executive presence and communication across the UAE and the GCC, in Arabic and English.'), ('Can you help me prepare for a board presentation?', 'Yes. A single session is often enough before one important meeting. You rehearse the opening out loud, tighten the recommendation and practise the difficult questions.'), ('Do you prepare leaders for keynotes, podcasts and interviews?', 'Yes. Hisham speaks at conferences and has been a guest on several podcasts, and he helps leaders prepare talks, panels and interviews in their own voice.'), ('Can the coaching be in Arabic?', 'Yes. Sessions can be in Arabic, in English, or in both, which helps when you present in one language and think in the other.'), ('Is this the same as presentation skills training?', 'No. Training teaches a group a set of techniques. Coaching works on you and one real situation at a time. Groups that need the skills can book in-house training instead.')], 'ar': [('من يقدّم كوتشينج الحضور القيادي في دبي والإمارات؟', 'هشام السعيد كوتش محترف معتمد من الاتحاد الدولي للكوتشينج (ICF PCC) ومدير إقليمي سابق للموارد البشرية، مقيم في دبي. يعمل مع كبار القادة على الحضور القيادي والتواصل في الإمارات ودول الخليج، بالعربية والإنجليزية.'), ('هل تساعدني في الاستعداد لعرض أمام مجلس الإدارة؟', 'نعم. جلسة واحدة تكفي في كثير من الأحيان قبل اجتماع مهم. تتدرّب على الافتتاح بصوت مسموع، وتُحكم صياغة توصيتك، وتستعد للأسئلة الصعبة.'), ('هل تساعد القادة في الاستعداد للكلمات والبودكاست والمقابلات؟', 'نعم. يتحدث هشام في المؤتمرات وحلّ ضيفاً على عدد من البودكاست، ويساعد القادة على إعداد كلماتهم وجلساتهم ومقابلاتهم بأسلوبهم الخاص.'), ('هل يمكن أن يكون الكوتشينج بالعربية؟', 'نعم. يمكن أن تكون الجلسات بالعربية أو الإنجليزية أو بكلتيهما، وهذا مفيد حين تقدّم بلغة وتفكر بأخرى.'), ('هل هذا هو نفسه التدريب على مهارات العرض؟', 'لا. التدريب يعلّم مجموعة من الناس أساليب محددة، أما الكوتشينج فيعمل معك أنت وعلى موقف حقيقي في كل مرة. ويمكن للمجموعات التي تحتاج إلى هذه المهارات طلب تدريب داخلي.')], 'svc': ('Executive presence and communication coaching', 'كوتشينج الحضور القيادي والتواصل', 'Executive coaching', 'كوتشينج تنفيذي')}})
for _k, _v in TOPIC_PAGES.items():
    LOC_FAQ[_k] = {"en": _v["en"], "ar": _v["ar"]}
GCC_AREA = [{"@type": "Country", "name": n} for n in ("United Arab Emirates", "Saudi Arabia", "Oman", "Kuwait", "Qatar", "Bahrain")]



from art_faq import ART_FAQ

def faq_html(key, ar):
    import html as _html
    rows = LOC_FAQ[key]["ar" if ar else "en"]
    return "\n".join(f'        <details{" open" if i == 0 else ""}><summary>{_html.escape(q)}</summary><p>{_html.escape(a)}</p></details>' for i, (q, a) in enumerate(rows))

BOOKS = [
    ("The Moving Line", "The 300-year race to build a thinking machine", "/img/book-the-moving-line.jpg", "History of artificial intelligence"),
    ("The Hidden Board", "How Your Brain Plays the Game of Being Human", "/img/book-the-hidden-board.jpg", "Psychology and popular science"),
    ("You Can't Fire the Machine", "Experience, blame and the future of leadership in the Middle East", "/img/book-you-cant-fire-the-machine-box.jpg", "Leadership and artificial intelligence in the Middle East"),
]
# Ebooks and audiobooks sold on the shop page: title, subtitle, cover slug, subject, pages
SHOP_BOOKS = [
    ("The Old Job", "You got the new one. You're still doing the old one.", "the-old-job", "Leadership transitions"),
    ("Can I Close the Door?", "The conversations we put off, and how to have them", "can-i-close-the-door", "Difficult conversations at work"),
    ("Passed Over", "What to do when the promotion goes to someone else", "passed-over", "Careers and promotion"),
    ("Ask, Then Tell", "Coaching for managers who don't have the time", "ask-then-tell", "Coaching skills for managers"),
    ("Who Owns Your Time?", "The Long Story of Work", "who-owns-your-time", "History of work"),
]
AMAZON = {"The Moving Line": "https://www.amazon.com/dp/B0HRS7CQFY", "The Hidden Board": "https://www.amazon.com/dp/B0HR2QLZD5"}
# Length of each YouTube video, read from YouTube on 25 Dec 2026
VIDEO_LEN = {'TZ44uo-LleQ': 'PT33M38S', 'vZPfe2Lh18I': 'PT29M59S', '3u2RgcnxhOU': 'PT31M5S', 'S2xIsEFlZDY': 'PT32M49S', 'ojHBFPRFzeU': 'PT43M13S', 'z_S9lsvSaCY': 'PT37M16S'}
MEDIA = [
    ("Article", "Why the Middle East needs a new kind of creative leadership", "https://campaignme.com/why-the-middle-east-needs-a-new-kind-of-creative-leadership/", "2025-07-31", "Campaign Middle East"),
    ("Article", "From Ancient History to the Digital Age: The Evolving Models of the HR Function", "https://www.thehrobserver.com/indepth/from-ancient-history-to-the-digital-age-the-evolving-models-of-the-hr-function/", "2024-09-16", "The HR Observer"),
    ("Article", "Situational Leadership: Do leaders have to be consistent?", "https://www.linkedin.com/pulse/situational-leadership-do-leaders-have-consistent-hisham-elsaied", "2022-07-19", "LinkedIn"),
    ("PodcastEpisode", "Redefining Employee Experience in a Multicultural Workforce", "https://audioboom.com/posts/8797374", "2025-10-29", "greytFM"),
    ("PodcastEpisode", "What Makes Cross-Cultural Collaboration Work?", "https://www.vantagecircle.com/en/blog/podcasts/vantage-influencers/what-makes-cross-cultural-collaboration-work/", "2024-11-28", "Vantage Circle"),
    ("VideoObject", "The Manager Effect: the power to make or break the employee experience", "https://www.youtube.com/watch?v=TZ44uo-LleQ", "2026-12-06T03:28:49-08:00", 'Sana Khammash'),
    ("VideoObject", 'Eclectic Leadership Movement Podcast', "https://www.youtube.com/watch?v=vZPfe2Lh18I", "2025-10-21T03:11:02-07:00", 'Eclectic Leadership'),
    ("VideoObject", "5 O'Clock Tea Talks, episode 31, with host Seda Tekeci", "https://www.youtube.com/watch?v=3u2RgcnxhOU", "2025-07-30T21:36:52-07:00", 'Coach Magazine Global'),
    ("VideoObject", 'Cross-cultural awareness', "https://www.youtube.com/watch?v=S2xIsEFlZDY", "2024-04-17T21:30:08-07:00", 'cultureA Podcast'),
    ("VideoObject", 'Interview like a pro: inside the mind of your HR interviewer', "https://www.youtube.com/watch?v=ojHBFPRFzeU", "2025-01-28T19:00:47-08:00", 'Alchemy Search'),
    ("VideoObject", 'Beyond benefits: how AI is redefining employee happiness', "https://www.youtube.com/watch?v=z_S9lsvSaCY", "2025-06-18T05:45:50-07:00", 'Employee Happiness Awards'),
]


def gitdate(key, ar=False):
    """Last real change to a page's source, from git history (falls back to today for uncommitted edits)."""
    import subprocess, datetime
    rel = os.path.join("src", "ar" if ar else "", key + ".html")
    try:
        dirty = subprocess.run(["git", "status", "--porcelain", "--", rel], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        if dirty:
            return datetime.date.today().isoformat()
        d = subprocess.run(["git", "log", "-1", "--format=%cs", "--", rel], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        return d or "2026-11-16"
    except Exception:
        return "2026-11-16"


def person(ar=False):
    creds = [
        ("ICF Professional Certified Coach (PCC)", "International Coaching Federation"),
        ("Chartered Fellow (FCIPD)", "Chartered Institute of Personnel and Development"),
        ("Fellow Certified Practitioner (FCPHR)", "Australian HR Institute"),
        ("Hogan Certified Assessor", "Hogan Assessments"),
        ("Cultural Intelligence (CQ) Certified Trainer", "Cultural Intelligence Center"),
        ("MBTI Certified Practitioner", "The Myers-Briggs Company"),
    ]
    return {
        "@type": "Person",
        "@id": PERSON_ID,
        "name": "هشام السعيد" if ar else "Hisham Elsaied",
        "alternateName": ["Hisham Elsaied" if ar else "هشام السعيد", "Hisham ElSaied", "Hisham El Saied", "Hisham El-Saied", "Hesham Elsaied", "Hesham El Saied"],
        "givenName": "Hisham", "familyName": "Elsaied",
        "url": SITE + ("/ar/" if ar else "/"),
        "mainEntityOfPage": SITE + ("/ar/about/" if ar else "/about/"),
        "hasOccupation": [
            {"@type": "Occupation", "name": "Executive coach", "occupationLocation": [{"@type": "City", "name": "Dubai"}, {"@type": "Country", "name": "United Arab Emirates"}],
             "skills": "Executive coaching, leadership coaching, HR leadership, coaching in Arabic and English"},
            {"@type": "Occupation", "name": "Corporate trainer", "occupationLocation": [{"@type": "City", "name": "Dubai"}, {"@type": "Country", "name": "United Arab Emirates"}],
             "skills": "Leadership training, management training, HR training, cultural intelligence training, training in Arabic and English"},
            {"@type": "Occupation", "name": "Keynote speaker", "occupationLocation": {"@type": "Country", "name": "United Arab Emirates"}},
            {"@type": "Occupation", "name": "Author"}],
        "memberOf": [{"@type": "Organization", "name": "International Coaching Federation", "url": "https://coachingfederation.org/"},
                     {"@type": "Organization", "name": "Chartered Institute of Personnel and Development", "url": "https://www.cipd.org/"}],
        "homeLocation": {"@type": "City", "name": "Dubai", "containedInPlace": {"@type": "Country", "name": "United Arab Emirates"}},
        "image": [SITE + "/img/hisham-elsaied-portrait.jpg", SITE + "/img/hisham-closeup.jpg", SITE + "/img/ph-hrse-podium.jpg", SITE + "/img/ph-nice-qa.jpg", SITE + "/img/ph-speak-blue.jpg"],
        "jobTitle": "كوتش تنفيذي ومدرب ومستشار في تطوير القيادات" if ar else "Executive Coach, Corporate Trainer and Leadership Development Consultant",
        "description": ("كوتش تنفيذي ومدرب ومتحدث مقيم في دبي، ومدير إقليمي سابق للموارد البشرية. يعمل مع القادة والعاملين في الموارد البشرية في دول الخليج على ما يغيّره الذكاء الاصطناعي في بيئة العمل وما يبقى القائد مسؤولاً عنه، بالعربية والإنجليزية."
                        if ar else "Dubai-based executive coach, trainer and speaker, and a former regional HR director. Works with leaders and HR people across the GCC on how AI is changing the workplace and what leaders still have to answer for themselves, in Arabic and English."),
        "disambiguatingDescription": ("كوتش تنفيذي ومدرب ومؤلف مقيم في دبي، ومدير إقليمي سابق للموارد البشرية. درس الهندسة الكهربائية في جامعة عين شمس."
                                     if ar else "Executive coach, corporate trainer and author based in Dubai, and a former regional HR director. BSc Electrical Engineering, Ain Shams University."),
        "email": "mailto:hisham@hishamelsaied.com",
        "address": {"@type": "PostalAddress", "addressLocality": "Dubai", "addressCountry": "AE"},
        "knowsLanguage": ["en", "ar"],
        "knowsAbout": [
            "Leadership in the age of AI", "Executive coaching", "Leadership development", "Leadership training", "Corporate training", "HR training", "Manager to leader transition",
            "Executive presence", "Strategic HR", "HR business partnering", "Workforce planning",
            "Succession planning", "Assessment centres", "Hogan assessments",
            "Cultural intelligence", "Cultural intelligence training", "Interviewing and selection", "AI in HR", "Leadership accountability when AI is used at work", "Executive coaching in Arabic", "Executive coaching in the Middle East", "History of artificial intelligence",
        ],
        "hasCredential": [
            {"@type": "EducationalOccupationalCredential", "name": n,
             "recognizedBy": {"@type": "Organization", "name": o}} for n, o in creds
        ],
        "alumniOf": {"@type": "CollegeOrUniversity", "name": "جامعة عين شمس" if ar else "Ain Shams University"},
        "award": ["Top 100 Global Power Leaders in HR, White Page International (2023)", "CIPD award winner", "Top 20 HR Influencers in the UAE 2025 (Favikon)"],
        "sameAs": ["https://www.linkedin.com/in/hishamelsaied/", "https://www.linkedin.com/company/hishamelsaied/", "https://x.com/hishamelsaied", "https://www.youtube.com/@hishamelsaiedcoach", "https://www.instagram.com/hisham_elsaied/",
                   "https://informaconnect.com/hr-summit-expo/speakers/hisham-elsaied-fcipd/"],
    }


def business(ar=False):
    return {
        "@type": "ProfessionalService",
        "@id": BUSINESS_ID,
        "name": "هشام السعيد، كوتشينج تنفيذي" if ar else "Hisham Elsaied, Executive Coaching",
        "alternateName": "Hisham Elsaied, Executive Coaching" if ar else "هشام السعيد، كوتشينج تنفيذي",
        "url": SITE + ("/ar/" if ar else "/"),
        "image": SITE + "/img/og-image.jpg",
        "description": ("كوتشينج تنفيذي وبرامج تدريبية وكلمات رئيسية وورش عمل للقادة والعاملين في الموارد البشرية الذين يغيّر الذكاء الاصطناعي عملهم. دبي والإمارات ودول الخليج. بالعربية والإنجليزية."
                        if ar else "Executive coaching, in-house training, keynotes and workshops for leaders and HR people whose work is changing with AI. Dubai, UAE and the wider GCC. Arabic and English."),
        "founder": {"@id": PERSON_ID},
        "email": "hisham@hishamelsaied.com",
        "address": {"@type": "PostalAddress", "addressLocality": "Dubai", "addressCountry": "AE"},
        "areaServed": [{"@type": "Country", "name": c} for c in GCC],
        "availableLanguage": ["English", "Arabic"],
        "knowsAbout": ["Leadership in the age of AI", "Executive coaching", "Leadership training", "HR capability", "Talent assessment", "الكوتشينج التنفيذي", "تدريب القيادات", "الموارد البشرية"],
    }


def service(name, desc, path, stype):
    return {
        "@type": "Service",
        "name": name,
        "serviceType": stype,
        "description": desc,
        "url": SITE + path,
        "provider": {"@id": PERSON_ID},
        "areaServed": [{"@type": "Country", "name": c} for c in GCC],
        "availableLanguage": ["English", "Arabic"],
    }


def breadcrumb(page, ar=False):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "الرئيسية" if ar else "Home", "item": SITE + ("/ar/" if ar else "/")},
            *([{"@type": "ListItem", "position": 2, "name": "الكتب" if ar else "Books", "item": SITE + ("/ar/books/" if ar else "/books/")}] if page["key"].startswith("book-") else []),
            {"@type": "ListItem", "position": 3 if page["key"].startswith("book-") else 2, "name": page["nav"], "item": SITE + page["path"]},
        ],
    }


def graph(page, ar=False):
    g = [person(ar), business(ar),
         {"@type": "WebSite", "@id": SITE + ("/ar/#website" if ar else "/#website"), "url": SITE + ("/ar/" if ar else "/"),
          "name": "هشام السعيد" if ar else "Hisham Elsaied", "inLanguage": "ar" if ar else "en", "publisher": {"@id": PERSON_ID}}]
    k = page["key"]
    if k == "coaching":
        if ar:
            g.append(service("الكوتشينج التنفيذي في الإمارات للقادة ومديري الموارد البشرية",
                             "كوتشينج فردي للقادة ومديري الموارد البشرية الذين يغيّر الذكاء الاصطناعي وظائفهم: من يحدّد الإيقاع، وعمّ يُسأل القائد، ومتى يرفض ما يقترحه الذكاء الاصطناعي، وما قيمة خبرته. وأيضاً لمن حصل على دور جديد أو أكبر، أو تجاوزته الترقية.",
                             page["path"], "كوتشينج تنفيذي"))
            faq = visible_faq("ar/coaching.html")
        else:
            g.append(service("Executive coaching in the UAE for leaders and HR directors",
                             "One-to-one executive coaching for leaders and HR directors whose job is changing with AI: who sets the pace, what they answer for, when to overrule AI, and what their experience is worth. Also for a new or bigger role, or after being passed over.",
                             page["path"], "Executive coaching"))
            faq = visible_faq("coaching.html")
        g.append({"@type": "FAQPage", "inLanguage": "ar" if ar else "en", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    if k == "organisations":
        g.append(service("الكوتشينج التنفيذي للمؤسسات" if ar else "Executive coaching for organisations",
                         page["desc"], page["path"], "كوتشينج تنفيذي" if ar else "Executive coaching"))
        g.append({"@type": "FAQPage", "inLanguage": "ar" if ar else "en", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in ([('كم يستغرق برنامج الكوتشينج التنفيذي مع هشام السعيد؟', 'ثلاثة أشهر تقريباً في العادة، مع لقاء ثلاثي لتحديد الأهداف في البداية، ومراجعتين ثلاثيتين في المنتصف والنهاية.'), ('ما الذي تعرفه المؤسسة من الكوتشينج التنفيذي؟', 'الأهداف المتفق عليها، وما إذا كانت الجلسات تُعقد، والتقدم الذي يُناقش في المراجعات. أما محتوى الجلسات فيبقى سرياً وفق ميثاق أخلاقيات ICF.'), ('كيف يُقاس التغيير الناتج عن الكوتشينج؟', 'يقيّم المدير وعدد من الزملاء القائد على الأهداف المتفق عليها في البداية والنهاية، فترى المؤسسة إن كان الآخرون قد لاحظوا التغيير. ويمكن إضافة تقييم Hogan أو ٣٦٠.'), ('هل يمكن تقديم الكوتشينج التنفيذي بالعربية في الإمارات؟', 'نعم. يعمل هشام السعيد بالعربية والإنجليزية، حضورياً في الإمارات، وعبر الإنترنت أو حضورياً في دول الخليج.')] if ar else [('How long does an executive coaching engagement with Hisham Elsaied last?', 'Usually about three months, with a three-way goal-setting meeting at the start and three-way reviews at the midpoint and the end.'), ('What does the organisation hear from executive coaching?', 'The goals agreed in the three-way meeting, whether sessions are taking place, and progress discussed openly at the reviews. The content of sessions stays confidential under the ICF Code of Ethics.'), ('How is the change from coaching measured?', 'The manager and a few colleagues rate the leader on the agreed goals at the start and the end, so the organisation sees whether others noticed the change. A Hogan assessment or 360 can be added.'), ('Can executive coaching be delivered in Arabic in the UAE?', 'Yes. Hisham Elsaied coaches in Arabic and English, in person in the UAE and online or in person across the GCC.')])]})
    if k == "arabic-coach":
        g.append(service("كوتشينج تنفيذي باللغة العربية" if ar else "Executive coaching in Arabic and English",
                         "كوتشينج تنفيذي فردي بالعربية والإنجليزية لقادة في الإمارات ودول الخليج." if ar else "One-to-one executive coaching in Arabic and English for leaders in the UAE and the Gulf.",
                         page["path"], "كوتشينج تنفيذي" if ar else "Executive coaching"))
        g.append({"@type": "FAQPage", "inLanguage": "ar" if ar else "en", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in (ARQA_AR if ar else ARQA_EN)]})
    if k in TOPIC_PAGES:
        _s = TOPIC_PAGES[k]["svc"]
        sv = service(_s[1] if ar else _s[0], page["desc"], page["path"], _s[3] if ar else _s[2])
        sv["areaServed"] = GCC_AREA
        g.append(sv)
        g.append({"@type": "FAQPage", "inLanguage": "ar" if ar else "en", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in LOC_FAQ[k]["ar" if ar else "en"]]})
    elif k in LOC_FAQ:
        sv = service(("الكوتشينج التنفيذي في " + ("أبوظبي" if k == "loc-abu-dhabi" else "السعودية")) if ar else ("Executive coaching in " + ("Abu Dhabi" if k == "loc-abu-dhabi" else "Saudi Arabia")), page["desc"], page["path"], "كوتشينج تنفيذي" if ar else "Executive coaching")
        sv["areaServed"] = LOC_AREA[k]
        g.append(sv)
        g.append({"@type": "FAQPage", "inLanguage": "ar" if ar else "en", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in LOC_FAQ[k]["ar" if ar else "en"]]})
    if k == "speaking":
        if ar:
            g.append(service("كلمات رئيسية ومحاضرات وورش عمل",
                             "كلمات رئيسية ومحاضرات متخصصة وورش عمل عن الطريقة التي يغيّر بها الذكاء الاصطناعي بيئة العمل وما يبقى القادة مسؤولين عنه، وعن قيادة الأفراد وقدرات الموارد البشرية والمواهب والتقييم، بالعربية أو الإنجليزية.",
                             page["path"], "محاضرات وورش عمل في القيادة والموارد البشرية"))
        else:
            g.append(service("Keynotes, masterclasses and workshops",
                             "Keynotes, conference masterclasses and workshops on how AI is changing the workplace and what leaders and HR still answer for, and on leading people, HR capability, and talent and assessment, in Arabic or English.",
                             page["path"], "Leadership and HR speaking and workshops"))
        g[-1]["areaServed"] = g[-1]["areaServed"] + [{"@type": "Country", "name": "France"}]
        g.append({"@type": "FAQPage", "inLanguage": "ar" if ar else "en", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in visible_faq("ar/speaking.html" if ar else "speaking.html")]})
    if k in ("res-picker", "res-planner", "res-feedback", "res-transition", "res-hrd"):
        g.append({"@type": "WebApplication", "name": page["nav"], "description": page["desc"], "url": SITE + page["path"],
                  "applicationCategory": "BusinessApplication", "operatingSystem": "Any", "inLanguage": "ar" if ar else "en",
                  "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "AED"},
                  "author": {"@id": PERSON_ID}, "publisher": {"@id": PERSON_ID}})
    if k == "resources":
        tools = [x for x in (PAGES_AR if ar else PAGES) if x["key"] in ("res-picker", "res-planner", "res-feedback", "res-transition", "res-hrd", "self-check")]
        g.append({"@type": "CollectionPage", "name": ("أدوات ونماذج وأدلة للقادة والموارد البشرية" if ar else "Tools, templates and guides for leaders and HR"), "description": page["desc"], "url": SITE + page["path"],
                  "inLanguage": "ar" if ar else "en", "author": {"@id": PERSON_ID},
                  "mainEntity": {"@type": "ItemList", "itemListElement": [
                      {"@type": "ListItem", "position": i + 1, "name": t["nav"], "url": SITE + t["path"]} for i, t in enumerate(tools)]}})
    if k.startswith("art-"):
        g.append({"@type": "Article", "headline": page["title"], "description": page["desc"], "inLanguage": "ar" if ar else "en",
                  "author": {"@id": PERSON_ID}, "publisher": {"@id": PERSON_ID}, "datePublished": ART_DATES.get(k, "2026-11-15"),
                  "dateModified": gitdate(k, ar), "isPartOf": {"@id": SITE + ("/ar/#website" if ar else "/#website")},
                  "image": {"@type": "ImageObject", "url": SITE + "/img/" + og_img(page, ar), "width": 1200, "height": 630}, "mainEntityOfPage": SITE + page["path"]})
        CITES = {
            "art-evidence": [("What can we know about the effectiveness of coaching? A meta-analysis based only on randomized controlled trials", "https://research.vu.nl/en/publications/what-can-we-know-about-the-effectiveness-of-coaching-a-meta-analy/", "Academy of Management Learning and Education"),
                             ("The effectiveness of workplace coaching: a meta-analysis of learning and performance outcomes from coaching", "https://research.aston.ac.uk/en/publications/the-effectiveness-of-workplace-coaching-a-meta-analysis-of-learni/", "Journal of Occupational and Organizational Psychology"),
                             ("The relationship between working alliance and client outcomes in coaching: a meta-analysis", "https://fis.leuphana.de/en/publications/the-relationship-between-working-alliance-and-client-outcomes-in-/", "Human Relations")],
            "art-feedback": [("The effects of feedback interventions on performance: a historical review, a meta-analysis, and a preliminary feedback intervention theory", "https://cris.huji.ac.il/en/publications/the-effects-of-feedback-interventions-on-performance-a-historical/", "Psychological Bulletin")],
            "art-psych-safety": [("Psychological safety: a meta-analytic review and extension", "https://digitalcommons.odu.edu/management_fac_pubs/13/", "Personnel Psychology"),
                                 ("Guide: understand team effectiveness (Project Aristotle)", "https://rework.withgoogle.com/intl/en/guides/understand-team-effectiveness", "Google re:Work")],
            "art-imposter": [("Prevalence, predictors, and treatment of impostor syndrome: a systematic review", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7174434/", "Journal of General Internal Medicine")],
            "art-boss": [("Managing your boss", "https://hbr.org/2005/01/managing-your-boss", "Harvard Business Review")],
            "art-hr-director": [("Credible activism key HR skill, study concludes (2007 HR Competency Study)", "https://www.shrm.org/topics-tools/news/credible-activism-key-hr-skill-study-concludes", "SHRM"), ("Competencies for HR professionals who deliver outcomes", "https://deepblue.lib.umich.edu/handle/2027.42/138377", "Employment Relations Today")],
            "art-peers": [("Becoming the boss", "https://hbr.org/2007/01/becoming-the-boss", "Harvard Business Review"), ("Transitioning from peer to manager", "https://www.shrm.org/topics-tools/news/managing-smart/transitioning-from-peer-to-manager", "SHRM")],
            "art-delegation": [("Delegating: a huge management challenge for entrepreneurs", "https://news.gallup.com/businessjournal/182414/delegating-huge-management-challenge-entrepreneurs.aspx", "Gallup")],
            "art-multicultural": [("Cultural intelligence and work-related outcomes: a meta-analytic examination of joint effects and incremental predictive validity", "https://ideas.repec.org/a/eee/worbus/v56y2021i4s1090951621000213.html", "Journal of World Business"), ("Cultural intelligence: its measurement and effects on cultural judgment and decision making, cultural adaptation and task performance", "https://www.cambridge.org/core/journals/management-and-organization-review/article/cultural-intelligence-its-measurement-and-effects-on-cultural-judgment-and-decision-making-cultural-adaptation-and-task-performance/EEB4216A0F254559FF78DACC4F93762D", "Management and Organization Review")],
            "art-icf": [("ICF credentials: experience requirements", "https://coachingfederation.org/credentialing/prepare-for-icf-credential-application/experience-requirements/", "International Coaching Federation"), ("ICF credential renewal requirements", "https://coachingfederation.org/credentialing/renew-your-credential/", "International Coaching Federation")],
            "art-hogan": [("Hogan Assessments Bibliography 2025", "https://www.hoganassessments.com/wp-content/uploads/2025/01/HAS_Bibliography_2025.pdf", "Hogan Assessment Systems")],
            "art-seat-table": [("People before strategy: a new role for the CHRO", "https://hbr.org/2015/07/people-before-strategy-a-new-role-for-the-chro", "Harvard Business Review")],
            "art-leadership-training": [("Leadership training design, delivery, and implementation: a meta-analysis", "https://pubmed.ncbi.nlm.nih.gov/28749153/", "Journal of Applied Psychology")],
            "art-choose-trainer": [("Leadership training design, delivery, and implementation: a meta-analysis", "https://pubmed.ncbi.nlm.nih.gov/28749153/", "Journal of Applied Psychology")],
            "art-training-impact": [("Transfer of training: a meta-analytic review", "https://doi.org/10.1177/0149206309352880", "Journal of Management"), ("Leadership training design, delivery, and implementation: a meta-analysis", "https://pubmed.ncbi.nlm.nih.gov/28749153/", "Journal of Applied Psychology")],
            "art-transition-plan": [("Successfully transitioning to new leadership roles", "https://www.mckinsey.com/capabilities/people-and-organization/our-insights/successfully-transitioning-to-new-leadership-roles", "McKinsey & Company")],
            "art-passed-over": [("Talent hoarding in organizations", "https://www.aeaweb.org/research/talent-hoarding-organizations-germany", "American Economic Association"), ("The Peter Principle isn't just real, it's costly", "https://www.nber.org/digest/may18/peter-principle-isnt-just-real-its-costly", "NBER")],
            "art-director-promo": [("Talent hoarding in organizations", "https://www.aeaweb.org/research/talent-hoarding-organizations-germany", "American Economic Association"), ("How managers become leaders", "https://hbr.org/2012/06/how-managers-become-leaders", "Harvard Business Review")],
            "art-coaching-process": [("The relationship between working alliance and client outcomes in coaching: a meta-analysis", "https://fis.leuphana.de/en/publications/the-relationship-between-working-alliance-and-client-outcomes-in-/", "Human Relations")],
            "art-hipo": [("How to keep your top talent", "https://hbr.org/2010/05/how-to-keep-your-top-talent", "Harvard Business Review"), ("The pearls and perils of identifying potential", "https://ideas.repec.org/a/cup/inorps/v2y2009i04p377-412_00.html", "Industrial and Organizational Psychology"), ("Getting the right people in the hi-po pool", "https://www.shrm.org/executive-network/insights/people-strategy/getting-right-people-hi-po-pool", "SHRM")],
            "art-hrbp": [("A new mandate for human resources", "https://hbr.org/1998/01/a-new-mandate-for-human-resources", "Harvard Business Review"), ("The evolving strategic role of HR business partners", "https://www.gartner.com/en/human-resources/role/hr-business-partners", "Gartner")],
            "art-succession": [("2025 HR Insights Report", "https://media.ddiworld.com/research/ddi-hr-insights-report-2025.pdf", "DDI"), ("Paying more to get less: the effects of external hiring versus internal mobility", "https://repository.upenn.edu/mgmt_papers/65", "Administrative Science Quarterly"), ("Succession planning system for Dubai Government, Executive Council Resolution No. (81) of 2024", "https://mediaoffice.ae/en/news/2024/november/08-11/hamdan-bin-mohammed-issues-resolution-on-succession-planning-system", "Government of Dubai Media Office"), ("Succession planning and talent pool development framework in the federal government", "https://www.fahr.gov.ae/wp-content/uploads/2024/03/Succession-Planning-Talent-Pool-Development-Framework-in-The-Federal-Government.pdf", "Federal Authority for Government Human Resources")],
            "art-strategic": [("Strategic leadership: the essential skills", "https://hbr.org/2013/01/strategic-leadership-the-esssential-skills", "Harvard Business Review"), ("How managers become leaders", "https://hbr.org/2012/06/how-managers-become-leaders", "Harvard Business Review"), ("Develop strategic thinkers throughout your organization", "https://hbr.org/2014/02/develop-strategic-thinkers-throughout-your-organization", "Harvard Business Review"), ("How CEOs manage time", "https://hbr.org/2018/07/how-ceos-manage-time", "Harvard Business Review")],
            "art-ai-blame": [("Moffatt v. Air Canada: a misrepresentation by an AI chatbot", "https://www.mccarthy.ca/en/insights/blogs/techlex/moffatt-v-air-canada-misrepresentation-ai-chatbot", "McCarthy Tétrault"), ("The UAE Charter for the Development and Use of Artificial Intelligence", "https://uaelegislation.gov.ae/en/policy/details/the-uae-charter-for-the-development-and-use-of-artificial-intelligence", "UAE Legislation"), ("SDAIA to Asharq Al-Awsat: Saudi Arabia moving from adopting AI standards to shaping them", "https://english.aawsat.com/technology/5318035-sdaia-asharq-al-awsat-saudi-arabia-moving-adopting-ai-standards-shaping-them", "Asharq Al-Awsat"), ("Putting AI on the Org Chart: Evidence on Delegation and Accountability", "https://www.emmawiles.com/storage/ai_employee.pdf", "Wiles, Hsu, Bedard and Kropp")],
            "art-choose-speaker": [("Microsoft and LinkedIn release the 2024 Work Trend Index on the state of AI at work", "https://blogs.microsoft.com/blog/2024/05/08/microsoft-and-linkedin-release-the-2024-work-trend-index-on-the-state-of-ai-at-work/", "Microsoft"), ("UAE Strategy for Artificial Intelligence", "https://u.ae/en/about-the-uae/strategies-initiatives-and-awards/strategies-plans-and-visions/ai/uae-strategy-for-artificial-intelligence", "UAE Government"), ("Leadership training design, delivery, and implementation: a meta-analysis", "https://pubmed.ncbi.nlm.nih.gov/28749153/", "Journal of Applied Psychology")],
            "art-coaching-cost": [("2025 ICF Global Coaching Study", "https://coachingfederation.org/research/global-coaching-study", "International Coaching Federation"), ("What can coaches do for you? (with the research report The realities of executive coaching)", "https://hbr.org/2009/01/what-can-coaches-do-for-you", "Harvard Business Review"), ("ICF Code of Ethics", "https://coachingfederation.org/ethics/code-of-ethics", "International Coaching Federation")],
            "art-presence": [("Executive presence: key findings", "https://coqual.org/wp-content/uploads/2020/09/26_executivepresence_keyfindings-1.pdf", "Coqual (Center for Talent Innovation)")],
        }
        art_node = g[-1]
        if k in ART_FAQ:
            g.append({"@type": "FAQPage", "inLanguage": "ar" if ar else "en", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in ART_FAQ[k]["ar" if ar else "en"]]})
        if k in CITES:
            art_node["citation"] = [{"@type": "CreativeWork" if j in ("Google re:Work", "SHRM", "Harvard Business Review", "Coqual (Center for Talent Innovation)", "Gallup", "Gartner", "DDI", "Government of Dubai Media Office", "Federal Authority for Government Human Resources", "International Coaching Federation", "Hogan Assessment Systems", "Microsoft", "UAE Government") else "ScholarlyArticle", "name": n, "url": u, "publisher": {"@type": "Organization", "name": j}} for n, u, j in CITES[k]]
        if k == "art-numbers":
            art_node["citation"] = [
                {"@type": "CreativeWork", "name": "2025 ICF Global Coaching Study", "url": "https://coachingfederation.org/research/global-coaching-study", "publisher": {"@type": "Organization", "name": "International Coaching Federation"}},
                {"@type": "CreativeWork", "name": "2023 ICF Global Coaching Study, Executive Summary", "url": "https://coachingfederation.org/app/uploads/2023/04/2023ICFGlobalCoachingStudy_ExecutiveSummary.pdf", "publisher": {"@type": "Organization", "name": "International Coaching Federation"}}]
    if k in ("home", "books", "shop"):
        for name, sub_, img, about in (BOOKS[:2] if k == "shop" else BOOKS):
            g.append({"@type": "Book", "name": name, "alternativeHeadline": sub_, "author": {"@id": PERSON_ID},
                      "inLanguage": "en", "image": SITE + img, "about": about, "url": SITE + ("/ar/books/" if ar else "/books/"), **({"sameAs": AMAZON[name]} if name in AMAZON else {}),
                      **({"bookFormat": "https://schema.org/EBook", "offers": {"@type": "Offer", "price": "9.99", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "https://buy.stripe.com/5kQfZhg4HdSpaOd2o06Vq05"}} if name == "The Moving Line" else {})})
    if k in ("home", "books", "shop"):
        g += [book_node(b, ar) for b in BOOK_PAGES]
    if k == "speaker-kit":
        g.append({"@type": "WebPage", "@id": SITE + page["path"], "url": SITE + page["path"], "name": page["title"], "description": page["desc"], "inLanguage": "ar" if ar else "en", "about": {"@id": PERSON_ID}, "mainEntity": {"@id": PERSON_ID}})
    if k.startswith("book-"):
        b = next(x for x in BOOK_PAGES if "book-" + x["slug"] == k)
        g.append(book_node(b, ar))
        g.append({"@type": "WebPage", "@id": SITE + page["path"], "url": SITE + page["path"], "name": page["title"], "description": page["desc"], "inLanguage": "ar" if ar else "en", "mainEntity": {"@id": f"{SITE}/books/{b['slug']}/#book"}, "author": {"@id": PERSON_ID}})
        g.append({"@type": "FAQPage", "inLanguage": "ar" if ar else "en", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in (b["afaq"] if ar else b["faq"])]})
    if k == "ai-speaker":
        _t, _n, _u, _d, _p = next(m for m in MEDIA if m[2].endswith("z_S9lsvSaCY"))
        g.append({"@type": "VideoObject", "name": _n, "url": _u, "embedUrl": _u.replace("watch?v=", "embed/"), "thumbnailUrl": "https://i.ytimg.com/vi/z_S9lsvSaCY/hqdefault.jpg",
                  "uploadDate": _d, "duration": VIDEO_LEN["z_S9lsvSaCY"], "inLanguage": "en", "actor": {"@id": PERSON_ID}, "publisher": {"@type": "Organization", "name": _p},
                  "description": "Hisham Elsaied talks about how AI is changing hiring, HR and employee experience."})
    if k == "media":
        g.append({"@type": "ItemList", "name": "Articles and podcasts by Hisham Elsaied", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "item": dict({"@type": (t if t != "VideoObject" or d else "CreativeWork"), "name": n, "url": u, ("author" if t == "Article" else "actor"): {"@id": PERSON_ID},
                   "publisher": {"@type": "Organization", "name": pub}},
                  **({"datePublished": d} if d else {}),
                  # Google requires uploadDate on VideoObject; videos without a known date are listed as plain CreativeWork.
                  **({"embedUrl": u.replace("watch?v=", "embed/"), "thumbnailUrl": "https://i.ytimg.com/vi/" + u.split("=")[-1] + "/hqdefault.jpg",
                      "uploadDate": d, "duration": VIDEO_LEN[u.split("=")[-1]], "description": n + ", with Hisham Elsaied."} if t == "VideoObject" and d else
                     {"genre": "Video interview", "description": n + ", with Hisham Elsaied.", "thumbnailUrl": "https://i.ytimg.com/vi/" + u.split("=")[-1] + "/hqdefault.jpg"} if t == "VideoObject" else {}))}
            for i, (t, n, u, d, pub) in enumerate(MEDIA)]})
    if k == "newsletter":
        g.append({"@type": "Periodical", "@id": SITE + page["path"] + "#newsletter", "name": "ممكن أقفل الباب؟" if ar else "Can I close the door?",
                  "alternateName": "Can I close the door?" if ar else "ممكن أقفل الباب؟", "description": page["desc"], "url": SITE + page["path"],
                  "inLanguage": "ar" if ar else "en", "isAccessibleForFree": True, "genre": "نشرة عن القيادة والعمل" if ar else "Leadership newsletter",
                  "about": ["القيادة", "الترقية", "المدير الصعب", "الموارد البشرية", "الذكاء الاصطناعي في الإدارة"] if ar else ["Leadership", "Promotion", "Managing a difficult boss", "Human resources", "AI and leadership"],
                  "image": SITE + "/img/" + og_img(page, ar), "author": {"@id": PERSON_ID}, "publisher": {"@id": PERSON_ID},
                  "sameAs": "https://www.linkedin.com/newsletters/7541781248428654592/" if ar else "https://www.linkedin.com/newsletters/6928017520293462016/"})
    if k == "about":
        g.append({"@type": "ProfilePage", "url": SITE + page["path"], "inLanguage": "ar" if ar else "en", "mainEntity": {"@id": PERSON_ID}})
    if k == "profile":
        # Sources are read from the page itself, so the visible list and the markup can't drift apart.
        body = open(os.path.join(SRC, "ar" if ar else "", "profile.html"), encoding="utf-8").read()
        refs = re.findall(r'<li id="source-\d+"><a href="([^"]+)"[^>]*>(.*?)</a></li>', body)
        g[0]["mainEntityOfPage"] = SITE + page["path"]
        g[0]["subjectOf"] = [{"@type": "WebPage", "name": t, "url": u} for u, t in refs if "amazon.com" not in u]
        g.append({"@type": "ProfilePage", "@id": SITE + page["path"] + "#profile", "url": SITE + page["path"], "name": page["title"], "inLanguage": "ar" if ar else "en",
                  "dateCreated": "2026-12-24", "dateModified": gitdate(k, ar), "mainEntity": {"@id": PERSON_ID}, "citation": [u for u, _ in refs]})
    if page["nav"]:
        g.append(breadcrumb(page, ar))
    return {"@context": "https://schema.org", "@graph": g}


def counterpart(page, ar):
    if page["key"] == "404":
        return "/" if ar else "/ar/"
    if page["key"] == "session-booked":
        return "/session-booked/" if ar else "/ar/session-booked/"
    if page["key"] == "shop-library":
        return "/shop/library/" if ar else "/ar/shop/library/"
    if page["key"] == "shop-download":
        return "/shop/download/" if ar else "/ar/shop/download/"
    other = PAGES if ar else PAGES_AR
    return next(p["path"] for p in other if p["key"] == page["key"])


def header(page, ar=False):
    pages = PAGES_AR if ar else PAGES
    base = "/ar" if ar else ""
    order = ["coaching", "training", "organisations", "speaking", "media", "insights", "resources", "shop", "about", "contact"]
    links = []
    for key in order:
        p = next(x for x in pages if x["key"] == key)
        cur = ' aria-current="page"' if p["key"] == page["key"] else ""
        short = {"speaking": "المحاضرات" if ar else "Speaking", "organisations": "للمؤسسات" if ar else "Organisations"}.get(key, p["nav"])
        links.append(f'      <a href="{p["path"]}"{cur}>{short}</a>')
    ask = ('      <a class="nav-ai" href="/ar/#ask-hisham"><b>اسأل هشام</b><small>كوتش ذكي · قريباً</small></a>' if ar
           else '      <a class="nav-ai" href="/#ask-hisham"><b>Ask Hisham</b><small>AI coach · soon</small></a>')
    switch = (f'      <a class="lang" href="{counterpart(page, ar)}" hreflang="en" lang="en">English</a>' if ar
              else f'      <a class="lang" href="{counterpart(page, ar)}" hreflang="ar" lang="ar">العربية</a>')
    brand = ('<b>هشام السعيد</b><span>FCIPD &nbsp;·&nbsp; ICF PCC</span>' if ar
             else '<b>Hisham Elsaied</b><span>FCIPD &nbsp;·&nbsp; ICF PCC</span>')
    menu = "القائمة" if ar else "Menu"
    enquire = "احجز مكالمة مجانية" if ar else "Book a free call"
    enquire_m = "مكالمة مجانية" if ar else "Free call"
    return f"""<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{base}/">{brand}</a>
    <a class="btn book-m" href="https://app.cronofy.com/add_to_calendar/scheduling/ZOT6eIZc" target="_blank" rel="noopener">{enquire_m}</a>
    <button class="menu-toggle" id="menu-toggle" type="button" aria-expanded="false" aria-controls="nav">{menu}</button>
    <nav class="nav" id="nav" aria-label="{'القائمة الرئيسية' if ar else 'Main'}">
{chr(10).join(links)}
{ask}
{switch}
      <a class="li" href="https://www.linkedin.com/in/hishamelsaied/" target="_blank" rel="noopener" aria-label="LinkedIn"><svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3zM9 9h3.8v1.7h.1c.5-1 1.8-2 3.7-2 4 0 4.7 2.6 4.7 6V21h-4v-5.5c0-1.3 0-3-1.8-3s-2.1 1.4-2.1 2.9V21H9z"/></svg></a>
      <a class="btn" href="https://app.cronofy.com/add_to_calendar/scheduling/ZOT6eIZc" target="_blank" rel="noopener">{enquire}</a>
    </nav>
  </div>
</header>"""


FOOTER = """<footer class="site-footer">
  <div class="wrap">
    <div>
      <a class="brand" href="/"><b>Hisham Elsaied</b><span>Executive coach and trainer &nbsp;·&nbsp; Dubai, UAE</span></a>
      <p class="foot-note">Executive coaching, in-house training, keynotes and workshops across the UAE, Saudi Arabia, Oman, Kuwait, Qatar and Bahrain. Arabic and English.</p>
    </div>
    <div class="foot-links">
      <a href="/about/">About</a>
      <a href="/hisham-elsaied/">Profile and sources</a>
      <a href="/coaching/">Coaching</a>
      <a href="/training/">Training</a>
      <a href="/speaking/">Speaking and workshops</a>
      <a href="/speaker-kit/">Speaker kit</a>
      <a href="/media/">Media</a>
      <a href="/shop/">Shop</a>
      <a href="/books/">Books</a>
      <a href="/coaching-for-organisations/">For organisations</a>
      <a href="/insights/">Insights</a>
      <a href="/newsletter/">Newsletter</a>
      <a href="/resources/">Free resources</a>
      <a href="/arabic-speaking-executive-coach-uae/">Arabic-speaking coach</a>
      <a href="/executive-coach-abu-dhabi/">Executive coach in Abu Dhabi</a>
      <a href="/executive-presence-coach-uae/">Executive presence coach</a>
      <a href="/executive-coach-saudi-arabia/">Executive coach in Saudi Arabia</a>
      <a href="/leadership-coach-new-directors-general-managers/">Coaching for new directors and GMs</a>
      <a href="/career-coach-hr-professionals/">Career coaching for HR</a>
      <a href="/ai-leadership-keynote-speaker/">AI and leadership speaker</a>
      <a href="/leadership-training-uae/">Leadership training</a>
      <a href="/hr-training-uae/">HR training</a>
      <a href="/arabic-speaking-corporate-trainer-uae/">Arabic-speaking trainer</a>
      <a href="/leadership-training-saudi-arabia/">Training in Saudi Arabia</a>
      <a href="/cultural-intelligence-training-uae/">Cultural intelligence training</a>
      <a href="/hr-self-check/">HR self-check</a>
      <a href="/exam-prep/">ICF ACC and PCC exam prep app</a>
      <a href="/contact/">Contact</a>
      <a href="/ar/" hreflang="ar" lang="ar">العربية</a>
      <a class="li" href="https://www.linkedin.com/in/hishamelsaied/" target="_blank" rel="noopener" aria-label="LinkedIn"><svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3zM9 9h3.8v1.7h.1c.5-1 1.8-2 3.7-2 4 0 4.7 2.6 4.7 6V21h-4v-5.5c0-1.3 0-3-1.8-3s-2.1 1.4-2.1 2.9V21H9z"/></svg></a>
      <a class="li" href="https://www.youtube.com/@hishamelsaiedcoach" target="_blank" rel="noopener" aria-label="YouTube"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12 31 31 0 0 0 1 16.8a3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8zM9.7 15.2V8.8l5.8 3.2z"/></svg></a>
    </div>
  </div>
</footer>"""


FOOTER_AR = """<footer class="site-footer">
  <div class="wrap">
    <div>
      <a class="brand" href="/ar/"><b>هشام السعيد</b><span>كوتش تنفيذي ومدرب &nbsp;·&nbsp; دبي، الإمارات</span></a>
      <p class="foot-note">كوتشينج تنفيذي وبرامج تدريبية للمؤسسات وكلمات رئيسية وورش عمل في الإمارات والسعودية وعُمان والكويت وقطر والبحرين. بالعربية والإنجليزية.</p>
    </div>
    <div class="foot-links">
      <a href="/ar/about/">نبذة عني</a>
      <a href="/ar/hisham-elsaied/">السيرة والمصادر</a>
      <a href="/ar/coaching/">الكوتشينج</a>
      <a href="/ar/training/">التدريب</a>
      <a href="/ar/speaking/">المحاضرات وورش العمل</a>
      <a href="/ar/speaker-kit/">ملف المتحدث</a>
      <a href="/ar/media/">الإعلام</a>
      <a href="/ar/shop/">المتجر</a>
      <a href="/ar/books/">الكتب</a>
      <a href="/ar/coaching-for-organisations/">للمؤسسات</a>
      <a href="/ar/insights/">مقالات</a>
      <a href="/ar/newsletter/">النشرة الأسبوعية</a>
      <a href="/ar/resources/">مصادر مجانية</a>
      <a href="/ar/arabic-speaking-executive-coach-uae/">كوتش تنفيذي عربي</a>
      <a href="/ar/executive-coach-abu-dhabi/">كوتش تنفيذي في أبوظبي</a>
      <a href="/ar/executive-presence-coach-uae/">كوتش الحضور القيادي</a>
      <a href="/ar/executive-coach-saudi-arabia/">كوتش تنفيذي في السعودية</a>
      <a href="/ar/leadership-coach-new-directors-general-managers/">كوتشينج للمديرين الجدد</a>
      <a href="/ar/career-coach-hr-professionals/">كوتشينج مهني للموارد البشرية</a>
      <a href="/ar/ai-leadership-keynote-speaker/">متحدث عن الذكاء الاصطناعي</a>
      <a href="/ar/leadership-training-uae/">تدريب القيادات</a>
      <a href="/ar/hr-training-uae/">تدريب الموارد البشرية</a>
      <a href="/ar/arabic-speaking-corporate-trainer-uae/">مدرب عربي للشركات</a>
      <a href="/ar/leadership-training-saudi-arabia/">التدريب في السعودية</a>
      <a href="/ar/cultural-intelligence-training-uae/">تدريب الذكاء الثقافي</a>
      <a href="/ar/hr-self-check/">تقييم ذاتي</a>
      <a href="/exam-prep/ar/">تطبيق التحضير لاختبارات ICF</a>
      <a href="/ar/contact/">تواصل معي</a>
      <a href="/" hreflang="en" lang="en">English</a>
      <a class="li" href="https://www.linkedin.com/in/hishamelsaied/" target="_blank" rel="noopener" aria-label="LinkedIn"><svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3zM9 9h3.8v1.7h.1c.5-1 1.8-2 3.7-2 4 0 4.7 2.6 4.7 6V21h-4v-5.5c0-1.3 0-3-1.8-3s-2.1 1.4-2.1 2.9V21H9z"/></svg></a>
      <a class="li" href="https://www.youtube.com/@hishamelsaiedcoach" target="_blank" rel="noopener" aria-label="YouTube"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12 31 31 0 0 0 1 16.8a3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8zM9.7 15.2V8.8l5.8 3.2z"/></svg></a>
    </div>
  </div>
</footer>"""


OG = {"speaker-kit": "og-speaking.jpg", "training": "og-speaking.jpg", "tr-leadership": "og-speaking.jpg", "tr-hr": "og-speaking.jpg", "tr-arabic": "og-speaking.jpg", "tr-saudi": "og-speaking.jpg", "tr-cq": "og-speaking.jpg", "speaking": "og-speaking.jpg", "about": "og-about.jpg", "profile": "og-about.jpg", "media": "og-media.jpg", "organisations": "og-organisations.jpg"}


def og_img(page, ar=False):
    """Share image file under /img/: a title card for articles, else the page's photo."""
    if page["key"].startswith("art-"):
        slug = page["path"].strip("/").split("/")[-1]
        return f"og/{'ar-' if ar else ''}{slug}.jpg"
    if page["key"] == "newsletter":
        return "ar-og-newsletter.jpg" if ar else "og-newsletter.jpg"
    if page["key"].startswith("book-"):
        return f"og-{page['key']}.jpg"
    return OG.get(page["key"], "og-image.jpg")


def make_og_cards():
    from og_cards import make_card, card_title
    for ar, pages in ((False, PAGES), (True, PAGES_AR)):
        for page in pages:
            if not page["key"].startswith("art-"):
                continue
            out = os.path.join(ROOT, "img", og_img(page, ar))
            if card_title(out) != page["nav"]:
                make_card(page["nav"], out, ar=ar)


FONT_CSS = """@font-face{font-family:"Fraunces";font-style:normal;font-weight:400 600;font-display:swap;src:url(/assets/fonts/fraunces.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:"DM Sans";font-style:normal;font-weight:400 700;font-display:swap;src:url(/assets/fonts/dm-sans.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:"Noto Kufi Arabic";font-style:normal;font-weight:100 900;font-display:swap;src:url(/assets/fonts/noto-kufi-arabic.woff2) format("woff2");unicode-range:U+0600-06FF,U+0750-077F,U+0870-088E,U+0890-0891,U+0897-08E1,U+08E3-08FF,U+200C-200E,U+2010-2011,U+204F,U+2E41,U+FB50-FDFF,U+FE70-FE74,U+FE76-FEFC}
""" + "".join('@font-face{font-family:"IBM Plex Sans Arabic";font-style:normal;font-weight:%d;font-display:swap;src:url(/assets/fonts/plex-arabic-%d.woff2) format("woff2");unicode-range:U+0600-06FF,U+0750-077F,U+0870-088E,U+0890-0891,U+0897-08E1,U+08E3-08FF,U+200C-200E,U+2010-2011,U+204F,U+2E41,U+FB50-FDFF,U+FE70-FE74,U+FE76-FEFC}\n' % (w, w) for w in (400, 500, 600, 700))


def minify_css(css):
    # Note: collapses whitespace everywhere, including inside quoted strings; keep content: strings simple.
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};,>])\s*", r"\1", css)
    css = re.sub(r":\s+", ":", css)
    return css.replace(";}", "}").strip()


def head(page, ar=False):
    url = SITE + page["path"]
    ld = json.dumps(graph(page, ar), ensure_ascii=False, indent=1)
    if page["key"] == "404":
        alts = ""
    else:
        en_url = SITE + (counterpart(page, ar) if ar else page["path"])
        ar_url = SITE + (page["path"] if ar else counterpart(page, ar))
        alts = (f'<link rel="alternate" hreflang="en" href="{en_url}">\n'
                f'<link rel="alternate" hreflang="ar" href="{ar_url}">\n'
                f'<link rel="alternate" hreflang="x-default" href="{en_url}">\n')
    preload = ('<link rel="preload" href="/assets/fonts/plex-arabic-400.woff2" as="font" type="font/woff2" crossorigin>\n'
               '<link rel="preload" href="/assets/fonts/noto-kufi-arabic.woff2" as="font" type="font/woff2" crossorigin>\n') if ar else \
              ('<link rel="preload" href="/assets/fonts/dm-sans.woff2" as="font" type="font/woff2" crossorigin>\n'
               '<link rel="preload" href="/assets/fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>\n')
    return f"""<!DOCTYPE html>
<html lang="{'ar' if ar else 'en'}" dir="{'rtl' if ar else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{page["title"]}</title>
<meta name="description" content="{page["desc"]}">
<meta name="author" content="Hisham Elsaied">
<link rel="canonical" href="{url}">
{alts}
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:type" content="{'profile' if page['key'] in ('about', 'profile') else 'website'}">
<meta property="og:site_name" content="{'هشام السعيد' if ar else 'Hisham Elsaied'}">
<meta property="og:title" content="{page["title"]}">
<meta property="og:description" content="{page["desc"]}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/{og_img(page, ar)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{(("غلاف كتاب " + page["nav"] + "\u200e لهشام السعيد") if ar else ("Book cover: " + page["nav"] + " by Hisham Elsaied")) if page["key"].startswith("book-") else (page["nav"] + (' | هشام السعيد' if ar else ' | Hisham Elsaied')) if page["key"].startswith("art-") else ('غلاف نشرة ممكن أقفل الباب؟ لهشام السعيد' if ar else 'Cover of the newsletter Can I close the door? by Hisham Elsaied') if page["key"] == "newsletter" else ('هشام السعيد، كوتش تنفيذي ومتحدث في دبي' if ar else 'Hisham Elsaied, executive coach and speaker in Dubai')}">
<link rel="alternate" type="application/rss+xml" title="{'مقالات هشام السعيد' if ar else 'Hisham Elsaied: Insights'}" href="{SITE}{'/ar/feed.xml' if ar else '/feed.xml'}">
<meta property="og:locale" content="{'ar_AE' if ar else 'en_AE'}">
<meta property="og:locale:alternate" content="{'en_AE' if ar else 'ar_AE'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{page["title"]}">
<meta name="twitter:description" content="{page["desc"]}">
<meta name="twitter:image" content="{SITE}/img/{og_img(page, ar)}">
<meta name="geo.region" content="AE-DU">
<meta name="geo.placename" content="Dubai">
<meta name="theme-color" content="#0a1424">
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<script>if(location.protocol==="http:"&&location.hostname==="hishamelsaied.com")location.replace("https://"+location.host+location.pathname+location.search+location.hash)</script>
{preload}<link rel="stylesheet" href="/assets/site.css?v={UPDATED}">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
"""

# Old site (before Nov 2026) URLs, sent to their nearest new page
OLD_REDIRECTS = {
    "/blog": "/insights/", "/blog-guide-to-find-the-right-coach-60": "/insights/how-to-choose-an-executive-coach-uae/",
    "/blog-benefits-of-coaching-65": "/insights/coaching-mentoring-or-training/", "/blog-self-awareness-for-leaders-62": "/insights/first-time-general-manager-mistakes/",
    "/blog-self-confidence-64": "/coaching/", "/blog-transitions-through-coaching-66": "/insights/first-time-general-manager-mistakes/",
}
OLD_FILES = {"/about.php": "/about/", "/blog.php": "/insights/", "/contact.php": "/contact/", "/contactform2.php": "/contact/",
             "/gallery.php": "/media/", "/individual-solutions.php": "/coaching/", "/solutions.php": "/coaching/",
             "/solutions-for-teams.php": "/coaching-for-organisations/", "/platform-presence.php": "/speaking/",
             "/testimonials.php": "/", "/privacy-policy.php": "/", "/404.php": "/",
             "/guide-to-find-the-right-coach.pdf": "/insights/how-to-choose-an-executive-coach-uae/"}


# Topic groups for the "Keep reading" links at the end of each article (first listed = closest)
ART_TOPICS = {
    "transitions": ["art-transition-plan", "art-passed-over", "art-first-gm", "art-strategic", "art-peers", "art-delegation", "art-director-promo", "art-imposter", "art-presence", "art-boss"],
    "hr": ["art-hr-director", "art-hrbp", "art-succession", "art-first-90-days", "art-seat-table", "art-future-of-work", "art-ceo-ai", "art-ai-blame"],
    "coaching": ["art-choose-coach", "art-coaching-cost", "art-coaching-process", "art-icf", "art-evidence", "art-coaching-in-arabic", "art-coaching-mentoring", "art-numbers", "art-ai-coaching"],
    "assessment": ["art-hogan", "art-hipo", "art-succession", "art-presence", "art-feedback", "art-coaching-process"],
    "teams": ["art-psych-safety", "art-feedback", "art-multicultural", "art-boss", "art-presence"],
    "training": ["art-choose-trainer", "art-choose-speaker", "art-leadership-training", "art-training-impact", "art-coaching-mentoring", "art-multicultural", "art-feedback"],
    "ai": ["art-ai-blame", "art-choose-speaker", "art-ai-leaders", "art-ceo-ai", "art-ai-coaching", "art-future-of-work"],
}


def _blurbs(ar):
    f = os.path.join(SRC, "ar" if ar else "", "insights.html")
    out = {}
    for href, txt in re.findall(r'<a href="([^"]+)"><span class="x-tag">[^<]*</span><h3>.*?</h3><p>(.*?)</p></a>', open(f, encoding="utf-8").read()):
        out[href] = txt
    return out


def related_keys(key, body):
    picks = []
    for topic, keys in ART_TOPICS.items():
        if key in keys:
            picks += [k for k in keys if k != key]
    for keys in ART_TOPICS.values():
        picks += [k for k in keys if k != key]
    seen, out = set(), []
    pages = {p["key"]: p for p in PAGES}
    for k in picks:
        if k in seen or k not in pages:
            continue
        seen.add(k)
        if pages[k]["path"] in body:
            continue
        out.append(k)
        if len(out) == 3:
            break
    return out


def add_related(body, page, ar):
    pages = {p["key"]: p for p in (PAGES_AR if ar else PAGES)}
    blurbs = _blurbs(ar)
    keys = related_keys(page["key"], body.replace("/ar/insights/", "/insights/"))
    links = "".join(f'<a href="{pages[k]["path"]}"><b>{pages[k]["nav"]}</b><span>{blurbs.get(pages[k]["path"], "")}</span></a>' for k in keys)
    block = (f'        <div class="x-toolbox x-related"><span class="label">{"اقرأ أيضاً" if ar else "Keep reading"}</span>{links}</div>\n\n')
    block = book_box(page["key"], ar) + block
    marker = '        <p class="note">'
    i = body.rfind(marker)
    return body[:i] + block + body[i:] if i != -1 else body


def write_feeds():
    import html as _h
    from email.utils import format_datetime
    import datetime as _dt
    for ar, pages in ((False, PAGES), (True, PAGES_AR)):
        arts = [p for p in pages if p["key"].startswith("art-")]
        arts.sort(key=lambda p: (ART_DATES.get(p["key"], "2026-11-15"), p["key"]), reverse=True)
        items = []
        for p in arts:
            d = _dt.datetime.strptime(ART_DATES.get(p["key"], "2026-11-15"), "%Y-%m-%d").replace(hour=8, tzinfo=_dt.timezone.utc)
            items.append(f"<item><title>{_h.escape(p['nav'])}</title><link>{SITE}{p['path']}</link><guid isPermaLink=\"true\">{SITE}{p['path']}</guid>"
                         f"<description>{_h.escape(p['desc'])}</description><pubDate>{format_datetime(d)}</pubDate>"
                         f"<enclosure url=\"{SITE}/img/{og_img(p, ar)}\" type=\"image/jpeg\" length=\"{os.path.getsize(os.path.join(ROOT, 'img', og_img(p, ar)))}\"/></item>")
        home = SITE + ("/ar/insights/" if ar else "/insights/")
        feed = SITE + ("/ar/feed.xml" if ar else "/feed.xml")
        title = "مقالات هشام السعيد" if ar else "Hisham Elsaied: Insights"
        desc = "مقالات عن القيادة والكوتشينج والموارد البشرية في الخليج، بقلم هشام السعيد." if ar else "Articles on leadership, coaching and HR in the Gulf by Hisham Elsaied, executive coach in Dubai."
        xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
               f"<title>{title}</title><link>{home}</link><description>{desc}</description><language>{'ar' if ar else 'en'}</language><lastBuildDate>{format_datetime(_dt.datetime.now(_dt.timezone.utc))}</lastBuildDate>"
               f'<atom:link href="{feed}" rel="self" type="application/rss+xml"/>' + "".join(items) + "</channel></rss>\n")
        os.makedirs(os.path.join(ROOT, "ar"), exist_ok=True)
        open(os.path.join(ROOT, "ar" if ar else "", "feed.xml"), "w", encoding="utf-8").write(xml)


# Countries stated in the FirstSit offer data that Google reads (delivery and refunds)
EXAM_COUNTRIES = ["AE", "SA", "QA", "KW", "BH", "OM", "EG", "JO", "US", "CA"]


def exam_offers():
    """FirstSit pages are built elsewhere and copied in, so add Google's delivery and refund fields here.

    Matches the terms page: online access, no delivery charge, all sales final.
    Never add aggregateRating or review unless real buyers' reviews are shown on the page.
    """
    days = lambda: {"@type": "QuantitativeValue", "minValue": 0, "maxValue": 0, "unitCode": "DAY"}
    for d in ("acc", "acc/ar", "pcc", "pcc/ar"):
        f = os.path.join(ROOT, "exam-prep", d, "index.html")
        t = open(f, encoding="utf-8").read()

        def add(m):
            j = json.loads(m.group(2))
            if j.get("@type") != "Product":
                return m.group(0)
            o = j["offers"]
            o["shippingDetails"] = {
                "@type": "OfferShippingDetails",
                "shippingRate": {"@type": "MonetaryAmount", "value": 0, "currency": o["priceCurrency"]},
                "shippingDestination": [{"@type": "DefinedRegion", "addressCountry": c} for c in EXAM_COUNTRIES],
                "deliveryTime": {"@type": "ShippingDeliveryTime", "handlingTime": days(), "transitTime": days()}}
            o["hasMerchantReturnPolicy"] = {
                "@type": "MerchantReturnPolicy",
                "applicableCountry": EXAM_COUNTRIES,
                "returnPolicyCategory": "https://schema.org/MerchantReturnNotPermitted"}
            return m.group(1) + json.dumps(j, ensure_ascii=False) + m.group(3)
        n = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', add, t, flags=re.S)
        if n != t:
            open(f, "w", encoding="utf-8").write(n)


# Real tester comments for the main FirstSit page. Only what the person actually wrote, with their permission.
# No stars and no Google review data until the person has given the rating themselves.
EXAM_COMMENTS = [
    {"en": ("\u201cI have completed the test\u2026 It is a good practice and [I] like the interface.\u201d", "Sarah Makari", "Early tester, free practice exam"),
     "ar": ("«أكملت الاختبار… إنه تدريب جيد، وأعجبتني الواجهة».", "سارة مكاري", "من أوائل المجرّبين، الاختبار التجريبي المجاني (نص التعليق مترجم من الإنجليزية)")},
    {"en": ("\u201cThe site is amazing, I have been exploring it for hours.\u201d", "Mahmoud Raheel", "Early tester, FirstSit ACC"),
     "ar": ("«الموقع رائع، وأنا أستكشفه منذ ساعات».", "محمود رحيل", "من أوائل المجرّبين، FirstSit ACC (نص التعليق مترجم من الإنجليزية)")},
]


def exam_comments():
    """Put the comments before the last section of /exam-prep/ and /exam-prep/ar/ (safe to run again)."""
    for lang, d, title in (("en", "", "From people who tried it"), ("ar", "ar", "آراء من جرّبوه")):
        f = os.path.join(ROOT, "exam-prep", d, "index.html")
        t = open(f, encoding="utf-8").read()
        n = re.sub(r"<!--tried-->.*?<!--/tried-->", "", t, flags=re.S)
        figs = "".join(
            '<figure style="margin:26px 0 0;max-width:680px;padding-inline-start:22px;border-inline-start:3px solid var(--gold)">'
            f'<blockquote style="margin:0;font-family:var(--display);font-size:clamp(21px,4.8vw,28px);line-height:1.45">{q}</blockquote>'
            f'<figcaption style="margin-top:16px;color:var(--mute)"><b style="color:var(--ink)">{who}</b><br>{how}</figcaption></figure>'
            for q, who, how in (c[lang] for c in EXAM_COMMENTS))
        sec = f'<!--tried--><section class="s soft" id="tried"><div class="wrap" style="display:block"><h2>{title}</h2>{figs}</div></section><!--/tried-->'
        i = n.rindex("<section")
        n = n[:i] + sec + n[i:]
        if n != t:
            open(f, "w", encoding="utf-8").write(n)


def build():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    make_og_cards()
    write_feeds()
    css = open(os.path.join(SRC, "site.css"), encoding="utf-8").read()
    css = re.sub(r"\.page \{[^}]*\}\n\.page\.active \{[^}]*\}\n", "", css)
    css += "\n.foot-note { margin-top: 10px; max-width: 46ch; font-size: 0.92rem; color: var(--mist); }\n"
    css += open(os.path.join(SRC, "rtl.css"), encoding="utf-8").read()
    open(os.path.join(ROOT, "assets", "site.css"), "w", encoding="utf-8").write(FONT_CSS + minify_css(css))
    shutil.copy(os.path.join(SRC, "site.js"), os.path.join(ROOT, "assets", "site.js"))
    shutil.copy(os.path.join(SRC, "selfcheck.js"), os.path.join(ROOT, "assets", "selfcheck.js"))
    shutil.copy(os.path.join(SRC, "resources.js"), os.path.join(ROOT, "assets", "resources.js"))
    for f in ("shop-download.js", "shop-library.js"): shutil.copy(os.path.join(SRC, f), os.path.join(ROOT, "assets", f))
    for ar, pages in ((False, PAGES), (True, PAGES_AR)):
        for page in pages:
            src = os.path.join(SRC, "ar" if ar else "", page["key"] + ".html")
            body = open(src, encoding="utf-8").read().replace("__V__", UPDATED)
            if page["key"] in LOC_FAQ:
                body = body.replace("__FAQ__", faq_html(page["key"], ar))
            if page["key"] in ART_FAQ:
                import html as _h2
                body = body.replace("__AFAQ__", "\n".join(f'        <details{" open" if i == 0 else ""}><summary>{_h2.escape(q)}</summary><p>{_h2.escape(a)}</p></details>' for i, (q, a) in enumerate(ART_FAQ[page["key"]]["ar" if ar else "en"])))
            if page["key"].startswith("art-"):
                body = add_related(body, page, ar)
            if page["key"].startswith("book-"):
                _bk = next(x for x in BOOK_PAGES if "book-" + x["slug"] == page["key"])
                _bl, _pp = _blurbs(ar), {p["key"]: p for p in pages}
                body = body.replace("__BOOKARTS__", f'<div class="x-toolbox"><span class="label">{"مقالات مجانية في الموضوع" if ar else "Free articles on this"}</span>' + "".join(f'<a href="{_pp[k]["path"]}"><b>{_pp[k]["nav"]}</b><span>{_bl.get(_pp[k]["path"], "")}</span></a>' for k in _bk["rel"][:3]) + "</div>")
            html = head(page, ar) + header(page, ar) + "\n\n<main>\n" + body.rstrip() + "\n</main>\n\n" + (FOOTER_AR if ar else FOOTER) + \
                f'\n\n<script src="/assets/site.js?v={UPDATED}" defer></script>{BEACON}\n</body>\n</html>\n'
            out = os.path.join(ROOT, page["path"].strip("/"), "index.html")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, "w", encoding="utf-8").write(html)
    # 404
    nf = {"key": "404", "path": "/404.html", "nav": None, "title": "Page not found | Hisham Elsaied",
          "desc": "This page doesn't exist. Go to the home page of Hisham Elsaied, executive coach in Dubai."}
    body = """  <section class="dark hero" style="padding-bottom:120px">
    <div class="wrap stack-lg">
      <div class="stack">
        <span class="label">Page not found</span>
        <h1>That page doesn't exist.</h1>
        <p class="lead">It may have moved when the site was updated.</p>
      </div>
      <div class="hero-actions"><a class="btn" href="/">Go to the home page</a><a class="btn line" href="/contact/">Contact</a></div>
    </div>
  </section>"""
    body += "\n<script>(function(){var m=" + json.dumps(OLD_FILES) + ";var p=location.pathname.replace(/\\/$/,'');if(m[p])location.replace(m[p]);})()</script>"
    html = head(nf).replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">') \
        + header(nf) + "\n\n<main>\n" + body + "\n</main>\n\n" + FOOTER + \
        f'\n\n<script src="/assets/site.js?v={UPDATED}" defer></script>{BEACON}\n</body>\n</html>\n'
    open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(html)
    # Redirect stubs for the old site's extensionless URLs
    # .php pages too: a folder named e.g. about.php answers 200 with a canonical, so search engines pass the old page on instead of dropping it as a 404
    for old_path, target in list(OLD_REDIRECTS.items()) + [(k, v) for k, v in OLD_FILES.items() if k.endswith(('.php', '.pdf'))]:
        d = os.path.join(ROOT, old_path.strip("/")); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(
            f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title>'
            f'<link rel="canonical" href="{SITE}{target}"><meta http-equiv="refresh" content="0; url={target}">'
            f'<script>location.replace("{target}")</script></head><body><a href="{target}">This page has moved.</a></body></html>\n')
    # Thank-you pages after paying for a single session (noindex, not in the sitemap)
    ty = {
        False: {"key": "session-booked", "path": "/session-booked/", "nav": None, "title": "Payment received | Hisham Elsaied",
                "desc": "Thank you for booking a single coaching session with Hisham Elsaied.",
                "body": """  <section class="dark hero" style="padding-bottom:110px">
    <div class="wrap stack-lg" style="max-width:860px">
      <div class="stack">
        <span class="label">Payment received</span>
        <h1>Thank you. Your payment is received.</h1>
        <p class="lead">Now choose a time for your session.</p>
      </div>
      <ol class="ty-steps">
        <li><b>Pick your time.</b> Choose a start time that works for you. I'll keep the full hour for you.<div style="margin-top:16px"><a class="btn" href="CAL" target="_blank" rel="noopener">Choose your time</a></div></li>
        <li><b>Check your email.</b> Your receipt is on its way from Stripe. The calendar invite follows once you've picked a time.</li>
        <li><b>Before we meet.</b> Think about the one issue you most want to work on. If there's background I should read first, reply to the calendar invite and tell me.</li>
      </ol>
      <p style="color:var(--mist)">Can't find a time that works? Email <a href="mailto:hisham@hishamelsaied.com">hisham@hishamelsaied.com</a> and I'll sort it out. &nbsp;·&nbsp; <a href="/ar/session-booked/" lang="ar" style="color:var(--gold)">العربية</a></p>
    </div>
  </section>"""},
        True: {"key": "session-booked", "path": "/ar/session-booked/", "nav": None, "title": "تم استلام الدفع | هشام السعيد",
               "desc": "شكراً لحجز جلسة كوتشينج واحدة مع هشام السعيد.",
               "body": """  <section class="dark hero" style="padding-bottom:110px">
    <div class="wrap stack-lg" style="max-width:860px">
      <div class="stack">
        <span class="label">تم استلام الدفع</span>
        <h1>شكراً لك. تم استلام الدفع.</h1>
        <p class="lead">الآن اختر وقتاً لجلستك.</p>
      </div>
      <ol class="ty-steps">
        <li><b>اختر وقتك.</b> اختر وقت البدء الذي يناسبك، وسأحجز لك الساعة كاملة.<div style="margin-top:16px"><a class="btn" href="CAL" target="_blank" rel="noopener">اختر وقتك</a></div></li>
        <li><b>راجع بريدك الإلكتروني.</b> يصلك الإيصال من Stripe، ثم دعوة التقويم بعد أن تختار الوقت.</li>
        <li><b>قبل أن نلتقي.</b> فكّر في الموضوع الأهم الذي تريد العمل عليه. وإن كانت هناك خلفية يجب أن أطّلع عليها، ردّ على دعوة التقويم وأخبرني.</li>
      </ol>
      <p style="color:var(--mist)">لم تجد وقتاً مناسباً؟ راسلني على <a href="mailto:hisham@hishamelsaied.com">hisham@hishamelsaied.com</a> وسأرتّب الأمر. &nbsp;·&nbsp; <a href="/session-booked/" lang="en" style="color:var(--gold)">English</a></p>
    </div>
  </section>"""}}
    for ar, tp in ty.items():
        html = head(tp, ar).replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">') \
            + header(tp, ar) + "\n\n<main>\n" + tp["body"].replace("CAL", "https://app.cronofy.com/add_to_calendar/scheduling/ZOT6eIZc") + "\n</main>\n\n" + (FOOTER_AR if ar else FOOTER) + \
            f'\n\n<script src="/assets/site.js?v={UPDATED}" defer></script>{BEACON}\n</body>\n</html>\n'
        out = os.path.join(ROOT, tp["path"].strip("/"), "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w", encoding="utf-8").write(html)
    # Ebook download page after paying (noindex, not in the sitemap). The files in /shop/files/ are encrypted; the key comes in the link Stripe sends buyers to.
    dl = {
        False: {"key": "shop-download", "path": "/shop/download/", "nav": None, "title": "Your ebook | Hisham Elsaied", "desc": "Download The Moving Line by Hisham Elsaied.",
                "t": ["Your order", "Thank you. Here's your book.", "The Moving Line, in two formats. Take both if you like.", "Download PDF", "Best on a computer or tablet, 21 MB", "Download EPUB", "Best on a phone, in Apple Books or Google Play Books, 9 MB",
                      "Copy my download link", "Save this link if you want to download again on another device. It's for you only, so please don't share it.", "Nothing downloading? If you opened this page inside an app such as LinkedIn or Gmail, copy the link and open it in Safari or Chrome.", "Any problem, email", "This page needs the full link you got after paying.",
                      {"busy": "Preparing your file…", "done": "Done. Check your downloads.", "fail": "That didn't work. Check your connection and try again.", "nokey": "This link is incomplete. Use the full link you got after paying, or email me and I'll sort it out.", "copied": "Link copied"}]},
        True: {"key": "shop-download", "path": "/ar/shop/download/", "nav": None, "title": "كتابك الإلكتروني | هشام السعيد", "desc": "تحميل كتاب The Moving Line لهشام السعيد.",
               "t": ["طلبك", "شكراً لك. هذا كتابك.", "كتاب <bdi>The Moving Line</bdi> بصيغتين. حمّل الاثنتين إن أردت.", "تحميل <bdi>PDF</bdi>", "الأنسب للحاسوب والجهاز اللوحي، ٢١ ميغابايت", "تحميل <bdi>EPUB</bdi>", "الأنسب للهاتف في <bdi>Apple Books</bdi> أو <bdi>Google Play Books</bdi>، ٩ ميغابايت",
                     "انسخ رابط التحميل", "احتفظ بهذا الرابط إن أردت التحميل مرة أخرى على جهاز آخر. الرابط لك وحدك، فأرجو ألا تشاركه.", "لم يبدأ التحميل؟ إذا فتحت الصفحة داخل تطبيق مثل <bdi>LinkedIn</bdi> أو <bdi>Gmail</bdi>، انسخ الرابط وافتحه في <bdi>Safari</bdi> أو <bdi>Chrome</bdi>.", "لأي مشكلة راسلني على", "",
                     {"busy": "جارٍ تجهيز الملف…", "done": "تم. راجع مجلد التنزيلات.", "fail": "لم ينجح التحميل. تحقق من الاتصال وحاول مرة أخرى.", "nokey": "الرابط غير مكتمل. استخدم الرابط الكامل الذي وصلك بعد الدفع، أو راسلني وسأرتّب الأمر.", "copied": "تم نسخ الرابط"}]}}
    for ar, tp in dl.items():
        t = tp["t"]
        body = f"""  <section class="dark hero" style="padding-bottom:110px">
    <div class="wrap stack-lg" style="max-width:860px">
      <div class="stack">
        <span class="label">{t[0]}</span>
        <h1>{t[1]}</h1>
        <p class="lead">{t[2]}</p>
      </div>
      <div class="dl-acts">
        <div><button class="btn" type="button" data-f="pdf">{t[3]}</button><small>{t[4]}</small></div>
        <div><button class="btn line" type="button" data-f="epub">{t[5]}</button><small>{t[6]}</small></div>
      </div>
      <p id="dl-msg" role="status" aria-live="polite" style="color:var(--gold);min-height:1.7em"></p>
      <div class="stack"><p>{t[8]}</p><div><button class="btn line" type="button" id="dl-copy">{t[7]}</button></div>
      <p>{t[9]}</p><p>{t[10]} <a href="mailto:hisham@hishamelsaied.com" dir="ltr">hisham@hishamelsaied.com</a> &nbsp;·&nbsp; <a id="dl-lang" href="{'/shop/download/' if ar else '/ar/shop/download/'}" lang="{'en' if ar else 'ar'}" style="color:var(--gold)">{'English' if ar else 'العربية'}</a></p></div>
    </div>
  </section>
  <script>window.DL = {json.dumps(t[12], ensure_ascii=False)};</script>
  <script src="/assets/shop-download.js?v={UPDATED}" defer></script>"""
        html = head(tp, ar).replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex"><meta name="referrer" content="no-referrer">') \
            + header(tp, ar) + "\n\n<main>\n" + body + "\n</main>\n\n" + (FOOTER_AR if ar else FOOTER) + \
            f'\n\n<script src="/assets/site.js?v={UPDATED}" defer></script>\n</body>\n</html>\n'
        out = os.path.join(ROOT, tp["path"].strip("/"), "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w", encoding="utf-8").write(html)
    # The buyer's library for the ebooks and audiobooks (noindex, not in the sitemap). Files in /shop/files/ are encrypted; the key comes in the link after paying.
    lib = {
        False: {"key": "shop-library", "path": "/shop/library/", "nav": None, "title": "Your books | Hisham Elsaied", "desc": "Read and listen to the books you bought from Hisham Elsaied.",
                "h": ["Your order", "Thank you for your order.", "Download your books to keep. Audiobooks also play right here.", "Copy my link", "Save this link so you can come back on any device. It's for you only, so please don't share it.", "Nothing downloading? If you opened this page inside an app such as LinkedIn or Gmail, copy the link and open it in Safari or Chrome.", "Any problem, email"],
                "t": {"pdf": "Download PDF", "pdfn": "Best on a computer or tablet,", "epub": "Download EPUB", "epubn": "Best on a phone, in Apple Books or Google Play Books,", "mp3": "Download audiobook", "mp3n": "One MP3 with chapters,", "mb": "% MB", "listen": "Listen here", "resume": "Carry on listening", "chapters": "Chapters", "load": "Loading…", "part": "Preparing part % of %…", "opening": "Opening your books…",
                      "busy": "Preparing your file…", "done": "Done. Check your downloads.", "fail": "That didn't work. Check your connection and try again.", "failopen": "Your books didn't load. Check your connection and refresh the page, or email me.", "nokey": "This link is incomplete. Use the full link you got after paying, or email me and I'll sort it out.", "copied": "Link copied"}},
        True: {"key": "shop-library", "path": "/ar/shop/library/", "nav": None, "title": "كتبك | هشام السعيد", "desc": "اقرأ واستمع إلى الكتب التي اشتريتها من هشام السعيد.",
               "h": ["طلبك", "شكراً لطلبك.", "حمّل كتبك لتحتفظ بها. ويمكنك أيضاً تشغيل الكتب الصوتية هنا.", "انسخ الرابط", "احتفظ بهذا الرابط لتعود إليه من أي جهاز. الرابط لك وحدك، فأرجو ألا تشاركه.", "لم يبدأ التحميل؟ إذا فتحت الصفحة داخل تطبيق مثل <bdi>LinkedIn</bdi> أو <bdi>Gmail</bdi>، انسخ الرابط وافتحه في <bdi>Safari</bdi> أو <bdi>Chrome</bdi>.", "لأي مشكلة راسلني على"],
               "t": {"pdf": "تحميل PDF", "pdfn": "الأنسب للحاسوب والجهاز اللوحي،", "epub": "تحميل EPUB", "epubn": "الأنسب للهاتف في Apple Books أو Google Play Books،", "mp3": "تحميل الكتاب الصوتي", "mp3n": "ملف MP3 واحد مقسّم إلى فصول،", "mb": "% ميغابايت", "listen": "استمع هنا", "resume": "أكمل الاستماع", "chapters": "الفصول", "load": "جارٍ التحميل…", "part": "جارٍ تجهيز الجزء % من %…", "opening": "جارٍ فتح كتبك…",
                     "busy": "جارٍ تجهيز الملف…", "done": "تم. راجع مجلد التنزيلات.", "fail": "لم ينجح ذلك. تحقق من الاتصال وحاول مرة أخرى.", "failopen": "لم تُفتح كتبك. تحقق من الاتصال وأعد تحميل الصفحة، أو راسلني.", "nokey": "الرابط غير مكتمل. استخدم الرابط الكامل الذي وصلك بعد الدفع، أو راسلني وسأرتّب الأمر.", "copied": "تم نسخ الرابط"}}}
    for ar, tp in lib.items():
        h = tp["h"]
        num = '(n)=>String(n).replace(/[0-9]/g,(d)=>"٠١٢٣٤٥٦٧٨٩"[d])' if ar else "String"
        body = f"""  <section class="dark hero" style="padding-bottom:110px">
    <div class="wrap stack-lg" style="max-width:980px">
      <div class="stack">
        <span class="label">{h[0]}</span>
        <h1>{h[1]}</h1>
        <p class="lead">{h[2]}</p>
      </div>
      <p id="dl-msg" role="status" aria-live="polite" style="color:var(--gold);min-height:1.7em"></p>
      <div id="lib"></div>
      <div class="stack"><p>{h[4]}</p><div><button class="btn line" type="button" id="dl-copy">{h[3]}</button></div>
      <p>{h[5]}</p><p>{h[6]} <a href="mailto:hisham@hishamelsaied.com" dir="ltr">hisham@hishamelsaied.com</a> &nbsp;·&nbsp; <a href="{'/shop/library/' if ar else '/ar/shop/library/'}" lang="{'en' if ar else 'ar'}" style="color:var(--gold)">{'English' if ar else 'العربية'}</a></p></div>
    </div>
  </section>
  <script>window.LIB = {json.dumps(tp["t"], ensure_ascii=False)}; window.LIB.num = {num};</script>
  <script src="/assets/shop-library.js?v={UPDATED}" defer></script>"""
        html = head(tp, ar).replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex"><meta name="referrer" content="no-referrer">') \
            + header(tp, ar) + "\n\n<main>\n" + body + "\n</main>\n\n" + (FOOTER_AR if ar else FOOTER) + \
            f'\n\n<script src="/assets/site.js?v={UPDATED}" defer></script>\n</body>\n</html>\n'
        out = os.path.join(ROOT, tp["path"].strip("/"), "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w", encoding="utf-8").write(html)
    # sitemap + robots
    import datetime
    def lastmod(key, ar):
        return gitdate(key, ar)
    def images(key, ar):
        f = os.path.join(SRC, "ar" if ar else "", key + ".html")
        if not os.path.exists(f): return ""
        srcs = []
        for m in re.findall(r'<img src="(/img/[^"]+\.jpg)"', open(f, encoding="utf-8").read()):
            if m not in srcs: srcs.append(m)
        return "".join(f"<image:image><image:loc>{SITE}{m}</image:loc></image:image>" for m in srcs[:12])
    rows = []
    for p in PAGES:
        par = next(x for x in PAGES_AR if x["key"] == p["key"])
        for loc, pri, isar in ((p["path"], "1.0" if p["key"] == "home" else "0.8", False), (par["path"], "0.9" if p["key"] == "home" else "0.7", True)):
            rows.append(
                f"  <url><loc>{SITE}{loc}</loc><lastmod>{lastmod(p['key'], isar)}</lastmod><priority>{pri}</priority>"
                f'<xhtml:link rel="alternate" hreflang="en" href="{SITE}{p["path"]}"/>'
                f'<xhtml:link rel="alternate" hreflang="ar" href="{SITE}{par["path"]}"/>'
                f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{p["path"]}"/>{images(p["key"], isar)}</url>')
    # FirstSit exam prep is built separately and copied into /exam-prep/
    exam_offers()
    exam_comments()
    from exam_pages import build_exam_pages, CHECKED
    for en, ar in build_exam_pages(ROOT):
        for loc in (en, ar):
            rows.append(
                f"  <url><loc>{SITE}{loc}</loc><lastmod>{CHECKED}</lastmod><priority>0.8</priority>"
                f'<xhtml:link rel="alternate" hreflang="en" href="{SITE}{en}"/>'
                f'<xhtml:link rel="alternate" hreflang="ar" href="{SITE}{ar}"/>'
                f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{en}"/></url>')
    for p in ("/exam-prep/", "/exam-prep/acc/", "/exam-prep/pcc/"):
        for loc, pri in ((p, "0.8"), (p + "ar/", "0.7")):
            rows.append(
                f"  <url><loc>{SITE}{loc}</loc><lastmod>{CHECKED}</lastmod><priority>{pri}</priority>"
                f'<xhtml:link rel="alternate" hreflang="en" href="{SITE}{p}"/>'
                f'<xhtml:link rel="alternate" hreflang="ar" href="{SITE}{p}ar/"/>'
                f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{p}"/></url>')
    for lv in ("acc", "pcc"):
        for u in ("free-practice-exam", "sample-questions", "exam-guide"):
          en, ar = f"/exam-prep/{lv}/{u}/", f"/exam-prep/{lv}/ar/{u}/"
          for loc in (en, ar):
            rows.append(
                f"  <url><loc>{SITE}{loc}</loc><lastmod>{CHECKED}</lastmod><priority>0.8</priority>"
                f'<xhtml:link rel="alternate" hreflang="en" href="{SITE}{en}"/>'
                f'<xhtml:link rel="alternate" hreflang="ar" href="{SITE}{ar}"/>'
                f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{en}"/></url>')
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
        + "\n".join(rows) + "\n</urlset>\n")
    open(os.path.join(ROOT, "robots.txt"), "w").write("".join(f"User-agent: {b}\nDisallow: /library/\nAllow: /\n\n" for b in ["*", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "PerplexityBot", "Google-Extended", "Bingbot", "Applebot-Extended", "CCBot"]) + f"Sitemap: {SITE}/sitemap.xml\n")
    print("built", [p["path"] for p in PAGES + PAGES_AR] + ["/404.html", "/sitemap.xml", "/robots.txt"])


if __name__ == "__main__":
    build()
