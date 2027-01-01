# -*- coding: utf-8 -*-
"""Makes the free Arabic PDF of ten ACC sample questions from the live sample-questions page.
Run by hand when those questions change: python3 exam_pdf.py (needs Chrome, playwright and pypdf)."""
import asyncio, os, re
ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "exam-prep/acc/ar/sample-questions/index.html")
OUT = os.path.join(ROOT, "exam-prep/assets/icf-acc-sample-questions-arabic.pdf")
SITE = "https://hishamelsaied.com/exam-prep/acc/ar/"
AR = "٠١٢٣٤٥٦٧٨٩"
num = lambda n: "".join(AR[int(c)] for c in str(n))
t = open(SRC, encoding="utf-8").read()
logo = re.search(r'<svg class="wm".*?</svg>', t, re.S).group(0)
qs, ans = [], []
for i, a in enumerate(re.findall(r'<article class="sq">(.*?)</article>', t, re.S), 1):
    h = re.search(r"<h3>(.*?)</h3>", a, re.S).group(1)
    opts = re.search(r"</h3>(<ol>.*?</ol>)", a, re.S).group(1)
    key = re.search(r"</summary><p>(.*?)</p>(<ol>.*?</ol>)", a, re.S)
    letter = re.search(r"الإجابة: (.)", key.group(1)).group(1)
    why = key.group(2).replace(f"<li><b>{letter}</b>", f'<li class="ok"><b>{letter}</b>')
    qs.append(f'<article><h3><i>{num(i)}</i><span>{h}</span></h3>{opts}</article>')
    ans.append(f'<article><h3><i>{num(i)}</i><span>{key.group(1)}</span></h3>{why}</article>')
assert len(qs) == 10
F = "file://" + os.path.join(ROOT, "exam-prep/assets/fonts/")
face = "".join(f'@font-face{{font-family:Plex;font-weight:{w};src:url({F}plex-arabic-{w}.woff2)}}' for w in (400, 500, 600, 700))
face += f'@font-face{{font-family:Kufi;font-weight:100 900;src:url({F}noto-kufi-arabic.woff2)}}@font-face{{font-family:DM;font-weight:400 700;src:url({F}dm-sans.woff2)}}'
html = f'''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>١٠ أسئلة تجريبية لاختبار ICF ACC مع الإجابات</title><style>{face}
@page{{size:A4;margin:16mm 18mm 16mm}}@page :first{{margin:0}}*{{box-sizing:border-box;margin:0}}
body{{font:400 12.5pt/1.65 Plex,DM,sans-serif;color:#17202c;-webkit-print-color-adjust:exact}}h1,h2{{font-family:Kufi,DM,sans-serif;line-height:1.5}}a{{color:inherit}}
.cv{{height:297mm;background:#0a1424;color:#fff;padding:26mm 22mm;display:flex;flex-direction:column}}.cv svg{{height:30px;width:auto;align-self:flex-start}}
.cv h1{{font-size:33pt;font-weight:600;margin:auto 0 8mm}}.cv p{{font-size:16pt;color:#c7d0dc;max-width:150mm}}.cv .by{{margin-top:auto;color:#fff;font-size:13.5pt}}.cv .bar{{width:26mm;height:3px;background:#c9ae82;margin:10mm 0}}
h2{{font-size:21pt;font-weight:600;margin:0 0 7mm;break-after:avoid}}.ans{{break-before:page}}.pn{{color:#566170;margin:-4mm 0 8mm}}
article{{break-inside:avoid;padding:0 0 6mm;margin:0 0 6mm;border-bottom:1px solid #ddd3c0}}article:last-of-type{{border:0}}
h3{{display:grid;grid-template-columns:11mm 1fr;font-size:12.5pt;font-weight:600;line-height:1.6}}h3 i{{font-style:normal;color:#7a5f36;font-size:17pt;line-height:1.35}}
ol{{list-style:none;padding:0;margin:4mm 11mm 0 0;display:grid;gap:1.8mm}}li{{display:grid;grid-template-columns:8mm 1fr}}li b{{color:#7a5f36}}li.ok{{background:#f5f0e6;padding:2mm 3mm;margin:0 -3mm;border-radius:3px}}
.end{{break-inside:avoid;background:#0a1424;color:#fff;padding:10mm;border-radius:4px;margin-top:6mm}}.end h2{{margin-bottom:3mm;font-size:19pt}}.end a{{display:inline-block;background:#c9ae82;color:#0a1424;font-weight:600;padding:3mm 7mm;border-radius:3px;text-decoration:none;margin:5mm 0 2mm}}.end p{{color:#c7d0dc}}.end bdi{{font-size:11pt}}
.fine{{font-size:10.5pt;color:#566170;margin-top:7mm;line-height:1.65}}</style></head><body>
<section class="cv">{logo}<h1>١٠ أسئلة تجريبية<br>لاختبار ICF ACC<br>مع الإجابات والأسباب</h1><p>أجب عن الأسئلة أولاً، ثم راجع الإجابات في النصف الثاني. أمامك نحو ٧٨ ثانية لكل سؤال، كما في الاختبار الحقيقي.</p><div class="bar"></div><p class="by">إعداد هشام السعيد<br>كوتش محترف معتمد (PCC) من ICF</p></section>
<section><h2>الأسئلة</h2>{"".join(qs)}</section>
<section class="ans"><h2>الإجابات والأسباب</h2>{"".join(ans)}
<div class="end"><h2>اختبر نفسك بالوقت</h2><p>اختبار ACC تجريبي مجاني: ٢٠ سؤالاً في ٢٦ دقيقة، وترى بعده الموضوعات التي تخسر فيها الدرجات. يتطلب إدخال بريدك الإلكتروني.</p><a href="{SITE}free-practice-exam/">ابدأ الاختبار المجاني</a><p><bdi dir="ltr">hishamelsaied.com/exam-prep/acc/ar/free-practice-exam</bdi></p></div>
<p class="fine">FirstSit تدريب مستقل وغير تابع للاتحاد الدولي للكوتشينج (ICF)، ولا يحظى باعتماده أو موافقته. الأسئلة تدريبية أصلية وليست من الاختبار الحقيقي، واستخدامها لا يضمن النجاح. كُتبت وفق الكفاءات الجوهرية لعام ٢٠١٩ ومدونة الأخلاقيات لعام ٢٠٢٠. يمكنك مشاركة هذا الملف كما هو. © هشام السعيد ٢٠٢٧</p></section></body></html>'''
TMP = "/tmp/exam_pdf.html"
open(TMP, "w", encoding="utf-8").write(html)
async def go():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        try: b = await p.chromium.launch()
        except Exception: b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        g = await b.new_page(); await g.goto("file://" + TMP); await g.wait_for_timeout(800)
        await g.pdf(path=OUT, prefer_css_page_size=True, print_background=True, tagged=True, outline=False); await b.close()
asyncio.run(go())
from pypdf import PdfReader, PdfWriter
w = PdfWriter(clone_from=PdfReader(OUT))
w.metadata = None
w.add_metadata({"/Author": "Hisham Elsaied", "/Title": "١٠ أسئلة تجريبية لاختبار ICF ACC مع الإجابات", "/Creator": "Hisham Elsaied", "/Producer": "FirstSit"})
w.write(OUT)
print(len(PdfReader(OUT).pages), "pages", os.path.getsize(OUT))
