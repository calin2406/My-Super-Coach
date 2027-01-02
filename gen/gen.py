#!/usr/bin/env python3
"""Gerador de carrosseis "Forte vs Fraco" da My Super Coach.

Uso:
  python3 gen/gen.py spec.json

spec.json:
{
  "out": "daily/2027-01-03/c1",          # pasta de saida (relativa ao repo)
  "genero": "homem" | "mulher",
  "capa": ["NUTRIDO", "DESNUTRIDO"],      # texto da capa (bom, mau)
  "pares": [                               # 4 pares: [foto boa, foto ma]
     ["https://images.pexels.com/photos/ID/pexels-photo-ID.jpeg", "..."],
     ...
  ],
  "crop": {"2b": [x0,y0,x1,y1]},           # opcional: recorte de uma foto (par 2, lado mau)
  "ano": 2027                              # capa: BOM + ano 🚀 / MAU + ano-1 😢
}
Fotos: URL (Pexels/Unsplash/Pixabay) ou caminho local. Saida: 01.jpg..06.jpg (Instagram/TikTok 4:5), fb/01.jpg..06.jpg (Facebook, quadradas com margem branca) + preview.jpg
"""
import os, sys, json, math, io, urllib.request
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
A = os.path.join(HERE, 'assets')
W, H = 1080, 1350
INK = (20, 20, 24)

def font(w, s):
    return ImageFont.truetype(os.path.join(A, 'fonts', {'xb': 'Inter-ExtraBold.otf', 'b': 'Inter-Bold.otf', 'm': 'Inter-Medium.otf'}[w]), s)

def em(name, size):
    return Image.open(os.path.join(A, 'emoji', name + '.png')).convert('RGBA').resize((size, size), Image.LANCZOS)

def char(name, hmax, wmax):
    im = Image.open(os.path.join(A, 'personagens', name + '-recorte.png')).convert('RGBA')
    s = min(hmax / im.height, wmax / im.width)
    return im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)

def load(src):
    if src.startswith('http'):
        req = urllib.request.Request(src, headers={'User-Agent': 'Mozilla/5.0'})
        return Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=60).read())).convert('RGB')
    return Image.open(src if os.path.isabs(src) else os.path.join(REPO, src)).convert('RGB')

def card(src, size, box=None, radius=40):
    im = load(src)
    if box: im = im.crop(tuple(box))
    w, h = im.size; s = min(w, h)
    im = im.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s)).resize((size, size), Image.LANCZOS)
    m = Image.new('L', (size, size), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, size - 1, size - 1), radius=radius, fill=255)
    out = Image.new('RGBA', (size, size)); out.paste(im, (0, 0), m); return out

def put(img, im, x, y, shadow=True):
    if shadow:
        P = 50; a = Image.new('L', (im.width + 2 * P, im.height + 2 * P), 0)
        a.paste(im.split()[3].point(lambda v: int(v * 0.28)), (P, P))
        sh = Image.new('RGBA', a.size, (0, 0, 0, 0)); sh.putalpha(a.filter(ImageFilter.GaussianBlur(16)))
        img.alpha_composite(sh, (x - P, y - P + 14))
    img.alpha_composite(im, (x, y))

def T(d, t, f, cx, y, fill=INK):
    d.text((cx - d.textlength(t, font=f) / 2, y), t, font=f, fill=fill)

