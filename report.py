"""Build a portable research report without remote dependencies."""
import json
import math
from pathlib import Path

CONFIG = {'title': 'Fintech course navigator', 'description': 'Locate notebook, Python and SQL practice material by module in the original course archive.', 'source': '01-Lesson-Plans in the Rutgers course archive. Counts describe files, including instructor material and student exercises.', 'method': 'Count source files by module, excluding hidden files and generated caches. A solved and unsolved copy count separately. See the linked module index for navigation.', 'entry': 'FinTech_and_Me.md', 'headers': ['Module', 'Notebooks', 'Python', 'SQL', 'Total'], 'axis': 4, 'accent': '#792138'}


def validate(rows):
    if not rows:
        raise ValueError("Empty dataset")
    for row in rows:
        if len(row) != len(CONFIG['headers']) or not str(row[0]):
            raise ValueError("Unexpected row shape")
        if not all(isinstance(v, (float, int)) and math.isfinite(v) for v in row[1:]):
            raise ValueError("Expected finite measurements")


def publish(rows):
    validate(rows)
    target = Path(__file__).parent / 'docs' / 'index.html'
    payload = json.dumps(dict(CONFIG, rows=rows), ensure_ascii=False, allow_nan=False).replace('<', r'\u003c')
    target.write_text(PAGE.replace('/*DATA*/', payload), encoding='utf-8')
    print(f"Built {len(rows)} rows in docs/index.html")


PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Research notes</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f4f6f8;color:#12243a;font:15px/1.55 system-ui;font-variant-numeric:tabular-nums}
main{width:min(1100px,93%);margin:auto;padding:30px 0}header{background:var(--accent);color:white;border-radius:20px;padding:30px}
h1{font-size:clamp(28px,4vw,48px);line-height:1.13;margin:10px 0;letter-spacing:-.04em}
h2,p{margin:6px 0}h2{font-size:19px}small{letter-spacing:1px;text-transform:uppercase;font-weight:650}
section,details{background:white;border:1px solid #dce3ec;border-radius:16px;padding:20px;margin-top:16px;min-width:0}
.line{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}
button,select,input{font:inherit;font-size:14px;border:1px solid #c4d0db;background:white;border-radius:8px;padding:9px;color:inherit;max-width:100%}
select,button,summary{cursor:pointer}button{color:var(--accent);font-weight:650}
#chart{display:grid;gap:8px;margin-top:20px}#chart div{display:grid;grid-template-columns:minmax(80px,26%) 1fr 96px;align-items:center;gap:8px;font-size:13px}
i{display:block;background:var(--accent);height:15px;border-radius:3px}b{text-align:right}
.neg{background:#c3593a}.scroll{overflow:auto;max-height:480px}table{width:100%;white-space:nowrap;border-collapse:collapse;text-align:right;margin-top:12px;font-size:14px}
th,td{padding:10px;border-bottom:1px solid #e4ebef}th{position:sticky;top:0;background:#edf3f5}th:first-child,td:first-child{text-align:left}
p.note{color:#506174;font-size:13px;margin-top:12px}#caption{font-size:13px;color:#546679}
</style></head><body><main>
<header><small>DDEEEVV · Research notebook</small><h1></h1><p id="intro"></p></header>
<section><div class="line"><h2>Compare results</h2><select aria-label="Metric" id="metric"></select></div>
<p id="caption"></p><div id="chart"></div><p class="note">Bar length shows magnitude. Negative values appear in orange.</p></section>
<section><div class="line"><h2 id="count"></h2><input type="search" aria-label="Filter rows" placeholder="Filter rows" id="search"><button id="export">Export CSV ↓</button></div>
<div class="scroll"><table><thead></thead><tbody></tbody></table></div></section>
<section><h2>How to interpret the results</h2><p id="method"></p><p class="note" id="source"></p></section>
</main><script>
const data=/*DATA*/, get=id=>document.getElementById(id)
const fmt=n=>typeof n==='number'?n.toLocaleString('en-US',{maximumFractionDigits:4}):n
document.documentElement.style.setProperty('--accent',data.accent)
document.title=document.querySelector('h1').textContent=data.title
get('intro').textContent=data.description
get('method').textContent=data.method
get('source').textContent=data.source.replace(/\[([^\]]+)\]\([^)]+\)/g,'$1')
const metric=get('metric')
data.headers.slice(1).forEach((s,i)=>metric.add(new Option(s,i+1)))
metric.value=data.axis
function cell(tag,text){const el=document.createElement(tag);el.textContent=text;return el}
let shown
function render(){
 const i=Number(metric.value)
 shown=data.rows.filter(r=>String(r[0]).toLowerCase().includes(get('search').value.trim().toLowerCase()))
 const rank=shown.slice().sort((a,b)=>Math.abs(b[i])-Math.abs(a[i])).slice(0,12)
 const max=Math.max(...rank.map(r=>Math.abs(r[i])),1e-12)
 get('caption').textContent=rank.length?'Largest '+rank.length+' by absolute '+data.headers[i].toLowerCase():'No matching results'
 get('chart').replaceChildren(...rank.map(r=>{
  const line=document.createElement('div'),bar=document.createElement('i')
  bar.style.width=100*Math.abs(r[i])/max+'%'
  if(r[i]<0)bar.className='neg'
  line.append(cell('span',r[0]),bar,cell('b',fmt(r[i])))
  return line
 }))
 get('count').textContent=shown.length+' results'
 const head=document.createElement('tr')
 head.append(...data.headers.map(h=>cell('th',h)))
 document.querySelector('thead').replaceChildren(head)
 document.querySelector('tbody').replaceChildren(...shown.map(r=>{
  const tr=document.createElement('tr');tr.append(...r.map(x=>cell('td',fmt(x))));return tr
 }))
}
metric.onchange=render
get('search').oninput=render
get('export').onclick=()=>{
 const quote=v=>'"'+String(v).replaceAll('"','""')+'"'
 const text=[data.headers,...shown].map(r=>r.map(quote).join(',')).join('\\n')
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text],{type:'text/csv'}));a.download='results.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),500)
}
render()
</script></body></html>"""
