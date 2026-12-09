"""Share images (1200x630) for each article, in the style of img/og-image.jpg.

make_card(title, out_path, ar=False) writes a JPEG. build.py calls it for any
article whose card is missing or whose title changed (the title is stored in
the file's JPEG comment).
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
NIGHT = (10, 20, 36)
GOLD = (201, 174, 130)
IVORY = (245, 240, 230)
MIST = (170, 182, 198)
W, H = 1200, 630
PHOTO_W = 436


def _font(name, size):
    if name.startswith("IBMPlex"):
        return ImageFont.truetype(os.path.join(ROOT, "og_fonts", name), size)
    return ImageFont.truetype(os.path.join(ROOT, "assets", "fonts", name), size)


def _wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def _photo():
    src = Image.open(os.path.join(ROOT, "img", "og-image.jpg")).convert("RGB")
    return src.crop((W - PHOTO_W, 0, W, H))


def make_card(title, out_path, ar=False):
    im = Image.new("RGB", (W, H), NIGHT)
    d = ImageDraw.Draw(im)
    photo = _photo()
    text_w = W - PHOTO_W - 140
    if ar:
        im.paste(photo, (0, 0))
        d.rectangle((PHOTO_W, 0, PHOTO_W + 4, H), fill=GOLD)
        right = W - 70
        kw = {"direction": "rtl", "language": "ar"}
        label_f = _font("IBMPlexSansArabic-SemiBold.ttf", 26)
        foot_f = _font("IBMPlexSansArabic-Medium.ttf", 26)
        title_name = "IBMPlexSansArabic-Bold.ttf"
    else:
        im.paste(photo, (W - PHOTO_W, 0))
        d.rectangle((W - PHOTO_W - 4, 0, W - PHOTO_W, H), fill=GOLD)
        left = 70
        kw = {}
        label_f = _font("dm-sans.woff2", 24)
        foot_f = _font("dm-sans.woff2", 26)
        title_name = "fraunces.woff2"

    # title: largest size that fits in four lines
    for size in (64, 58, 52, 47, 42, 38):
        tf = _font(title_name, size)
        lines = _wrap(d, title, tf, text_w) if not ar else _wrap_ar(d, title, tf, text_w, kw)
        if len(lines) <= 4:
            break
    line_h = int(size * (1.45 if ar else 1.18))

    label = "مقالات  ·  هشام السعيد" if ar else "INSIGHTS  ·  HISHAM ELSAIED"
    foot1 = "كوتش تنفيذي  ·  دبي، الإمارات" if ar else "Executive coach  ·  Dubai, UAE"
    foot2 = "hishamelsaied.com"
    if ar:
        d.line((right - 50, 122, right, 122), fill=GOLD, width=2)
        d.text((right - 66, 104), label, font=label_f, fill=GOLD, anchor="ra", **kw)
        y = 190
        for ln in lines:
            d.text((right, y), ln, font=tf, fill=IVORY, anchor="ra", **kw)
            y += line_h
        d.text((right, 528), foot1, font=foot_f, fill=GOLD, anchor="ra", **kw)
        d.text((right, 568), foot2, font=_font("dm-sans.woff2", 24), fill=MIST, anchor="ra")
    else:
        d.line((left, 122, left + 50, 122), fill=GOLD, width=2)
        d.text((left + 66, 108), label, font=label_f, fill=GOLD)
        y = 180
        for ln in lines:
            d.text((left, y), ln, font=tf, fill=IVORY)
            y += line_h
        d.text((left, 530), foot1, font=foot_f, fill=GOLD)
        d.text((left, 568), foot2, font=_font("dm-sans.woff2", 24), fill=MIST)

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    im.save(out_path, "JPEG", quality=84, optimize=True, progressive=True, comment=title.encode("utf-8"))


def _wrap_ar(draw, text, font, width, kw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font, **kw) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def card_title(path):
    try:
        c = Image.open(path).info.get("comment", b"")
        return c.decode("utf-8") if isinstance(c, bytes) else c
    except Exception:
        return None
