"""Render the Launch Lab 3-day plan video (1080x1920, 30 fps) with PIL + ffmpeg.

Usage: python3 launch_lab_video.py OUT_DIR CHAT_IMAGE
Writes OUT_DIR/launch-lab-3-day-plan.mp4, a cover frame and preview stills.
"""
import math, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT, CHAT = sys.argv[1], sys.argv[2]
W, H, FPS = 1080, 1920, 30
F = "/usr/share/fonts/opentype/inter/"
_fc = {}
def font(w, s):
    k = (w, s)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(F + {"xb": "Inter-ExtraBold.otf", "b": "Inter-Bold.otf", "sb": "Inter-SemiBold.otf",
                                         "m": "Inter-Medium.otf", "r": "Inter-Regular.otf"}[w], s)
    return _fc[k]

BG = (15, 27, 42); GOLD = (245, 185, 66); WHITE = (246, 244, 239); MUTED = (160, 176, 196)
TEAL = (60, 198, 168); PANEL = (26, 41, 62); DOT = (45, 62, 84); INK = (15, 27, 42); BUBBLE = (38, 56, 82)
X0 = 96            # left margin
TW = 860           # text width (keeps clear of the Reels buttons on the right)

def mix(c, p, bg=BG):
    return tuple(int(bg[i] + (c[i] - bg[i]) * p) for i in range(3))

def ease(t, start, dur=0.45):
    p = (t - start) / dur
    if p <= 0: return 0.0
    if p >= 1: return 1.0
    return 1 - (1 - p) ** 3

def wrap(d, text, f, width):
    out = []
    for para in text.split("\n"):
        line = ""
        for w in para.split(" "):
            test = (line + " " + w).strip()
            if d.textlength(test, font=f) <= width: line = test
            else:
                out.append(line); line = w
        out.append(line)
    return out

def text(d, t, start, xy, s, f, color=WHITE, width=TW, lh=1.18, rise=36):
    """Fade-and-rise text block. Returns y below the block."""
    p = ease(t, start)
    x, y = xy
    lines = wrap(d, s, f, width)
    step = int(f.size * lh)
    if p > 0:
        for i, ln in enumerate(lines):
            d.text((x, y + i * step + (1 - p) * rise), ln, font=f, fill=mix(color, p))
    return y + len(lines) * step

