import pathlib, re, sys
from html.parser import HTMLParser
root = pathlib.Path(sys.argv[1])
VOID = {"area","base","br","col","embed","hr","img","input","link","meta","source","track","wbr"}
class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.stack=[]; s.err=[]
    def handle_starttag(s,t,a):
        if t not in VOID: s.stack.append(t)
    def handle_endtag(s,t):
        if t in VOID: return
        if not s.stack: s.err.append(f"stray </{t}>"); return
        if s.stack[-1]==t: s.stack.pop()
        elif t in s.stack:
            while s.stack and s.stack[-1]!=t: s.err.append(f"unclosed <{s.stack.pop()}> before </{t}>")
            s.stack.pop()
        else: s.err.append(f"mismatched </{t}>")
bad=0
for f in sorted(root.glob("designs/*/*.html")):
    txt=f.read_text(encoding="utf-8")
    pr=P(); pr.feed(txt)
    errs=list(pr.err)
    if pr.stack: errs.append("unclosed: "+",".join(pr.stack))
    # style 块必须闭合且括号配平
    for m in re.finditer(r"<style[^>]*>(.*?)</style>", txt, re.S):
        css=m.group(1)
        if css.count("{")!=css.count("}"): errs.append("CSS brace imbalance in <style>")
    if txt.count("<style")!=txt.count("</style>"): errs.append("<style> count mismatch")
    # 必需板块
    for key in ["Color Palette","Typography","Buttons","Cards","Input","Tags","Navigation"]:
        if key not in txt: errs.append(f"missing section {key}")
    # CSS 变量必须有值
    for m in re.finditer(r"(--[a-z0-9-]+)\s*:\s*([^;}]*)", txt):
        if not m.group(2).strip(): errs.append(f"empty var {m.group(1)}")
    if errs:
        bad+=1
        print(f"[FAIL] {f.relative_to(root)}")
        for e in errs[:8]: print("   ", e)
    else:
        print(f"[ok]   {f.relative_to(root)}  {len(txt)} bytes")
print("FAILS:", bad)
sys.exit(1 if bad else 0)
