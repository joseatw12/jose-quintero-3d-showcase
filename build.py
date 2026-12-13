# Writes index.html from the card content below:  python3 build.py
import html
e = lambda t: html.escape(t, quote=True)
MAIL = "joseatw12@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/joseq-tech/"
GITHUB = "https://github.com/joseatw12"
SITE = "https://joseatw12.github.io/jose-quintero-3d-showcase/"
RESUME = "Jose-Quintero-Resume.pdf"   # set to None to remove every resume button

def ext(url, label, cls=""):
    return f'<a href="{url}" target="_blank" rel="noopener"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>{e(label)}</a>'

def stats(items):
    return '<ul class="stats">' + ''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in items) + '</ul>'

def bullets(title, items):
    return f'<h3>{e(title)}</h3><ul class="bul">' + ''.join(f'<li>{e(b)}</li>' for b in items) + '</ul>'

def tags(items):
    return '<ul class="tags">' + ''.join(f'<li>{e(t)}</li>' for t in items) + '</ul>'

def chain(title, items):
    return f'<h3>{e(title)}</h3><ol class="chain">' + ''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in items) + '</ol>'

def showcase(items, cls=""):
    """Project tiles: (href, image, name, text, short text for phones, tools, action)"""
    out = f'<ul class="show {cls}">'
    for href, img, name, text, short, tools, action in items:
        away = ' target="_blank" rel="noopener"' if href.startswith("http") else ''
        pic = f'<img src="work/img/{img}" alt="" width="640" height="400" loading="lazy">'
        small = {"bench.jpg": "bench-sq.jpg", "cta-tile.jpg": "cta-sq.jpg", "agents.jpg": "agents-sq.jpg"}.get(img)
        if small: pic = f'<picture><source media="(max-width:659px)" srcset="work/img/{small}">{pic}</picture>'
        out += (f'<li><a href="{href}"{away}>{pic}'
                f'<span class="nm">{e(name)}</span><span class="tx">{e(text)}</span><span class="short">{e(short)}</span>'
                f'<span class="tc">{e(tools)}</span><span class="see">{e(action)}</span></a></li>')
    return out + '</ul>'

def rows(items):
    out = '<ul class="proj">'
    for name, text, tech, link, label in items:
        out += (f'<li><a class="row" href="{link}" target="_blank" rel="noopener"><span class="nm">{e(name)}</span><span class="go">{e(label)}</span>'
                f'<span class="tx">{e(text)}</span><span class="tc">{e(tech)}</span></a></li>')
    return out + '</ul>'

resume_btn = f'<a class="btn" href="{RESUME}" target="_blank" rel="noopener">Resume (PDF)</a>' if RESUME else ''

