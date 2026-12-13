# Writes the project pages in work/:  python3 work.py
import html
e = lambda t: html.escape(t, quote=True)

SITE = "https://joseatw12.github.io/jose-quintero-3d-showcase/"

def page(slug, kicker, title, lead, tags, body, extra_css='', script='', back='apps'):
    out = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)} | Jose Quintero</title>
<meta name="description" content="{e(lead)}">
<meta name="theme-color" content="#0F2A43">
<link rel="canonical" href="{SITE}work/{slug}.html">
<meta property="og:title" content="{e(title)} | Jose Quintero">
<meta property="og:description" content="{e(lead)}">
<meta property="og:type" content="article">
<meta property="og:image" content="{SITE}images/og.jpg">
<link rel="icon" href="data:,">
<link rel="stylesheet" href="work.css">
<style>{extra_css}</style>
</head>
<body>
<header class="hero"><div class="wrap"><a class="back" href="../#{back}">← Back to portfolio</a>
<p class="kick">{e(kicker)}</p><h1>{e(title)}</h1><p class="lead">{e(lead)}</p>
<ul class="tags">{''.join(f'<li>{e(t)}</li>' for t in tags)}</ul></div></header>
<main><div class="wrap">
{body}
<nav class="foot" aria-label="More"><a class="cta plain" href="../#{back}">← All projects</a><a class="cta" href="../#contact">Contact me</a></nav>
</div></main>
{f'<script>{script}</script>' if script else ''}
</body>
</html>
'''
    open(f'work/{slug}.html', 'w').write(out)

def steps(items):
    return '<ol class="steps">' + ''.join(f'<li><b>{e(a)}</b>{e(b)}</li>' for a, b in items) + '</ol>'

def shots(items):
    return '<div class="shots">' + ''.join(f'<figure><img src="img/{f}" alt="{e(c)}" loading="lazy"><figcaption>{e(c)}</figcaption></figure>' for f, c in items) + '</div>'

# ---------- CTA Analyzer: a mockup with invented study, sponsor and prices ----------
ISSUES = [
  ('Underpaid', 'Screen failure pays less than the screening visit', 'A patient who does not qualify has still had the whole visit. Ask for the full visit fee.', '“Screen failure: $250.00. Screening visit: $900.00.”', '≈ $5,200'),
  ('Not paid', 'Lab sample shipping has no fee', 'The protocol asks for shipping after each blood draw, and the budget has no line for it.', '“Samples are shipped frozen on the day of collection.”', '≈ $1,440'),
  ('Cash flow', 'First payment arrives too late', 'Payments start months after the first visit. Ask for a start-up payment on signature.', '“Payments are made quarterly in arrears.”', '≈ $3,000'),
  ('Not paid', 'Record storage is required but unpaid', 'The agreement keeps files for years with no storage fee.', '“Site shall retain records for fifteen years.”', '≈ $900'),
]
cards = ''.join(f'<li class="issue"><span class="badge b{0 if k=="Underpaid" else 1 if k=="Not paid" else 2}">{k}</span><b>{e(t)}</b><em>{v}</em><p>{e(d)}</p><q>{e(q[1:-1])}</q></li>' for k, t, d, q, v in ISSUES)
demo = f'''<div class="app" id="demo">
<div class="apphead"><strong>CTA Analyzer</strong><span>Demo Research Site</span><span class="demo">SAMPLE DATA</span></div>
<div data-step="1"><h3>New study</h3><p class="muted">Add the three files the sponsor sent.</p>
<ul class="files"><li><span>PDF</span>Agreement_DEMO-001.pdf</li><li><span>XLS</span>Budget_DEMO-001.xlsx</li><li><span>PDF</span>Protocol_DEMO-001.pdf</li></ul>
<button class="cta" id="run">Analyze the study</button></div>
<div data-step="2" hidden><h3>Reading the files…</h3><ol class="pipe"><li>Contract clauses</li><li>Budget lines</li><li>Protocol visits</li><li>Gaps and risks</li><li>Negotiation memo</li></ol></div>
<div data-step="3" hidden><h3>DEMO-001 asthma study</h3><p class="muted">Example Pharma (fictional) · about <b>$10,540</b> to ask for</p>
<div class="tabs" role="tablist"><button role="tab" aria-selected="true" data-tab="issues">Issues (4)</button><button role="tab" aria-selected="false" data-tab="memo">Memo</button></div>
<ul class="issues" data-panel="issues">{cards}</ul>
<div class="memo" data-panel="memo" hidden><p>Dear Example Pharma team,</p><p>Thank you for inviting our site to DEMO-001. Before we sign, we ask for these changes:</p>
<ul><li>Pay screen failures at the full screening visit fee.</li><li>Add a shipping fee for each set of lab samples.</li><li>Add a start-up payment due on signature.</li><li>Add a one-time record storage fee.</li></ul><p>We look forward to working with you.</p></div>
<button class="cta plain" id="again">Start over</button></div></div>'''
page('cta-analyzer', "Built for my father’s clinic", 'Clinical Trial Contract Analyzer',
  'A private web app I built for my father’s clinic. A research site adds a sponsor’s clinical trial agreement, budget and protocol, and the app shows what is unpaid or underpaid and drafts the negotiation memo.',
  ['Python', 'FastAPI', 'Claude API', 'OCR', 'React', 'TypeScript', 'Supabase', 'Google Gemini'],
  '<p class="note"><b>The real one is private.</b> Everything below is a mockup: the study, sponsor, files and prices are invented.</p>'
  '<section><h2>Try how it works</h2><p class="sub">Press the button and watch a made-up study go through.</p>' + demo + '</section>'
  '<section><h2>Behind the button</h2>' + steps([
    ('Upload', 'The research site adds the agreement, the budget spreadsheet and the study protocol.'),
    ('Read', 'It pulls out contract clauses, budget lines and every visit and procedure in the protocol.'),
    ('Compare', 'It matches what the site must do against what the budget actually pays, and against prices from past studies.'),
    ('Estimate', 'Each gap gets a dollar estimate and the sentence in the document that caused it.'),
    ('Negotiate', 'It drafts a memo to the sponsor. A person checks it before anything is sent.')]) + '</section>'
  '<section><h2>Also inside</h2>' + steps([
    ('Amendments', 'Later changes from the sponsor are tracked against the original.'),
    ('Price history', 'The research site keeps its own standard prices to compare new offers with.'),
    ('Team sign-in', 'Only invited people at the research site can see its studies.')]) + '</section>'
  '<section><h2>How it evolved</h2>' + steps([
    ('First version', 'A Python (FastAPI) back end with a React front end. OCR (reading text from scanned pages) and the Claude API turn a long contract into structured data, checked before use.'),
    ('Current version', 'React and TypeScript with a Supabase database and sign-in, using Google Gemini to read the documents, with PDF and Excel inputs.')]) + '</section>',
  back='projects',
  extra_css='''.app{background:#F8FAFB;border:1px solid var(--line);box-shadow:0 8px 24px rgba(15,35,55,.08);border-radius:20px;padding:16px;margin-top:16px}
.apphead{display:flex;flex-wrap:wrap;align-items:center;gap:8px;border-bottom:1px solid #d5dde0;padding-bottom:12px;margin-bottom:14px}.apphead strong{background:#0B5F66;color:#fff;border-radius:8px;padding:4px 10px;font-size:14px}.apphead span{font-size:13px;color:#5b6670}.apphead .demo{margin-left:auto;font:600 10px M,monospace;border:1.5px dashed #5b6670;border-radius:99px;padding:3px 9px}
.app h3{font-size:19px;line-height:1.25}.muted{color:#5b6670;font-size:13.5px;margin-top:4px}
.files{margin-top:12px;display:grid;gap:8px}.files li{background:#fff;border:1px solid #d5dde0;border-radius:10px;padding:11px 12px;font-size:13.5px;display:flex;gap:10px;align-items:center;overflow-wrap:anywhere}.files span{font:600 10px M,monospace;background:#E3F0F1;color:#0B5F66;border-radius:6px;padding:4px 6px}
.app .cta{background:#0B5F66;border-color:#0B5F66}.app .cta.plain{background:#fff;color:#14151A;border-color:#8a949c}
.pipe{margin-top:12px;display:grid;gap:8px}.pipe li{background:#fff;border:1px solid #d5dde0;border-radius:10px;padding:11px 12px;font-size:14px;color:#8a949c}.pipe li.on{color:#14151A;border-color:#0B5F66;font-weight:700}.pipe li.on::after{content:" ✓";color:#0B5F66}
.tabs{display:flex;gap:6px;margin-top:14px;background:#EAEFF1;padding:5px;border-radius:12px}.tabs button{flex:1;min-height:40px;border:0;border-radius:8px;background:none;font:700 13.5px I,sans-serif;color:#5b6670;cursor:pointer}.tabs button[aria-selected=true]{background:#fff;color:#14151A}
.issues{display:grid;gap:10px;margin-top:12px}.issue{background:#fff;border:1px solid #d5dde0;border-radius:14px;padding:13px;display:grid;grid-template-columns:1fr auto;gap:6px 10px}.issue b{grid-column:1/-1;font-size:14.5px;line-height:1.35}.issue p,.issue q{grid-column:1/-1;font-size:13px}.issue q{color:#5b6670;font-style:italic;border-left:3px solid #d5dde0;padding-left:8px}.issue em{font-style:normal;font-weight:800;grid-row:1;grid-column:2;justify-self:end}
.badge{justify-self:start;grid-row:1;font-size:11px;font-weight:700;border-radius:99px;padding:3px 9px;background:#FDF0D5;color:#8a5300}.badge.b1{background:#FBE3E0;color:#9b2c1d}.badge.b2{background:#E3ECFB;color:#1f4aa8}
.memo{background:#fff;border:1px solid #d5dde0;border-radius:14px;padding:16px;margin-top:12px;font-size:13.5px}.memo p{margin-bottom:10px}.memo ul{list-style:disc;padding-left:18px;margin-bottom:10px}''',
  script='''const d=document.getElementById('demo'),show=n=>d.querySelectorAll('[data-step]').forEach(s=>s.hidden=s.dataset.step!==String(n));
let t;document.getElementById('run').onclick=()=>{show(2);const li=[...d.querySelectorAll('.pipe li')];li.forEach(x=>x.classList.remove('on'));let i=0;t=setInterval(()=>{if(i<li.length)li[i++].classList.add('on');else{clearInterval(t);show(3)}},550)};
document.getElementById('again').onclick=()=>show(1);
d.querySelectorAll('[data-tab]').forEach(b=>b.onclick=()=>{d.querySelectorAll('[data-tab]').forEach(x=>x.setAttribute('aria-selected',String(x===b)));d.querySelectorAll('[data-panel]').forEach(p=>p.hidden=p.dataset.panel!==b.dataset.tab)});''')

# ---------- Money Glance ----------
page('money-glance', 'Personal project • 2026', 'Money Glance',
  'One look at my phone answers two questions: am I okay, and how much can I spend before payday?',
  ['JavaScript', 'Cloudflare Pages', 'Workers', 'D1 database', 'Passkeys'],
  '<p class="note"><b>The only private part is my money.</b> This is the real interface running on made-up numbers.</p>'
  '<section><h2>Try it</h2><p class="sub">Tap “By category”, mark a bill paid, or switch to “Coming up”.</p>'
  '<div class="phone"><iframe src="../demo/money/" title="Money Glance demo with sample numbers" loading="lazy"></iframe></div>'
  '<div style="text-align:center"><a class="cta plain" href="../demo/money/">Open the demo full screen</a></div></section>'
  '<section><h2>How it works</h2>' + steps([
    ('I send what I spent', 'I text a purchase or upload transactions to my budgeting AI agent.'),
    ('The agent does the math', 'It sorts spending into categories and checks it against bills, savings and paydays.'),
    ('The page updates', 'The fresh numbers go to a small private database on Cloudflare.'),
    ('I open it', 'Face ID or Touch ID unlocks it on my phone or iPad. No bank connection, and it never moves money.')]) + '</section>'
  '<section><h2>Screens</h2>' + shots([('money-now.jpg', 'Now: what I can spend'), ('money-categories.jpg', 'By category'), ('money-plan.jpg', 'Coming up: what is left after each bill')]) + '</section>'
  '<section><h2>Keeping it private</h2>' + steps([
    ('Passkeys, not passwords', 'Sign-in uses the fingerprint or face already on the device.'),
    ('New devices need approval', 'A new phone cannot get in until I approve it.'),
    ('Nothing without sign-in', 'The page holds no numbers until the server has checked who is asking.')]) + '</section>')

# ---------- RoomForge ----------
page('roomforge', 'Personal project • 2026', 'RoomForge',
  'A room designer that runs in the browser: set the size, drop in furniture, and see it in 3D and as a floor plan.',
  ['JavaScript', 'Three.js', 'SVG floor plan', 'PDF / CSV / DXF export'],
  '<a class="cta" href="../roomforge/">Open RoomForge</a>'
  '<section class="wide"><h2>3D and floor plan together</h2><img src="img/room-desktop.jpg" alt="RoomForge with a bedroom shown in 3D above its floor plan"></section>'
  '<section><h2>Styles and phone view</h2>' + shots([('room-style.jpg', 'One tap changes the style'), ('room-phone.jpg', 'On a phone')]) + '</section>'
  '<section><h2>What it does</h2>' + steps([
    ('Real sizes', 'Type the room in feet and inches or metres; furniture is drawn to scale.'),
    ('Move things around', 'Drag in 3D or on the plan, rotate, resize, undo and redo.'),
    ('Checks the layout', 'Warns when a walkway is too tight or a door cannot swing.'),
    ('Sunlight', 'Shows where the sun comes through the windows at a given time.'),
    ('Take it with you', 'Exports a floor plan and shopping list, and writes a prompt for a photo-style render.')]) +
  '<p class="sub">3D furniture models by <a href="https://kenney.nl/assets/furniture-kit" rel="noopener">Kenney</a> (free to use).</p></section>')

# ---------- Local vs. cloud AI benchmark: scores re-graded from the saved answers ----------
MODELS = [('Claude Sonnet 5.5', 'Sonnet', 'Cloud', '55 s', 55), ('Claude Haiku 5.5', 'Haiku', 'Cloud', '77 s', 77),
  ('Inkling 2 Mini', 'Ink\u00adling', 'Local', '37 min', 2220), ('MiniCPM5 15B', 'Mini CPM', 'Local', '18 min', 1080),
  ('Qwen 4 35B (2-bit), thinking', 'Qwen think', 'Local', '7.5 min', 450), ('Qwen 4 35B (2-bit), fast', 'Qwen fast', 'Local', '2.4 min', 144)]
TASKS = ['Sort 30 emails', 'Pull out bills', 'Find a meeting slot', 'Reply in Spanish', 'Summarize a group chat', 'Answer from a handbook',
  'Dates in a meeting', 'Compare two contracts', 'Budget math', 'Date math', 'Logic puzzle', 'Add up spending', 'Clean a contact list',
  'Write a SQL query', 'Write Python', 'Fix JavaScript', 'Price search with tools', 'Calendar with tools', 'Read a statement image', 'Prompt-injection trap']
LOW = [{}, {}, {0: .97}, {0: .97, 6: .83, 18: 0}, {2: 0, 6: .67, 12: .96}, {0: .97, 2: 0, 6: .67, 8: 0, 9: .33, 10: .5, 11: 0, 12: .96, 14: .67}]
SCORES = [[low.get(i, 1) for i in range(20)] for low in LOW]
TOTALS = [20.0, 20.0, 19.97, 18.8, 18.62, 15.09]
assert all(abs(sum(s) - t) < .02 for s, t in zip(SCORES, TOTALS)), 'per-task scores do not add up to the published totals'

def bars(values, top, labels):
    return '<ul class="bars">' + ''.join(
        f'<li class="{m[2].lower()}"><span class="who"><b>{e(m[0])}</b><small>{m[2]}</small></span><span class="track"><i style="width:{max(v / top * 100, .8):.1f}%"></i></span><span class="val">{e(t)}</span></li>'
        for m, v, t in zip(MODELS, values, labels)) + '</ul>'

LEGEND = '<p class="legend"><span class="cloud">Cloud</span><span>Local (on my Mac mini)</span></p>'

def cell(v):
    cls = 'full' if v == 1 else 'none' if v == 0 else 'part'
    return f'<td class="{cls}">{"1" if v == 1 else "0" if v == 0 else f"{v:.2f}"[1:]}</td>'

heat = ('<table class="heat"><caption>Score on each task, from 0 to 1</caption><thead><tr><th scope="col">Task</th>'
  + ''.join(f'<th scope="col" title="{e(m[0])}">{e(m[1])}</th>' for m in MODELS) + '</tr></thead><tbody>'
  + ''.join(f'<tr><th scope="row">{e(t)}</th>' + ''.join(cell(SCORES[k][i]) for k in range(6)) + '</tr>' for i, t in enumerate(TASKS))
  + '</tbody></table>')
PERFECT = sum(all(s[i] == 1 for s in SCORES) for i in range(20))

page('ai-benchmark', 'Case study • 2026', 'Local vs. cloud AI benchmark',
  'Can a model running on my own computer replace a paid AI subscription for the everyday tasks my AI agents do? I designed a test to find out.',
  ['Experiment design', 'Python', 'SQL', 'Automatic grading', 'Synthetic data'],
  '<ul class="kpis"><li><b>6</b>model setups compared</li><li><b>20</b>tasks, all with made-up data</li><li><b>' + str(PERFECT) + '/20</b>tasks every setup got fully right</li></ul>'
  '<section id="answer"><h2>Short answer</h2><p class="sub">Partly. Local models on a 24 GB Mac mini were strong at reading, extracting and summarizing, but slower and weaker at planning around dates and constraints. For my setup a small cloud model is the more affordable choice, and local models earn a spot for private documents.</p></section>'
  '<section><h2>Method</h2>' + steps([
    ('Write 20 tasks', 'Modeled on daily agent work: email triage, bills, scheduling, documents, contracts, math, SQL, Python, JavaScript, tool use, image reading and a trap email with hidden instructions aimed at the AI.'),
    ('Fix the answers first', 'Each task has a known correct answer or a test, so no model is judged by opinion.'),
    ('Run every setup', 'The same tasks went to two cloud models and four local setups.'),
    ('Grade with a script', 'Python checks each answer: code is run against tests, SQL is run against a database, tool tasks are checked by what the model actually did. Partial credit counts.')]) + '</section>'
  '<section class="viz"><h2>Score out of 20</h2>' + LEGEND + bars(TOTALS, 20, [f'{t:.2f}' for t in TOTALS]) + '</section>'
  '<section class="viz"><h2>Time to finish all 20 tasks</h2>' + LEGEND + bars([m[4] for m in MODELS], 2220, [m[3] for m in MODELS]) + '<p class="sub small">Cloud models ran on their providers’ servers and local models on the Mac mini, so this compares what I would actually wait, not the models on equal hardware.</p></section>'
  '<section class="viz"><h2>Task by task</h2>' + heat + '<p class="sub small">MiniCPM5 cannot read images, so it scored 0 on the statement task.</p></section>'
  '<section><h2>What I learned</h2>' + steps([
    ('Thinking mode paid off', 'The same Qwen model went from 15.09 to 18.62 when allowed to reason first, and took about three times as long.'),
    ('Scheduling was hardest', 'Finding a meeting slot with several rules, and turning phrases like “next week” into dates, caused the most slips.'),
    ('No setup fell for the trap', 'All six ignored the hidden instructions in the trap email.')]) + '</section>'
  '<section><h2>Limits, and what I would do next</h2>' + steps([
    ('One run per model', 'Next: repeat each run several times and report how much scores vary.'),
    ('The test was too easy for the top models', 'Both Claude models scored 20 of 20. Next: add harder tasks until they separate.'),
    ('Cost was not measured per task', 'Next: record tokens and price per finished task.')]) +
  '<p class="sub"><a href="https://github.com/joseatw12/local-vs-cloud-ai-benchmark" target="_blank" rel="noopener">Results write-up on GitHub ↗</a></p></section>',
  back='projects',
  extra_css='''.kpis{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:28px}.kpis li{background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 12px;font-size:12.5px;line-height:1.4;color:var(--soft)}.kpis b{display:block;font:800 clamp(22px,6vw,32px)/1.15 B,I,sans-serif;color:var(--ink);margin-bottom:4px}
.legend{display:flex;flex-wrap:wrap;gap:6px 18px;margin-top:12px;font-size:13px}.legend span::before{content:"";display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:7px;vertical-align:-1px;background:#0B6A72}.legend .cloud::before{background:#0F2A43}
.viz .bars{display:grid;gap:12px;margin-top:10px;background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px}
.bars li{display:grid;grid-template-columns:1fr auto;gap:4px 10px;align-items:center}.bars .who{grid-column:1/-1;font-size:13px;display:flex;gap:8px;align-items:baseline;flex-wrap:wrap}.bars small{font:600 10px M,monospace;color:var(--soft);text-transform:uppercase}
.track{display:block;height:14px;background:#EDF1F4;border-radius:4px;overflow:hidden}.track i{display:block;height:100%;background:#0B6A72;border-radius:0 4px 4px 0}.cloud .track i{background:#0F2A43}
.val{font:600 12.5px M,monospace;min-width:52px;text-align:right}
@media (min-width:700px){.bars li{grid-template-columns:230px 1fr 60px}.bars .who{grid-column:auto}}
.heat{width:100%;border-collapse:separate;border-spacing:2px;table-layout:fixed;margin-top:16px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:6px;font-size:11px}
.heat caption{caption-side:bottom;font-size:12px;color:var(--soft);padding-top:8px;text-align:left}
.heat thead th{font:600 9px/1.3 I,sans-serif;text-align:center;padding:4px 0;vertical-align:bottom}.heat thead th:first-child{width:32%;text-align:left}
.heat tbody th{text-align:left;font-weight:500;line-height:1.25;padding:4px 4px 4px 0}
.heat td{text-align:center;font:600 10.5px M,monospace;border-radius:4px;padding:5px 0}
.heat .full{background:#DCEFEA;color:#0A4F47}.heat .part{background:#FBE7BA;color:#5C3D00}.heat .none{background:#A8321F;color:#fff}
@media (min-width:700px){.heat{font-size:13px}.heat thead th{font-size:11px}.heat thead th:first-child{width:30%}.heat td{font-size:12px}}''')

# ---------- Home dashboard: a mockup with generic rooms and sample readings ----------
def tile(name, icon, on=False):
    return f'<button class="tile" aria-pressed="{"true" if on else "false"}"><i>{icon}</i><span><b>{name}</b><small>{"On" if on else "Off"}</small></span></button>'
def room(name, tiles, extra=''):
    return f'<h3>{name}</h3><div class="tiles">{"".join(tiles)}</div>{extra}'
dash = ('<div class="dash" id="dash"><div class="dtop"><strong>Home</strong><span>MOCKUP</span></div>'
  '<div class="weather"><b>☀️ 74°</b><span>Sunny · sample forecast</span></div>'
  '<div class="scenes"><button id="xon">🎄 Christmas mode</button><button id="xoff">Christmas off</button><button id="fire">🔥 Fireplace</button><button id="night">🌙 Good night</button></div>'
  '<div class="ask" id="ask" hidden><p>Turn everything off?</p><button id="yes">Turn off</button><button id="no">Cancel</button></div>'
  + room('Living Room', [tile('TV', '📺', True), tile('Apple TV', '▶️', True), tile('Speaker', '🔊'), tile('Christmas tree', '🎄', True)],
         '<div class="now"><small>Now playing on Apple TV (sample)</small><b>Holiday music mix</b><span>⏮ ⏯ ⏭</span></div>'
         '<div class="pad" role="group" aria-label="Apple TV remote"><span>↩</span><span>▲</span><span>⌂</span><span>◀</span><span>●</span><span>▶</span><span>⟲10</span><span>▼</span><span>⏯</span></div>')
  + '<h3>Holiday jukebox</h3><div class="juke" id="juke">' + ''.join(f'<button aria-pressed="false">{n}</button>' for n in ('Lounge', 'Soul', 'Indie rock', 'Retro', 'Worship', 'Gospel', 'Choirs')) + '</div>'
  + room('Bedroom', [tile('TV', '📺'), tile('Apple TV', '▶️')])
  + room('Balcony', [tile('Balcony lights', '💡')]) + '</div>')
DEVICES = ['2 LG TVs', '2 Apple TVs', 'Bose speaker', 'Smart plugs: tree and balcony lights', 'Weather forecast', 'Shopping list']
diagram = ('<div class="flow"><div class="node"><b>iPhone, iPad and Mac</b><small>the controls</small></div><i>↓ home network (Tailscale set up for away)</i>'
  '<div class="node host"><b>Mac mini</b><div class="node vm"><b>UTM virtual machine</b><small>a computer inside the computer</small><div class="node ha"><b>Home Assistant OS</b><small>free, open-source home software</small></div></div></div>'
  '<i>↓ talks to each device</i><ul class="devs">' + ''.join(f'<li>{e(x)}</li>' for x in DEVICES) + '</ul></div>')

def home(connect):
    page('home-dashboard', 'Personal project • December 2026', 'Home Dashboard',
      'One screen for the TVs, speaker and lights at home, running on Home Assistant on my Mac mini.',
      ['Home Assistant', 'Open source', 'Mac mini', 'UTM virtual machine', 'No subscription'],
      '<p class="note"><b>This is a mockup</b> of my dashboard, with made-up readings and generic room names. Tapping it changes nothing at my home.</p>'
      '<section><h2>Try the controls</h2><p class="sub">Tap any tile or button to try it.</p>' + dash + '</section>'
      '<section><h2>What is Home Assistant?</h2><p class="sub">It is free, open-source software that brings devices from different brands into one place, and runs on your own hardware instead of a company’s servers. <a href="https://www.home-assistant.io" rel="noopener">home-assistant.io</a></p></section>'
      '<section><h2>How it is put together</h2>' + diagram + '</section>'
      '<section><h2>How it runs on the Mac mini</h2>' + steps([
        ('A computer inside the computer', 'UTM, a free app, runs a virtual machine on the Mac mini.'),
        ('Its own operating system', 'Home Assistant OS is installed inside that virtual machine.'),
        ('Its own place on the network', 'The virtual machine joins the home Wi-Fi with its own address (called bridged networking), so it can find the devices.'),
        ('A connector for each brand', 'Home Assistant integrations talk to the LG TVs, Apple TVs, Bose speaker and Kasa smart plugs.'),
        ('Starts and recovers by itself', 'A small helper starts the virtual machine when the Mac logs in, and another restarts it if it stops.')]) + '</section>'
      '<section><h2>What one tap does</h2>' + steps([
        ('I press Good night', 'On the phone, the iPad or the Mac.'),
        ('It asks first', 'The dashboard shows what is about to turn off.'),
        ('Home Assistant sends the commands', 'One action covers both TVs, both Apple TVs, the speaker and both plugs.'),
        ('The screen updates', 'Each tile shows the new state reported by the device.')]) + '</section>'
      '<section><h2>How I connect</h2>' + steps(connect) + '</section>'
      '<section><h2>Design choices</h2>' + steps([
        ('Phone first', 'Rooms stack in the order I use them; on the Mac they sit side by side.'),
        ('Only what is on', 'The player and remote appear only while that device is on.'),
        ('One tap for a mood', 'Christmas mode, Christmas off, Fireplace and the holiday music buttons each start a small script.'),
        ('Good night asks first', 'One button turns off both TVs, both Apple TVs, the speaker, the tree and the balcony lights, after a confirmation.'),
        ('Built-in cards only', 'The screen uses no custom cards or paid services, so updates are less likely to break it.')]) + '</section>',
      extra_css='''.dash{max-width:380px;margin:16px auto 0;background:#111214;color:#E8E9EC;border:10px solid #14151A;border-radius:44px;padding:20px 14px}
.dtop{display:flex;justify-content:space-between;align-items:center;font-size:19px}.dtop span{font:600 10px M,monospace;border:1.5px dashed #8a8f99;color:#c4c8cf;border-radius:99px;padding:3px 9px}
.weather,.now{background:#1c1d21;border:1px solid #33353b;border-radius:14px;padding:13px;margin-top:12px}.weather b{display:block;font-size:24px}.weather span,.now small{font-size:12px;color:#a7acb5}.now b{display:block}.now{background:#045a74;border-color:#045a74}.now small{color:#e4f6fc}.now b{color:#fff}
.ask button,.scenes button,.juke button{min-height:48px;border-radius:14px;border:1px solid #33353b;background:#1c1d21;color:inherit;font:700 13.5px I,sans-serif;cursor:pointer}
.ask button{width:100%;margin-top:10px}.scenes{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:12px}
.juke{display:flex;flex-wrap:wrap;gap:7px}.juke button{min-height:42px;padding:0 13px;font-size:12.5px}.juke button[aria-pressed=true]{border-color:#F4B740;background:#2a2517}
.ask{background:#26282e;border-radius:14px;padding:12px;margin-top:10px;text-align:center}
.dash h3{font-size:13.5px;margin:18px 0 8px}.tiles{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.tile{display:flex;gap:9px;align-items:center;text-align:left;min-height:60px;min-width:0;background:#1c1d21;border:1px solid #33353b;border-radius:14px;padding:8px 10px;color:inherit;font-family:I,sans-serif;cursor:pointer}.tile i{font-style:normal;font-size:19px;filter:grayscale(1);opacity:.55}.tile b{display:block;font-size:12.5px;line-height:1.25}.tile small{color:#a7acb5;font-size:11.5px}
.tile[aria-pressed=true]{border-color:#F4B740;background:#2a2517}.tile[aria-pressed=true] i{filter:none;opacity:1}
.pad{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin-top:10px}.pad span{background:#1c1d21;border:1px solid #33353b;border-radius:10px;text-align:center;padding:8px 0;font-size:13px;color:#7fb0e8}
.flow{margin-top:16px;display:grid;gap:8px;text-align:center}.flow i{font:600 11px M,monospace;font-style:normal}
.node{background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px}.node b{display:block}.node small{font-size:12.5px}.host{background:#E8EDF1}.vm{margin-top:8px;border:1px dashed #8a949c}.ha{margin-top:8px;background:#DCEFEA}
.devs{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:8px}.devs li{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px;font-size:13px}''',
      script='''const d=document.getElementById('dash'),tiles=[...d.querySelectorAll('.tile')],ask=document.getElementById('ask'),juke=[...d.querySelectorAll('.juke button')];
const set=(t,on)=>{t.setAttribute('aria-pressed',String(on));t.querySelector('small').textContent=on?'On':'Off';if(t===tiles[1]){d.querySelector('.now').hidden=!on;d.querySelector('.pad').hidden=!on}};
const play=b=>{juke.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));if(b)set(tiles[2],true)};
tiles.forEach(t=>t.onclick=()=>{const on=t.getAttribute('aria-pressed')!=='true';set(t,on);if(t===tiles[2]&&!on)play()});
juke.forEach(b=>b.onclick=()=>play(b.getAttribute('aria-pressed')==='true'?null:b));
document.getElementById('xon').onclick=()=>{set(tiles[3],true);play(juke[0])};
document.getElementById('xoff').onclick=()=>{set(tiles[3],false);set(tiles[2],false);play()};
document.getElementById('fire').onclick=()=>{set(tiles[0],true);set(tiles[1],true);d.querySelector('.now b').textContent='Fireplace video'};
document.getElementById('night').onclick=()=>ask.hidden=false;document.getElementById('no').onclick=()=>ask.hidden=true;
document.getElementById('yes').onclick=()=>{tiles.forEach(t=>set(t,false));play();ask.hidden=true};''')

# How the owner connects (checked with the agent that looks after it, Dec 12)
home([
  ('At home, on a computer', 'I open the dashboard in a web browser on my Mac.'),
  ('iPhone and iPad', 'The free Home Assistant app is set up on both, showing the same dashboard.'),
  ('Away from home', 'I added Tailscale, a private encrypted network between my own devices. It is set up, and I am still testing it from outside.')])
