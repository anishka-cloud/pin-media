"""Nish Edit 'The Note' pins (price-free) + Allele season sale pins, 1000x1500. Usage: python3 render_pins.py pins.json"""
import json, os, sys, base64, io, html
from PIL import Image
from playwright.sync_api import sync_playwright
E = html.escape
FS = os.path.abspath('node_modules/@fontsource')
def ff(n, f, fam, w=400): return f"@font-face{{font-family:'{fam}';src:url('file://{FS}/{n}/files/{f}');font-weight:{w}}}"
FONTS = ''.join([ff('inter-tight', 'inter-tight-latin-600-normal.woff2', 'IT', 600), ff('inter', 'inter-latin-400-normal.woff2', 'T', 400),
                 ff('inter', 'inter-latin-600-normal.woff2', 'T', 600), ff('inter', 'inter-latin-700-normal.woff2', 'T', 700),
                 ff('dm-serif-display', 'dm-serif-display-latin-400-normal.woff2', 'DS'), ff('dm-sans', 'dm-sans-latin-400-normal.woff2', 'DM', 400),
                 ff('dm-sans', 'dm-sans-latin-600-normal.woff2', 'DM', 600), ff('dm-sans', 'dm-sans-latin-700-normal.woff2', 'DM', 700)])
D = json.load(open('data.json')); ALL = {i['n']: i for i in D['items']}
def photo(n):
    b = io.BytesIO(); Image.open(f'img/{n}.png').convert('RGB').save(b, 'JPEG', quality=92)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
def page(bg, body):
    return f"""<!doctype html><html><head><meta charset=utf-8><style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1000px;height:1500px;background:{bg};position:relative;overflow:hidden}} .a{{position:absolute}}</style></head><body>{body}</body></html>"""
CH = '#8E1B2C'
def tne(p):
    it = ALL[p['n']]
    b = (f"<div class=a style='left:70px;top:70px;font:600 28px T;letter-spacing:.12em;color:{CH};text-transform:uppercase'>{E(p.get('kicker','sale find'))}</div>"
         f"<div class=a data-fit style='left:70px;top:112px;width:860px;height:190px;font:600 76px/1.08 IT;letter-spacing:-.03em;color:#111'>{E(p['headline'])}</div>"
         f"<div class=a style='left:80px;top:390px;width:840px;height:840px;background:#f4f2ef;display:flex;align-items:center;justify-content:center;overflow:hidden'>"
         f"<img src='{photo(it['n'])}' style='width:100%;height:100%;object-fit:{p.get('fit','cover')};object-position:center {p.get('pos','30%')}'></div>"
         f"<div class=a style='left:70px;top:1262px;font:700 28px T;color:#111'>{E(it['brand'])}</div>"
         f"<div class=a style='left:70px;top:1302px;width:640px;font:400 32px T;color:#222;white-space:nowrap;overflow:hidden'>{E(p.get('label', it['name']))}</div>"
         f"<div class=a style='right:70px;top:1262px;background:{CH};color:#fff;font:600 32px T;padding:20px 38px;border-radius:44px'>shop it</div>"
         f"<div class=a style='left:70px;top:1428px;font:400 22px T;color:#666'>Affiliate link(s). I may earn a commission. &middot; the nish edit</div>")
    return page('#fff', b)