def check(d, x, y, r, p):
    if p <= 0: return
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=mix(TEAL, p))
    d.line([(x + r * .55, y + r * 1.02), (x + r * .9, y + r * 1.38), (x + r * 1.5, y + r * .68)], fill=INK, width=max(3, r // 6))

def bullets(d, t, start, y, items, f, gap=26, stagger=0.55):
    for i, it in enumerate(items):
        p = ease(t, start + i * stagger)
        check(d, X0, y + 6 + (1 - p) * 30, 22, p)
        y = text(d, t, start + i * stagger, (X0 + 70, y), it, f, width=TW - 70) + gap
    return y

def pill(d, t, start, x, y, s, f, fill=GOLD, ink=INK):
    p = ease(t, start)
    if p <= 0: return y
    w = d.textlength(s, font=f); b = f.getbbox(s); h = b[3] - b[1]
    yy = y + (1 - p) * 30
    d.rounded_rectangle([x, yy, x + w + 64, yy + h + 40], radius=(h + 40) // 2, fill=mix(fill, p))
    d.text((x + 32, yy + 20 - b[1]), s, font=f, fill=mix(ink, p, mix(fill, p)) if p < 1 else ink)
    return y + h + 40

def day_header(d, t, start, n, title):
    p = ease(t, start)
    d.text((X0, 400 + (1 - p) * 30), f"DAY {n}", font=font("xb", 150), fill=mix(GOLD, p))
    return text(d, t, start + 0.2, (X0, 590), title, font("b", 84))

# ---------------- scenes: (duration, draw(d, im, t)) ----------------
def s_hook(d, im, t):
    y = text(d, t, 0.0, (X0, 560), "Launch a business", font("xb", 86), width=W, rise=0)
    y = text(d, t, 0.0, (X0, y), "with AI in 3 days.", font("xb", 86), width=W, rise=0)
    y = text(d, t, 0.6, (X0, y + 50), "$1 a day.", font("xb", 150), color=GOLD)
    text(d, t, 1.3, (X0, y + 60), "No developer. No big budget.", font("m", 52), color=MUTED)

def s_question(d, im, t):
    y = text(d, t, 0.0, (X0, 470), "A pharmacist with a small herbal tea brand asked me:", font("b", 64))
    p = ease(t, 0.7)
    if p > 0:
        top = y + 70 + (1 - p) * 40
        f = font("m", 54)
        lines = wrap(d, "What AI product should I build first? A chatbot, a quiz or a website?", f, TW - 110)
        h = len(lines) * 68 + 90
        d.rounded_rectangle([X0, top, X0 + TW, top + h], radius=36, fill=mix(BUBBLE, p))
        d.rectangle([X0, top + h - 36, X0 + 36, top + h], fill=mix(BUBBLE, p))
        for i, ln in enumerate(lines):
            d.text((X0 + 55, top + 45 + i * 68), ln, font=f, fill=mix(WHITE, p, mix(BUBBLE, p)))

_chat = Image.open(CHAT).convert("RGB")
def s_chat(d, im, t):
    text(d, t, 0.0, (X0, 270), "Here's the plan I sent them.", font("b", 62), width=W)
    p = ease(t, 0.3, 0.6)
    if p <= 0: return
    cw = 888; ch = int(_chat.height * cw / _chat.width)
    z = 1.0 + 0.05 * min(t / 4.5, 1)            # slow zoom
    img = _chat.resize((int(cw * z), int(ch * z)), Image.LANCZOS)
    crop = img.crop(((img.width - cw) // 2, 0, (img.width - cw) // 2 + cw, min(img.height, 1080)))
    frame = Image.new("RGB", (crop.width + 24, crop.height + 24), GOLD)
    frame.paste(crop, (12, 12))
    mask = Image.new("L", frame.size, 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, *frame.size], radius=34, fill=int(255 * p))
    im.paste(frame, ((W - frame.width) // 2, int(400 + (1 - p) * 60)), mask)

def s_day1(d, im, t):
    y = day_header(d, t, 0.0, 1, "Landing page")
    bullets(d, t, 0.9, y + 70, ["Tell Claude your exact idea", "Ask for a landing page with a short product quiz",
                                 "Host it on GitHub, Cloudflare or Vercel", "Link it to your domain"], font("m", 52))

def s_ship(d, im, t):
    y = text(d, t, 0.0, (X0, 640), "Don't polish", font("xb", 120))
    y = text(d, t, 0.0, (X0, y), "the design.", font("xb", 120))
    text(d, t, 0.7, (X0, y + 50), "Ship it.", font("xb", 150), color=GOLD)

def s_day2(d, im, t):
    y = day_header(d, t, 0.0, 2, "One ad")
    bullets(d, t, 0.9, y + 70, ["Make an Instagram page and a Facebook page", "Ask Claude to design one Meta ad", "Just one"], font("m", 52))

def s_day3(d, im, t):
    y = day_header(d, t, 0.0, 3, "Go live")
    y = bullets(d, t, 0.9, y + 70, ["Run the ad at $1 a day", "Leave it alone for a week"], font("m", 52))
    text(d, t, 2.3, (X0, y + 40), "Then check two things:", font("b", 56), color=GOLD)
    text(d, t, 2.8, (X0, y + 130), "Are people clicking?\nIs anyone messaging you?", font("m", 52), lh=1.35)

def s_then(d, im, t):
    p = ease(t, 0.0)
    d.text((X0, 520 + (1 - p) * 30), "NEXT", font=font("xb", 150), fill=mix(GOLD, p))
    y = text(d, t, 0.25, (X0, 720), "Add a chatbot.", font("xb", 96))
    text(d, t, 0.8, (X0, y + 40), "Tell Claude to build that too.", font("m", 56), color=MUTED)

def s_result(d, im, t):
    y = text(d, t, 0.0, (X0, 600), "Your turn.", font("xb", 130))
    y = text(d, t, 0.8, (X0, y + 60), "Most ideas die in the notes app, not in the market.", font("b", 66), color=GOLD)

def s_cta(d, im, t):
    p = ease(t, 0.0)
    d.text((X0, 440 + (1 - p) * 30), "LAUNCH LAB", font=font("xb", 132), fill=mix(GOLD, p))
    y = text(d, t, 0.4, (X0, 620), "I teach entrepreneurs to build a business with AI, fast.", font("b", 66))
    y = pill(d, t, 1.1, X0, y + 70, "DM me \"LAUNCH\" to join", font("b", 54))
    text(d, t, 1.7, (X0, y + 60), "Follow Taj Magsi for more", font("m", 52), color=MUTED)

SCENES = [(3.6, s_hook), (4.6, s_question), (4.6, s_chat), (7.2, s_day1), (3.2, s_ship), (5.2, s_day2),
          (6.6, s_day3), (3.8, s_then), (4.4, s_result), (5.4, s_cta)]
TOTAL = sum(s[0] for s in SCENES)

def chrome(d, t):
    # gold edge bar and dot grid
    d.rectangle([0, 0, 11, H], fill=GOLD)
    off = (t * 6) % 27
    for x in range(W - 250, W - 20, 27):
        for y in range(40, 230, 27):
            d.ellipse([x, y + off, x + 3, y + off + 3], fill=DOT)
    # top progress bar
    d.rectangle([X0, 150, W - 96, 156], fill=PANEL)
    d.rectangle([X0, 150, X0 + int((W - 96 - X0) * t / TOTAL), 156], fill=GOLD)
    d.text((X0, 175), "LAUNCH LAB", font=font("sb", 30), fill=GOLD)
    d.text((X0, 1560), "Taj Magsi", font=font("sb", 34), fill=WHITE)
    d.text((X0, 1606), "linkedin.com/in/tajmagsi", font=font("r", 30), fill=MUTED)

def render(t):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    acc = 0
    for dur, fn in SCENES:
        if t < acc + dur:
            lt = t - acc
            fn(d, im, lt)
            fade = 0.25
            if lt > dur - fade and fn is not SCENES[-1][1]:      # fade out at the end of a scene
                a = (lt - (dur - fade)) / fade
                im = Image.blend(im, Image.new("RGB", (W, H), BG), a); d = ImageDraw.Draw(im)
            break
        acc += dur
    chrome(d, t)
    return im

if __name__ == "__main__":
    mp4 = f"{OUT}/launch-lab-3-day-plan.mp4"
    n = int(TOTAL * FPS)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
                           "-shortest", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(render(i / FPS).tobytes())
    ff.stdin.close(); ff.wait()
    render(3.0).save(f"{OUT}/launch-lab-cover-1080x1920.jpg", quality=92)
    print(mp4, TOTAL)
