import sys
from pygments import highlight
from pygments.lexers import SLexer, HtmlLexer, CssLexer
from pygments.formatters import HtmlFormatter
A, OUT = sys.argv[1], sys.argv[2]
R, H, C = SLexer, HtmlLexer, CssLexer
S = [("c1", "app.R", 19, 34, R), ("c2", "app.R", 37, 52, R), ("c3", "app.R", 55, 73, R), ("c4a", "app.R", 92, 105, R), ("c4b", "app.R", 106, 115, R),
     ("c5", "app.R", 117, 131, R), ("c6", "app.R", 133, 158, R), ("c7", "app.R", 161, 169, R), ("c8", "app.R", 172, 186, R), ("c9", "app.R", 205, 231, R),
     ("c10", "app.R", 233, 254, R), ("c11a", "app.R", 256, 271, R), ("c11b", "app.R", 295, 305, R),
     ("g0", "app.R", 327, 338, R), ("g1", "app.R", 340, 367, R), ("g2", "app.R", 369, 394, R), ("g3", "app.R", 396, 409, R), ("g4", "app.R", 411, 438, R),
     ("g5a", "app.R", 440, 464, R), ("g5b", "app.R", 465, 474, R),
     ("u1a", "app.R", 477, 494, R), ("u1b", "app.R", 496, 505, R), ("p1", "plantilla_shiny.html", 91, 105, H), ("p2", "plantilla_shiny.html", 107, 118, H),
     ("p3", "plantilla_shiny.html", 120, 136, H), ("p4", "plantilla_shiny.html", 13, 26, H), ("css1", "www/atlas.css", 1, 12, C),
     ("s0", "app.R", 508, 516, R), ("s1a", "app.R", 518, 532, R), ("s1b", "app.R", 534, 551, R), ("s2", "app.R", 553, 573, R), ("s3", "app.R", 575, 597, R),
     ("s4", "app.R", 599, 612, R), ("s5a", "app.R", 614, 629, R), ("s5b", "app.R", 630, 648, R), ("s6a", "app.R", 653, 674, R), ("s6b", "app.R", 675, 693, R),
     ("s7a", "app.R", 712, 724, R), ("s7b", "app.R", 750, 769, R), ("j1", "www/atlas.js", 1, 15, None)]
fmt = HtmlFormatter(style="default", nowrap=True)
css = fmt.get_style_defs(".code") + """
body{margin:0;background:#fff;font:16px/1.45 'DejaVu Sans Mono',monospace}
.box{border:1px solid #bfe3ea;border-radius:8px;overflow:hidden;width:760px;display:inline-block}
.bar{background:#dff5f4;border-bottom:1px solid #bfe3ea;padding:6px 12px;font:700 14px 'DejaVu Sans',sans-serif;color:#0b2c44}
.bar span{color:#145c7d;font-weight:400}
.lin{display:flex}.lnum{flex:none;width:44px;text-align:right;padding-right:12px;color:#8fb3c2;background:#f4fbfc}
.ltxt{white-space:pre-wrap;word-break:break-word;padding-left:10px;flex:1}
.code{padding:6px 0}.code .err{border:0}"""
from pygments.lexers import JavascriptLexer
out = []
for k, f, a, b, Lx in S:
    Lx = Lx or JavascriptLexer
    lines = open(f"{A}/{f}", encoding="utf-8").read().replace("\r", "").split("\n")[a - 1:b]
    while lines and not lines[-1].strip(): lines.pop()
    body = "".join(f"<div class=lin><div class=lnum>{a + i}</div><div class=ltxt>{highlight(l, Lx(), fmt).rstrip(chr(10)) or ' '}</div></div>" for i, l in enumerate(lines))
    open(f"{OUT}/{k}.html", "w", encoding="utf-8").write(f"<html><head><meta charset=utf-8><style>{css}</style></head><body><div class=box><div class=bar>{f} <span>· líneas {a}–{a + len(lines) - 1}</span></div><div class=code>{body}</div></div></body></html>")
    out.append(k)
print(" ".join(out))