def allele(p):
    fg, sub = p.get('fg', '#F6E9D6'), p.get('sub', '#F6E9D6')
    items = [ALL[n] for n in p['items']]
    cards = ''
    for k, it in enumerate(items):
        x = 70 + k * 293 + (3 - len(items)) * 146
        cards += (f"<div class=a style='left:{x}px;top:500px;width:273px;height:520px;background:#fff;border-radius:12px;overflow:hidden'>"
                  f"<img src='{photo(it['n'])}' style='width:100%;height:100%;object-fit:{'contain' if it['n'] in p.get('contain',[]) else 'cover'};object-position:center 30%'>"
                  + ('' if p.get('pricefree') else f"<div class=a style='left:12px;top:12px;background:#F6E9D6;color:#3a2a1a;font:700 26px DM;padding:6px 14px;border-radius:24px'>{E(it['off'])} off</div>") + "</div>"
                  + (f"<div class=a style='left:{x}px;top:1045px;width:273px;font:400 30px/1.2 DS;color:{fg}'>{E(it['brand'])}<br><span style='font:400 22px DM;opacity:.9'>{E(it['short'])}</span></div>" if p.get('pricefree') else
                  f"<div class=a style='left:{x}px;top:1040px;width:273px;white-space:nowrap'><span style='font:400 52px DS;color:{fg}'>${E(it['now'])}</span>"
                  f"<span style='font:400 26px DM;color:{fg};opacity:.75;text-decoration:line-through;margin-left:10px'>${E(it['was'])}</span></div>"
                  f"<div class=a style='left:{x}px;top:1108px;width:273px;font:400 22px/1.25 DM;color:{fg};opacity:.9'>{E(it['brand'])} &middot; {E(it['short'])}</div>"))
    rets = sorted({it['retailer'] for it in items}); rt = ' and '.join(rets)
    pf = p.get('pricefree')
    strip = ''.join(f"<div style='flex:1;background:{c}'></div>" for c in p['palette'])
    b = (f"<div class=a style='left:70px;top:72px;font:600 28px DM;letter-spacing:.14em;color:{fg};text-transform:uppercase'>Allele &middot; {E(p['season'])}</div>"
         + ('' if pf else f"<div class=a style='right:70px;top:60px;background:#F6E9D6;color:#3a2a1a;font:700 28px DM;letter-spacing:.08em;padding:12px 26px;border-radius:40px'>ON SALE NOW</div>") +
         f"<div class=a data-fit style='left:70px;top:130px;width:860px;height:230px;font:400 96px/1.08 DS;color:{fg}'>{E(p['headline'])}</div>"
         f"<div class=a data-fit style='left:70px;top:390px;width:860px;height:90px;font:400 31px/1.4 DM;color:{sub}'>{E(p['note'])}</div>" + cards
         + ('' if pf else f"<div class=a style='left:70px;top:1185px;font:400 23px DM;color:{fg};opacity:.85'>Prices at {E(rt)} on {E(D['date'])}, may change.</div>") +
         f"<div class=a style='left:70px;top:1240px;width:860px;height:60px;display:flex;border-radius:8px;overflow:hidden;border:2px solid rgba(255,255,255,.25)'>{strip}</div>"
         f"<div class=a style='left:70px;top:1330px;font:600 32px DM;color:{fg}'>Shop the {E(p['season'])} edit &rarr;</div>"
         f"<div class=a style='left:70px;top:1410px;width:860px;font:400 21px/1.35 DM;color:{fg};opacity:.8'>#affiliate &middot; Allele may earn a commission from this link. Color inspiration, not a match guarantee.</div>")
    return page(p['bg'], b)
FIT = """() => { const bad=[]; document.querySelectorAll('[data-fit]').forEach((el,i)=>{ let fs=parseFloat(getComputedStyle(el).fontSize); let n=0;
  while((el.scrollHeight>el.clientHeight+1||el.scrollWidth>el.clientWidth+1)&&fs>14&&n<200){fs-=2;el.style.fontSize=fs+'px';n++;}
  if(el.scrollHeight>el.clientHeight+1||el.scrollWidth>el.clientWidth+1) bad.push(i);}); return bad; }"""
if __name__ == '__main__':
    P = json.load(open(sys.argv[1])); os.makedirs('pins', exist_ok=True)
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page(viewport={'width': 1000, 'height': 1500})
        for p in P:
            doc = allele(p) if p['type'] == 'allele' else tne(p)
            fp = os.path.abspath('pins/_t.html'); open(fp, 'w').write(doc)
            pg.goto('file://' + fp); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(150)
            bad = pg.evaluate(FIT); pg.screenshot(path=f"pins/{p['id']}.png"); os.remove(fp)
            print(p['id'], 'OVERFLOW' if bad else 'ok')
        br.close()