CARDS = [
 dict(id="overview", nav="Overview", bg="#0F2A43", ink="#F4F7FA", accent="#86D9CD"),
 dict(id="projects", nav="Data projects", bg="#FFFFFF", ink="#10222F", accent="#0B6169",
  kicker="Selected work", title="Data & AI projects", wide=True,
  lead="Turning messy input into answers, and checking whether the answers are right.",
  body=showcase([
    ("work/ai-benchmark.html", "bench.jpg", "Local vs. cloud AI benchmark", "Six model setups, 20 automatically graded tasks, compared on quality and speed.", "20 graded tasks: quality and speed", "Experiment design • Python • Evaluation", "Read the case study →"),
    ("work/cta-analyzer.html", "cta-tile.jpg", "Clinical Trial Contract Analyzer", "Built for my father’s clinic: turns long trial contracts into structured data and flags what is underpaid.", "Contracts into structured data", "Document extraction • LLM APIs • Web app", "See how it works →"),
    (GITHUB + "/multi-agent-personal-assistant", "agents.jpg", "AI agent assistant", "Connects AI models to email and messaging, with my approval before anything is sent or bought.", "AI with approval built in", "Claude API • MCP servers • Automation", "View on GitHub ↗")])),
 dict(id="internship", nav="ML internship", bg="#F3F5F7", ink="#10222F", accent="#0B6169",
  kicker="Experience • May to July 2025", title="Machine Learning Intern",
  lead="Machine learning for healthcare research at the Frost Institute for Data Science & Computing, University of Miami, under Professor Yusen Wu.",
  under=tags(["Python", "PySpark", "Embeddings", "RAG", "RAGAS", "DeepEval", "Claude API", "MedGemma"]),
  body=chain("From raw data to findings", [
      ("Filter", "A large, multi-category neurology database, narrowed to the records the research needed"),
      ("Prepare", "Thousands of rows cleaned and prepared with Python and PySpark in Google Colab"),
      ("Train", "Embedding models (text turned into numbers a computer can compare)"),
      ("Evaluate", "Model quality measured with RAGAS and DeepEval"),
      ("Present", "Findings explained to faculty and non-technical stakeholders")])
    + bullets("Also", ["Built and evaluated language-model solutions with the Claude and MedGemma APIs, documenting performance, assumptions and limitations."])),
 dict(id="ruggear", nav="RugGear", bg="#FFFFFF", ink="#10222F", accent="#0B6169",
  kicker="RugGear (RGA International) • March 2025 to present", title="Technical Support Specialist",
  lead="Rugged Android devices for business customers, from the first report to the root cause, plus the data side of support.",
  under=tags(["Postgres", "Excel reporting", "Root-cause analysis", "Android / ADB", "Customer support"]),
  body=chain("Case-tracking dashboard I built", [
      ("Support cases", "Stored in a Postgres database (Supabase)"),
      ("Daily view", "Active, overdue and closed cases"),
      ("Weekly report", "Excel report for the team, produced automatically")])
    + bullets("Day to day", [
      "Diagnose Android firmware issues on 10+ field devices with ADB and QFIL (tools for reading logs and loading firmware), and document findings.",
      "Tested 4 third-party platform integrations: Motorola Wave PTX, Zello, TASSTA and Mobile Tornado.",
      "Turn device logs and test results into reproducible issue reports for engineering, using AI tools to speed up documentation and analysis.",
      "Manage returns, hardware testing and replacements, with updates in English and Spanish."])),
 dict(id="apps", nav="Apps", bg="#F3F5F7", ink="#10222F", accent="#0B6169",
  kicker="More things I built", title="Apps I’ve built", wide=True,
  lead="Tools that solve my own everyday problems, many of them built with AI coding agents.",
  body=showcase([
    ("work/money-glance.html", "money-tile.jpg", "Money Glance", "What I can spend before payday, in one look. Try the demo with sample numbers.", "What I can spend, in one look", "JavaScript • Cloudflare • Passkeys", "Try the demo →"),
    ("work/home-dashboard.html", "home-tile.jpg", "Home Dashboard", "TVs, speaker and lights in one screen, on a server running at home.", "My home, one screen", "Home Assistant • Mac mini", "See how it works →"),
    ("work/roomforge.html", "room-tile.jpg", "RoomForge", "Design a room in 3D with a matching floor plan, in the browser.", "3D rooms and floor plans", "JavaScript • Three.js", "See how it works →")])),
 dict(id="skills", nav="Skills", bg="#0F2A43", ink="#F4F7FA", accent="#86D9CD",
  kicker="Toolbox", title="Skills & education",
  lead="B.A. in Computer Science with a Business Technology minor, finishing December 2026.",
  body='<h3>Data &amp; analytics</h3>' + tags(["SQL", "Python (Pandas, NumPy)", "PySpark", "Postgres", "Excel reporting", "Data cleaning & validation", "Data pipelines"])
    + '<h3>Machine learning</h3>' + tags(["scikit-learn", "PyTorch", "Embeddings", "Model evaluation", "RAG", "LLM applications"])
    + '<h3>Engineering</h3>' + tags(["Git", "Docker", "AWS (basic)", "Linux", "FastAPI", "REST APIs", "Bash", "JavaScript", "Java"])
    + '<h3>Education</h3><ul class="edu">'
      '<li><b>University of Miami</b><span>B.A. Computer Science, Business Technology minor • December 2026</span>'
      '<span>Coursework: Data Structures &amp; Algorithms, Discrete Mathematics, Advanced Programming with Generative AI, Programming II (Java)</span></li>'
      '<li><b>Miami Dade College</b><span>A.A. Business Administration • 2021 to 2023</span></li></ul>'
    + '<h3>Languages</h3>' + tags(["English (native)", "Spanish (native)"])),
 dict(id="personal", nav="Outside work", bg="#FFFFFF", ink="#10222F", accent="#0B6169",
  kicker="Personal side", title="Outside work", wide=True,
  lead="I volunteer with my church’s youth program (ages 11 to 17), play electric guitar there, and make things for people I know.",
  body='<div class="outside"><div class="thumbs">'
    '<figure><div class="clip"><video class="reel" playsinline controls preload="none" width="720" height="1280" poster="images/huddle-poster.jpg" aria-label="Christmas Huddle visuals playing on the LED wall and screens">'
    '<source src="images/huddle.mp4" type="video/mp4"></video></div><figcaption>Christmas visuals I made and ran on our youth night LED wall</figcaption></figure>'
    '<figure><img src="images/gift-table.jpg" width="720" height="795" loading="lazy" alt="Mockup of a wedding table with two scan-to-gift cards beside candles and flowers">'
    '<figcaption>Wedding gift cards: table mockup</figcaption></figure>'
    '<figure><img src="images/gift-card.jpg" width="720" height="960" loading="lazy" alt="Printed scan-to-gift card standing on a desk">'
    '<figcaption>The printed card (code blurred)</figcaption></figure></div>'
    '<div class="games"><h3>Games and small tools</h3>'
    + rows([
      ("Trailblaze", "A daily path puzzle.", "TypeScript, React, Cloudflare", "https://trailblaze-daily-grid.pages.dev", "Play ↗"),
      ("Neon Night Court", "An original arcade basketball game.", "TypeScript, React, Cloudflare D1", "https://neon-buzzer-beater.pages.dev", "Play ↗"),
      ("Grupo Semanal", "A one-button presenter for a Tuesday Bible study, in Spanish.", "HTML, JavaScript", "https://joseatw12.github.io/estudio-biblico/", "Open ↗")])
    + '</div></div>'),
]
NAV = [c["nav"] for c in CARDS] + ["Contact"]
IDS = [c["id"] for c in CARDS] + ["contact"]