def half(img, y0, h, who, it, shadow=True):
    ch = char(who, h - 40, 380); img.alpha_composite(ch, (30 + (380 - ch.width) // 2, y0 + h - ch.height - 15))
    p = em('point_right_3d', 140); img.alpha_composite(p, (425, y0 + (h - 140) // 2))
    x = W - 40 - it.width if shadow else 585 + (W - 40 - 585 - it.width) // 2
    put(img, it, x, y0 + (h - it.height) // 2 - 6, shadow)

def slide(out, top, bottom, boy, weak, shadow=(True, True)):
    img = Image.new('RGBA', (W, H), (255, 255, 255, 255)); h = H // 2
    half(img, 0, h, boy, top, shadow[0]); half(img, h, H - h, weak, bottom, shadow[1])
    ImageDraw.Draw(img).rectangle((30, h - 2, W - 30, h + 2), fill=INK)
    img.convert('RGB').save(out, quality=94)

def fit(texts, maxw=440):
    f = font('xb', 140); d = ImageDraw.Draw(Image.new('RGB', (1, 1)))
    while max(d.textlength(l, font=f) for t in texts for l in t.split('\n')) > maxw: f = font('xb', f.size - 4)
    return f.size

def word(t, size=140):
    lines = t.split('\n'); f = font('xb', size); d = ImageDraw.Draw(Image.new('RGB', (1, 1)))
    w = int(max(d.textlength(l, font=f) for l in lines)) + 20
    im = Image.new('RGBA', (w, len(lines) * (f.size + 20) + 40), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    for i, l in enumerate(lines): T(dd, l, f, w // 2, 10 + i * (f.size + 20))
    return im.crop(im.getbbox())

def cover_block(t, size, year, color, emoji):
    w0 = word(t, size); yf = font('xb', 96); d = ImageDraw.Draw(Image.new('RGB', (1, 1)))
    yw = int(d.textlength(year, font=yf)); e = em(emoji, 100)
    w = max(w0.width, yw + 20 + 100); h = w0.height + 30 + 110
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); im.alpha_composite(w0, ((w - w0.width) // 2, 0))
    x = (w - (yw + 20 + 100)) // 2; ImageDraw.Draw(im).text((x, w0.height + 30), year, font=yf, fill=color)
    im.alpha_composite(e, (x + yw + 20, w0.height + 30)); return im

def fb_square(src, dst):
    im = Image.open(src); s = 1080 / im.height; im = im.resize((int(im.width * s), 1080), Image.LANCZOS)
    bg = Image.new('RGB', (1080, 1080), 'white'); bg.paste(im, ((1080 - im.width) // 2, 0)); bg.save(dst, quality=94)

def appicon(size):
    ic = Image.open(os.path.join(A, 'emoji', 'appicon.png')).convert('RGBA').resize((size, size), Image.LANCZOS)
    m = Image.new('L', (size, size), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, size - 1, size - 1), radius=size // 5, fill=255)
    out = Image.new('RGBA', (size, size), (0, 0, 0, 0)); out.paste(ic, (0, 0), m); return out

def top_block():
    w, h = 480, 620; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    T(d, 'My Super Coach', font('xb', 54), w // 2, 0)
    im.alpha_composite(appicon(270), ((w - 270) // 2, 80))
    T(d, '1 que vale por 10', font('xb', 50), w // 2, 375)
    T(d, 'l!nk na b!o', font('xb', 62), w // 2, 445, (16, 120, 84)); return im

def apps10():
    spec = [('flexed_biceps_3d_default', 'FitPro', (255, 94, 58), (255, 42, 104)),
            ('fork_and_knife_with_plate_3d', 'CalCount', (52, 199, 89), (0, 150, 80)),
            ('droplet_3d', 'AquaTrack', (90, 200, 250), (0, 122, 255)),
            ('crescent_moon_3d', 'SleepWell', (88, 86, 214), (40, 30, 120)),
            ('person_in_lotus_position_3d_default', 'ZenMind', (255, 204, 0), (255, 149, 0)),
            ('lotion_bottle_3d', 'SkinLab', (255, 182, 193), (236, 72, 153)),
            ('running_shoe_3d', 'StepUp', (48, 209, 188), (0, 128, 128)),
            ('red_heart_3d', 'HeartIQ', (255, 69, 58), (170, 20, 40)),
            ('stopwatch_3d', 'HIIT Timer', (60, 60, 67), (20, 20, 24)),
            ('chart_increasing_3d', 'Progress', (191, 90, 242), (120, 40, 200))]
    s, gx, gy = 80, 14, 50; w = 5 * s + 4 * gx + 24; h = 2 * s + gy + 36 + 160
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); fn = font('m', 17)
    for i, (e, name, c1, c2) in enumerate(spec):
        x = 12 + (i % 5) * (s + gx); y = 14 + (i // 5) * (s + gy)
        tile = Image.new('RGBA', (s, s)); td = ImageDraw.Draw(tile)
        for k in range(s):
            t = k / (s - 1); td.line((0, k, s, k), fill=tuple(int(c1[j] + (c2[j] - c1[j]) * t) for j in range(3)) + (255,))
        m = Image.new('L', (s, s), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, s - 1, s - 1), radius=19, fill=255)
        ic = Image.new('RGBA', (s, s), (0, 0, 0, 0)); ic.paste(tile, (0, 0), m); ic.alpha_composite(em(e, 54), (13, 13))
        im.alpha_composite(ic, (x, y))
        d.ellipse((x + s - 22, y - 9, x + s + 6, y + 19), fill=(255, 59, 48)); T(d, str(3 + i * 7 % 40), font('b', 15), x + s - 8, y - 6, (255, 255, 255))
        T(d, name, fn, x + s // 2, y + s + 6, (60, 60, 67))
    T(d, '10 apps e usa 0', font('xb', 58), w // 2, 2 * s + gy + 80); return im

def run(spec):
    out = os.path.join(REPO, spec['out']); os.makedirs(out, exist_ok=True)
    boy, weak = (('musculado', 'desnutrido') if spec.get('genero', 'homem') == 'homem' else ('mulher-em-forma', 'mulher-cansada'))
    crop = spec.get('crop', {}); S = 470
    fs = fit(spec['capa'])
    ano = spec.get('ano', 2027)
    slide(os.path.join(out, '01.jpg'), cover_block(spec['capa'][0], fs, str(ano), (22, 163, 74), 'rocket_3d'),
          cover_block(spec['capa'][1], fs, str(ano - 1), (220, 38, 38), 'crying_face_3d'), boy, weak, (False, False))
    for i, (g, b) in enumerate(spec['pares'], 2):
        slide(os.path.join(out, f'{i:02d}.jpg'), card(g, S, crop.get(f'{i}g')), card(b, S, crop.get(f'{i}b')), boy, weak)
    n = len(spec['pares']) + 2
    slide(os.path.join(out, f'{n:02d}.jpg'), top_block(), apps10(), boy, weak, (False, False))
    os.makedirs(os.path.join(out, 'fb'), exist_ok=True)
    for i in range(1, n + 1): fb_square(os.path.join(out, f'{i:02d}.jpg'), os.path.join(out, 'fb', f'{i:02d}.jpg'))
    ims = [Image.open(os.path.join(out, f'{i:02d}.jpg')).resize((270, 338)) for i in range(1, n + 1)]
    c = Image.new('RGB', (280 * n, 338), (200, 200, 200))
    for i, im in enumerate(ims): c.paste(im, (i * 280, 0))
    c.save(os.path.join(out, 'preview.jpg'))
    print('\n'.join(sorted(os.path.join(spec['out'], f) for f in os.listdir(out))))

if __name__ == '__main__':
    run(json.load(open(sys.argv[1])))
