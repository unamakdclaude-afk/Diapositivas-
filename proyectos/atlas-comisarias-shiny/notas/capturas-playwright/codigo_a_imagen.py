import sys, html, json
from pygments import highlight
from pygments.lexers import SLexer, HtmlLexer, CssLexer
from pygments.formatters import HtmlFormatter
A, OUT = sys.argv[1], sys.argv[2]
S = [("u1", "app.R", 427, 440, SLexer), ("u2", "www/atlas.css", 1, 9, CssLexer), ("u2b", "plantilla_shiny.html", 12, 22, HtmlLexer),
     ("u3", "plantilla_shiny.html", 103, 114, HtmlLexer), ("u4", "app.R", 213, 220, SLexer), ("u5", "plantilla_shiny.html", 127, 133, HtmlLexer),
     ("s1", "app.R", 459, 470, SLexer), ("s2", "app.R", 585, 601, SLexer), ("s3", "app.R", 603, 613, SLexer), ("s4", "app.R", 621, 635, SLexer),
     ("g1", "app.R", 337, 358, SLexer), ("g1r", "app.R", 578, 583, SLexer), ("g2", "app.R", 360, 388, SLexer), ("g2e", "app.R", 330, 335, SLexer),
     ("g3", "app.R", 390, 412, SLexer), ("g3c", "app.R", 542, 547, SLexer), ("g4", "app.R", 642, 664, SLexer), ("g4c", "app.R", 666, 670, SLexer),
     ("k9", "app.R", 415, 440, SLexer), ("k10", "app.R", 443, 457, SLexer), ("k101", "app.R", 459, 487, SLexer), ("k102", "app.R", 521, 547, SLexer),
     ("k102b", "app.R", 554, 563, SLexer), ("k104", "app.R", 585, 613, SLexer), ("k105", "app.R", 621, 640, SLexer), ("k107", "app.R", 705, 727, SLexer), ("k107b", "app.R", 772, 783, SLexer)]
fmt = HtmlFormatter(style="default", nowrap=True)
css = fmt.get_style_defs(".code") + """
body{margin:0;background:#fff;font:16px/1.45 'DejaVu Sans Mono',monospace}
.box{border:1px solid #c9ccd1;border-radius:4px;overflow:hidden;width:WIDTHpx;display:inline-block}
.bar{background:#eef0f2;border-bottom:1px solid #c9ccd1;padding:6px 12px;font:600 14px 'DejaVu Sans',sans-serif;color:#33373d}
.bar span{color:#6b717a;font-weight:400}
.lin{display:flex}.lnum{flex:none;width:44px;text-align:right;padding-right:12px;color:#9aa0a8;background:#f7f8f9;user-select:none}
.ltxt{white-space:pre-wrap;word-break:break-word;padding-left:10px;flex:1}
.code{padding:6px 0}.code .err{border:0}"""
paginas = {}
for k, f, a, b, Lx in S:
    lines = open(f"{A}/{f}", encoding="utf-8").read().replace("\r", "").split("\n")[a - 1:b]
    while lines and not lines[-1].strip(): lines.pop()
    body = "".join(f"<div class=lin><div class=lnum>{a + i}</div><div class=ltxt>{highlight(l, Lx(), fmt).rstrip(chr(10)) or ' '}</div></div>" for i, l in enumerate(lines))
    w = 760
    paginas[k] = f"<html><head><meta charset=utf-8><style>{css.replace("WIDTH", str(w))}</style></head><body><div class=box><div class=bar>{f} <span>· líneas {a}–{a + len(lines) - 1}</span></div><div class=code>{body}</div></div></body></html>"
    open(f"{OUT}/{k}.html", "w", encoding="utf-8").write(paginas[k])
print(" ".join(paginas))