OVERVIEW = (
  '<div class="intro">'
  '<div class="idrow"><img class="face" src="images/jose.jpg" width="480" height="480" alt="Portrait of Jose Quintero">'
  '<h1>Jose Quintero<span>Data &amp; machine learning</span></h1></div>'
  '<p class="kick">B.A. Computer Science, University of Miami, December 2026</p>'
  '<p class="lead">I prepare data, evaluate models and build reporting tools: in a research internship, at work and in my own projects.</p>'
  f'<div class="acts"><a class="btn solid" href="#projects">View projects</a>{resume_btn}</div></div>'
  '<div class="main">'
  + stats([("Python • SQL • PySpark", "Data preparation and analysis"), ("ML internship", "UM Frost Institute, 2025"),
           ("20-task benchmark", "6 AI model setups compared"), ("scikit-learn • PyTorch", "Machine learning libraries")])
  + '</div>')

def top(i):
    bars = ''.join(f'<a href="#{IDS[k]}" class="{"on" if k <= i else ""}" aria-label="{e(NAV[k])}"><i></i></a>' for k in range(len(CARDS)))
    return (f'<header class="top"><div class="bars">{bars}</div><div class="who"><a class="name" href="#overview">JOSE QUINTERO</a>'
            f'<a class="pill" href="#contact">Contact</a></div></header>')

cards = ''
for i, c in enumerate(CARDS):
    if i == 0:
        inner = OVERVIEW
    else:
        inner = (f'<div class="intro"><p class="kick">{e(c["kicker"])}</p><h2>{e(c["title"])}</h2><p class="lead">{e(c["lead"])}</p>{c.get("under", "")}</div>'
                 f'<div class="main">{c["body"]}</div>')
    back = f'<a class="btn prev" href="#{IDS[i-1]}" aria-label="Back to {e(NAV[i-1])}">←</a>' if i else ''
    cards += (f'<section class="card{" wide" if c.get("wide") else ""}" id="{c["id"]}" style="--bg:{c["bg"]};--ink:{c["ink"]};--accent:{c["accent"]}" aria-label="{e(c["nav"])}">{top(i)}'
              f'<div class="in">{inner}</div>'
              f'<div class="foot">{back}<a class="btn solid next" href="#{IDS[i+1]}">Next: {e(NAV[i+1])} →</a></div></section>\n')

bar = ('<header class="bar"><a class="brand" href="#overview"><strong>Jose Quintero</strong><span>Data &amp; machine learning</span></a><nav aria-label="Sections">'
       + ''.join(f'<a href="#{c["id"]}">{e(c["nav"])}</a>' for c in CARDS[1:])
       + '</nav><div class="ends">' + (f'<a class="pill" href="{RESUME}" target="_blank" rel="noopener">Resume</a>' if RESUME else '')
       + '<a class="pill solidpill" href="#contact">Contact</a></div></header>')

contact_links = [("Email", MAIL, "mailto:" + MAIL), ("LinkedIn", "linkedin.com/in/joseq-tech", LINKEDIN), ("GitHub", "github.com/joseatw12", GITHUB)]
if RESUME: contact_links.append(("Resume", "One page, PDF", RESUME))
links = ''.join(f'<li><a href="{u}"{"" if u.startswith("mailto") else " target=_blank rel=noopener"}><b>{a}</b><span>{e(b)}</span></a></li>' for a, b, u in contact_links)
contact = ('<section class="contact" id="contact" aria-labelledby="contact-name" hidden>'
           '<a class="back" href="#overview">← Back to portfolio</a>'
           '<div class="me"><img src="images/jose.jpg" width="480" height="480" alt="Portrait of Jose Quintero">'
           '<p class="kick">Contact</p><h2 id="contact-name" tabindex="-1">Jose Quintero</h2>'
           '<p class="lead">Data and machine learning. Computer Science, University of Miami, December 2026.<br>Miami, FL • English and Spanish</p>'
           f'<ul class="links">{links}</ul></div></section>\n')

page = (open('template.html').read().replace('<!--BAR-->', bar).replace('<!--CARDS-->', cards)
        .replace('<!--CONTACT-->', contact).replace('{SITE}', SITE))
open('index.html', 'w').write(page)
print(len(page), 'bytes')
