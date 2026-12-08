"""Varian navigasi kiri dari index.html. Hanya menambah CSS, isi tidak diubah."""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
src = HERE / "index.html"
out = HERE / "index_nav_kiri.html"

CSS = """
<style id="nav-kiri">
@media (min-width:1080px){
  body{padding-left:252px}
  header{position:fixed;inset:0 auto 0 0;width:252px;height:100vh;z-index:80;
    background:#0e1a48;border-right:1px solid #ffffff1a;overflow-y:auto}
  header .wrap{display:flex;flex-direction:column;align-items:stretch;gap:0;
    height:auto;max-width:none;padding:24px 20px 28px}
  .logo{margin-bottom:26px}
  header nav{flex-direction:column;gap:0;margin:0;width:100%;overflow:visible;
    -webkit-mask-image:none;mask-image:none;flex-wrap:nowrap}
  header nav a{display:block;width:100%;padding:13px 10px 13px 12px;
    border-bottom:0;border-left:3px solid transparent;font-size:13.5px;
    line-height:1.35;white-space:normal;color:#c9d4f5}
  header nav a:hover{background:#ffffff0d}
  header nav a[aria-current]{border-left-color:var(--gold);background:#ffffff12;color:#fff}
  .langsw{margin:26px 0 0;align-self:stretch;display:flex;gap:6px;background:none;
    border:0;padding:0}
  .langsw button{flex:1;background:none;border:1px solid #ffffff4d;color:#c9d4f5;
    border-radius:6px;padding:6px 0;font-size:12px;letter-spacing:.04em}
  .langsw button[aria-pressed="true"],.langsw button.on{background:#FFD000;border-color:#FFD000;color:#0e1a48;font-weight:700}
  .sbft{margin-top:auto;padding-top:16px;border-top:1px solid #ffffff1a;
    font-size:11.5px;line-height:1.6;color:#adb9e0}
  .sbft b{display:block;color:#e7ecff;font-weight:600;font-size:12px;margin-bottom:2px}
  header .btn{margin-top:14px;text-align:center}
  header .mi{display:block!important;align-items:normal!important;width:100%}
  header .mi .sub{width:100%}
  header nav a{color:#fff!important}
  .mi>a{display:flex!important;align-items:center;width:100%;justify-content:space-between;
    padding:13px 10px 13px 12px!important;line-height:1.35!important}
  .mi>a:after{margin-left:auto;opacity:.55;transition:transform .2s}
  .mi.open>a:after{transform:rotate(180deg)}
  .mi .sub{position:static;display:none;background:none;border:0;box-shadow:none;
    padding:2px 0 6px;margin:0;min-width:0}
  .mi.open .sub{display:block}
  .mi .sub a{padding:9px 10px 9px 12px;font-size:12.5px;line-height:1.35;
    border:0;color:#fff!important;opacity:.9}
  .mi .sub a:hover{background:none;opacity:1}
  .stagebar{position:sticky;top:0}
}
@media (max-width:1079px){.sbft{display:none}
}
</style>
"""


JS = """<script id="nav-kiri-js">
document.querySelectorAll('header .mi > a').forEach(function(a){
  a.addEventListener('click', function(e){
    e.preventDefault(); e.stopPropagation();
    var mi = a.parentElement, was = mi.classList.contains('open');
    document.querySelectorAll('header .mi.open').forEach(function(m){ m.classList.remove('open'); });
    if(!was){ mi.classList.add('open'); }
  });
});
</script>"""

FT = """<div class="sbft"><b>Program Studi Arsitektur</b>
Jl. Kaliurang km 14,5, Sleman, D.I. Yogyakarta 55584<br>
arsitektur@uii.ac.id</div>"""

html = src.read_text(encoding="utf-8")
html = html.replace("</div></header>", FT + "</div></header>", 1)
if 'id="nav-kiri"' not in html:
    html = html.replace("</head>", CSS + "</head>", 1)
html = html.replace("</body>", JS + "</body>", 1)
out.write_text(html, encoding="utf-8")
print("tulis", out.name, len(html.encode("utf-8")), "bytes")
