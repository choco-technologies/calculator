#!/usr/bin/env python3
"""Generates screens/480x800/index.html: the calculator for a color screen (the rent of the phone: 480 x 700).

The keys are laid out here (absolutely, a grid of 4 x 5), the application sets the properties "expr" (the small line) and "text" (the number)
and is told of a key by the event "press" (the value is the ASCII code of the key, as in views/calculator.dmvs).
Run it from the root of the repository: python3 scripts/gen_page.py > screens/480x800/index.html
"""
W, H = 480, 700
M, G = 20, 12                       # the margin and the gap
DISPLAY_H = 190
ROWS = [
    [("C", "c", "f"), ("&plusmn;", "n", "f"), ("%", "%", "f"), ("&divide;", "/", "o")],
    [("7", "7", "k"), ("8", "8", "k"), ("9", "9", "k"), ("&times;", "*", "o")],
    [("4", "4", "k"), ("5", "5", "k"), ("6", "6", "k"), ("-", "-", "o")],
    [("1", "1", "k"), ("2", "2", "k"), ("3", "3", "k"), ("+", "+", "o")],
    [("0", "0", "k"), (".", ".", "k"), ("ERASE", "b", "f"), ("=", "=", "e")],
]
ERASE = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" style="position:absolute;left:@L@px;top:@T@px;width:30px;height:30px"><path d="M20 5H9l-6 7 6 7h11V5Z"/><path d="M12 9.5l5 5M17 9.5l-5 5"/></svg>')
kw = (W - 2 * M - 3 * G) // 4
top = M + DISPLAY_H + 24
kh = (H - top - M - 4 * G) // 5

keys = []
for r, row in enumerate(ROWS):
    for c, (label, code, kind) in enumerate(row):
        x = M + c * (kw + G)
        y = top + r * (kh + G)
        body = ERASE.replace('@L@', str((kw - 30) // 2)).replace('@T@', str((kh - 30) // 2)) if label == "ERASE" else label
        keys.append('<button class="key %s" id="k%d%d" style="left:%dpx;top:%dpx">%s</button>'
                    % (kind, r, c, x, y, body))

CSS = """
*{box-sizing:border-box}
body{margin:0;background:#10131d;color:#fff;font:16px Inter,sans-serif;display:grid;place-items:center;height:100dvh;overflow:hidden}
button{font:inherit;color:inherit;border:0;cursor:pointer;background:none;-webkit-tap-highlight-color:transparent}
button:active{transform:scale(.95)}
#calc{width:%(W)dpx;height:%(H)dpx;position:relative;overflow:hidden;background:#17243e;isolation:isolate}
.wall{position:absolute;inset:0;z-index:-1;background:radial-gradient(ellipse at 85%% 8%%,#b5a5f9 0,transparent 42%%),radial-gradient(ellipse at 8%% 75%%,#377f93 0,transparent 55%%),linear-gradient(145deg,#19223e,#49477b 45%%,#122b42)}
svg{width:30px;height:30px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round;vertical-align:middle}
.screen{position:absolute;left:%(M)dpx;top:%(M)dpx;width:%(DW)dpx;height:%(DISPLAY_H)dpx;border-radius:28px;background:#e8efff1c;border:1px solid #ffffff2c}
.expr{position:absolute;left:24px;top:22px;width:%(TW)dpx;height:26px;text-align:right;font-size:20px;color:#c2d0eb}
.text{position:absolute;left:24px;top:84px;width:%(TW)dpx;height:84px;text-align:right;font-size:68px;font-weight:600;letter-spacing:-2px;line-height:84px}
.key{position:absolute;width:%(kw)dpx;height:%(kh)dpx;border-radius:26px;font-size:34px;font-weight:600;display:flex;align-items:center;justify-content:center;box-shadow:inset 0 1px 1px #fff4,0 7px 18px #0003}
.k{background:#ffffff1e;border:1px solid #ffffff22}
.f{background:#c4caff38;color:#e6e9ff;border:1px solid #ffffff30}
.o{background:linear-gradient(135deg,#7b8cff,#a479c4);color:#fff}
.e{background:linear-gradient(135deg,#43cea2,#2d9d84);color:#fff}
""" % dict(W=W, H=H, M=M, DW=W - 2 * M, DISPLAY_H=DISPLAY_H, TW=W - 2 * M - 48, kw=kw, kh=kh)

HANDLERS = "\n".join("$('k%d%d').onclick=()=>dmod.emit('press',%d);" % (r, c, ord(code))
                     for r, row in enumerate(ROWS) for c, (label, code, kind) in enumerate(row))

JS = """
const $=id=>document.getElementById(id);
/* every character the application may send (the font of the view has only the characters of the page and of its scripts) */
const CHARS=' 0123456789.-+eE:naIN/*%';
dmod.prop('expr','');dmod.prop('text','0');
dmod.onchange('expr',()=>{$('expr').innerText=dmod.get('expr');});
dmod.onchange('text',()=>{$('text').innerText=dmod.get('text');});
/* (one handler for each key, written out: the converter has no data-* attributes and no loops over elements) */
@HANDLERS@
""".replace('@HANDLERS@', HANDLERS)

print('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Calculator</title>'
      '<link rel="stylesheet" href="../../assets/fonts/inter.css"><style>%s</style></head><body>' % CSS)
print('<div id="calc"><div class="wall"></div>')
print('<div class="screen"><div class="expr" id="expr"></div><div class="text" id="text">0</div></div>')
print("\n".join(keys))
print('</div><script src="../../assets/dmod.js"></script><script>%s</script></body></html>' % JS)
