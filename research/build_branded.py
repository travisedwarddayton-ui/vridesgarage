import markdown, sys
THEME = """
@page { size: A4; margin: 16mm 15mm 18mm 15mm;
  @bottom-center { content: "%FOOTER%"; font-size: 8pt; color: #9a9a9a;
    font-family: 'Helvetica Neue', Arial, sans-serif; } }
body { font-family: 'Helvetica Neue', Arial, sans-serif; font-size: 10pt; line-height: 1.5; color: #20242b; }
.brandband { background: #141414; padding: 16px 20px 14px; border-bottom: 4px solid #F1DE1B; margin-bottom: 16px; }
.wm-main { font-size: 30pt; font-weight: 800; letter-spacing: 1px; color: #ffffff; line-height: 1; }
.wm-main .vy { color: #F1DE1B; }
.wm-sub { font-size: 10.5pt; letter-spacing: 9px; color: #c7c7c7; font-weight: 600; margin-top: 3px; }
h1 { font-size: 20pt; color: #141414; border-bottom: 3px solid #F1DE1B; padding-bottom: 7px; margin: 4px 0 4px; }
h2 { font-size: 14pt; color: #141414; margin-top: 20px; border-left: 5px solid #F1DE1B; padding-left: 10px; }
h3 { font-size: 11pt; color: #141414; margin-top: 15px; }
a { color: #141414; text-decoration: none; }
strong { color: #141414; }
table { border-collapse: collapse; width: 100%; margin: 10px 0; font-size: 8.6pt; }
th { background: #141414; color: #fff; text-align: left; padding: 6px 7px; font-weight: 600; }
td { border-bottom: 1px solid #e2e2df; padding: 5px 7px; vertical-align: top; }
tr:nth-child(even) td { background: #faf9f5; }
blockquote { background: #fdf8da; border-left: 4px solid #F1DE1B; margin: 12px 0; padding: 8px 14px;
  font-size: 9.2pt; color: #38342a; border-radius: 0 4px 4px 0; }
code { background: #efefe9; padding: 1px 4px; border-radius: 3px; font-size: 8.6pt; }
hr { border: none; border-top: 1px solid #e2e2df; margin: 18px 0; }
ul, ol { margin: 6px 0; } li { margin: 3px 0; }
figure { margin: 12px 0; break-inside: avoid; }
figure img { width: 100%; border: 1px solid #cfcfcf; border-radius: 4px; display: block; }
figcaption { font-size: 8.6pt; color: #38342a; padding-top: 5px; line-height: 1.45; }
"""
BAND = '<div class="brandband"><div class="wm-main"><span class="vy">V</span>RIDES</div><div class="wm-sub">GARAGE</div></div>'
mdfile, outhtml, footer = sys.argv[1], sys.argv[2], sys.argv[3]
body = markdown.markdown(open(mdfile).read(), extensions=['tables','fenced_code','sane_lists','md_in_html'])
css = THEME.replace('%FOOTER%', footer)
html = f"<!doctype html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{BAND}{body}</body></html>"
open(outhtml,'w').write(html); print("wrote", outhtml, len(html))
