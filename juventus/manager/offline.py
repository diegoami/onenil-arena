import sys, base64, zipfile
from pathlib import Path
import re, json, os, csv

root = Path("season1")
F = list(csv.DictReader(open(root / "data/fixtures.csv")))


def write(p, s):
    p.write_text(s)


downloads = ""
import markdown
from PIL import Image

files = {str(p.relative_to(root)): p for p in root.rglob("*") if p.is_file()}
pages = {}
assets = {}
for name, p in files.items():
    if p.suffix == ".md" and p.parent == root and name != "verification.md":
        s = p.read_text()
        for ref in re.findall(r"\]\(([^)]+)\)", s):
            assert ref.startswith("https://") or ref in files, ref
        html = markdown.markdown(s, extensions=["tables", "fenced_code"])
        pages[name] = html.replace("<table>", '<div class="scroll"><table>').replace(
            "</table>", "</table></div>"
        )
    elif name.startswith(("shots/", "data/")):
        assert p.suffix in (".csv", ".jsonl", ".png", ".py", ".rs", ".toml", ".lock")
        if p.suffix == ".png":
            Image.open(p).verify()
        if name in ["data/pages.jsonl", "data/events.jsonl", "data/week.jsonl"]:
            continue
        if p.suffix == ".jsonl":
            continue
        assets[name] = base64.b64encode(p.read_bytes()).decode()
doc = """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Juventus · 1994/95</title>
<style>
*{box-sizing:border-box}body{margin:0;color:#142748;background:#f7f6f1;font:17px/1.6 system-ui}a{color:#144fa1;text-underline-offset:3px}nav{background:#18181b;border-top:5px solid #e5ba39;color:white;display:flex;align-items:center;gap:15px;flex-wrap:wrap;padding:12px 4%;position:sticky;top:0;z-index:1;font-size:15px}nav a{color:white}nav strong{letter-spacing:2px}select,input{font:inherit;padding:5px;max-width:230px;border:0;border-radius:4px}main{max-width:1100px;margin:auto;padding:2vw 4vw 10vh}h1{font:700 clamp(34px,5vw,62px)/1.13 Georgia;letter-spacing:-1px}h2{border-top:3px solid #bf9a2c;padding-top:16px;margin-top:45px}img{width:min(100%,850px);display:block;cursor:zoom-in;image-rendering:pixelated}p,li{max-width:850px}.scroll{overflow:auto}table{border-collapse:collapse;font-size:14px;width:100%;background:white}th,td{text-align:left;padding:10px;vertical-align:top;border-bottom:1px solid #dae1eb}th{background:#193965;color:white}tr:nth-child(even){background:#edf1f7}tr:hover{background:#ffe5d9}pre{overflow:auto}dialog{border:none;background:#132747;max-width:98vw;padding:10px;color:white}dialog::backdrop{background:#051325dc}dialog img{width:min(93vw,1440px);max-height:85vh;object-fit:contain;cursor:zoom-out}button{cursor:pointer}#found{margin:auto;max-width:920px;padding:8px}#found:empty{display:none}
</style>
<nav><strong>JUV / 95</strong><a href="#README.md">Season</a><a href="#club.md">Club</a><a href="#tactics.md">Tactics</a><a href="#method.md">Evidence</a><select aria-label="Week" id="week"></select><input id="query" placeholder="Find a week or player" type="search" aria-label="Search"></nav>
<div id="found"></div><main></main><dialog>Click to close<img alt="Enlarged frame"></dialog><script>
const pages=PAGES,files=ASSETS,titles=TITLES;
const $=s=>document.querySelector(s), main=$('main'),box=$('dialog'),week=$('#week'),q=$('#query'),found=$('#found');
week.add(new Option('Jump to week',''));
for(const [id,title] of Object.entries(titles))week.add(new Option(title,id));
week.onchange=()=>{if(week.value)location.hash=week.value};
const png=id=>'data:image/png;base64,'+files[id];
function draw(){
 const id=location.hash.slice(1)||'README.md';main.innerHTML=pages[id]||pages['README.md'];week.value=titles[id]?id:'';q.value='';found.innerHTML='';
 for(const im of main.querySelectorAll('img')){im.loading='lazy';im.src=png(im.getAttribute('src'))}
 for(const a of main.querySelectorAll('a')){let k=a.getAttribute('href');if(pages[k])a.href='#'+k;else if(files[k]){if(k.endsWith('.png')){a.href='#';a.onclick=e=>{e.preventDefault();zoom(png(k))}}else{a.href='data:application/octet-stream;base64,'+files[k];a.download=k.split('/').pop()}}}
 window.scrollTo(0,0)
}
function zoom(src){box.querySelector('img').src=src;box.showModal()}
main.onclick=e=>{if(e.target.tagName=='IMG')zoom(e.target.src)};box.onclick=()=>box.close();
q.oninput=()=>{const v=q.value.trim().toLowerCase();found.replaceChildren();if(!v)return;for(const [k,t] of Object.entries(titles)){if((t+pages[k].replace(/<[^>]+>/g,' ')).toLowerCase().includes(v)){let a=document.createElement('a');a.textContent=t+' · ';a.href='#'+k;found.append(a)}}if(!found.children.length)found.textContent='No matching week'};
onhashchange=draw;draw();
</script></html>"""


def js(o):
    return json.dumps(o).replace("</", "<\\/")


doc = (
    doc.replace(
        "PAGES",
        js(
            {
                k: v.replace('src="shots/', 'data-frame="shots/')
                for k, v in pages.items()
            }
        ),
    )
    .replace("im.getAttribute('src')", "im.getAttribute('data-frame')")
    .replace(
        "TITLES",
        js(
            {
                f["report"]: str(f["week"]).zfill(2)
                + " · "
                + (f["opponent"] or "Club business")
                for f in F
            }
        ),
    )
    .replace("ASSETS", js(assets))
)
write(Path("Juventus-1994-95.html"), doc)
with zipfile.ZipFile("Juventus-1994-95.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for k, p in files.items():
        z.write(p, "season1/" + k)
with zipfile.ZipFile("Juventus-1994-95.zip", "a", zipfile.ZIP_DEFLATED) as z:
    for p in Path("manager").glob("*"):
        if p.suffix in (".md", ".py", ".rs", ".json"):
            z.write(p, str(p))
