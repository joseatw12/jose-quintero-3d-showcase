# Writes index.html from the card content below:  python3 build.py
import html
e = lambda t: html.escape(t, quote=True)
MAIL = "joseatw12@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/joseq-tech/"
GITHUB = "https://github.com/joseatw12"

def stats(items):
    return '<ul class="stats">' + ''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in items) + '</ul>'

def more(title, bullets, tags):
    return (f'<h3>{e(title)}</h3><ul class="bul">' + ''.join(f'<li>{e(b)}</li>' for b in bullets) + '</ul>'
            '<ul class="tags">' + ''.join(f'<li>{e(t)}</li>' for t in tags) + '</ul>')

def projects(items):
    out = '<ul class="proj">'
    for name, text, tech, link, label in items:
        tag = 'a' if link else 'div'
        attr = f' href="{link}" target="_blank" rel="noopener"' if link else ''
        out += (f'<li><{tag} class="row"{attr}><span class="nm">{e(name)}</span><span class="go">{e(label)}</span>'
                f'<span class="tx">{e(text)}</span><span class="tc">{e(tech)}</span></{tag}></li>')
    return out + '</ul>'

CARDS = [
 dict(id="overview", nav="Overview", bg="#2B46D9", ink="#FFFFFF", kicker="Computer Science graduate • Miami, FL",
  title="Hardware Support Meets AI Process Engineering", art="device",
  lead="I like problems where software meets real devices and real people: rugged mobile support at RugGear, machine learning at the Frost Institute, and apps and AI agents I build myself.",
  body=stats([("B.A. Comp. Sci.", "University of Miami, Dec 2026"), ("EN / ES", "Bilingual"), ("Since 2025", "Rugged device support"), ("AI Agents", "Personal workflows")]),
  details=more("What I bring", [
    "Quick ramp-up on enterprise mobility: rugged Android handhelds, Wi-Fi/LTE/VoLTE, NFC, barcode and push-to-talk workflows, and accessories.",
    "Beyond basic Tier 1 support: firmware validation, RMA lifecycles, carrier and R&D escalations, and clear documentation.",
    "Practical AI agent workflows built as personal projects, with a person approving anything that gets sent or bought."],
    ["Enterprise Mobility", "Tier 2 Troubleshooting", "Wi-Fi / IP / RF", "Bilingual EN/ES", "AI Automation"])),
 dict(id="ruggear", nav="RugGear", bg="#FFB84D", ink="#14151A", kicker="RugGear / RGA International • 2025 to now",
  title="Technical Support Specialist", art="device2",
  lead="Hands-on technical ownership for industrial rugged mobile devices across North America and Latin America, from first customer contact through root-cause resolution and R&D escalation.",
  body=stats([("Tier 1 & 2", "Hardware + firmware triage"), ("US / CA / LatAm", "Enterprise account support"), ("RMA + Certs", "Lifecycle & compliance"), ("Cross-team", "Customers and factory R&D")]),
  details=more("What I do", [
    "Flash firmware, debug over ADB, and test APIs and hardware keys on rugged push-to-talk devices.",
    "Troubleshoot rugged Android smartphones, Push-to-Talk (MCPTT/Wave PTX), NFC, UWB, audio accessories and multi-bay chargers.",
    "Diagnose Wi-Fi, LTE/5G, VoLTE, carrier band and app deployment issues, and reproduce field bugs for engineering.",
    "Manage RMA intake, hardware testing and replacements, with updates in English and Spanish.",
    "Coordinate escalations with overseas factory R&D and certification engineers, keeping customers informed."],
    ["Rugged Android", "ADB", "RF / Wi-Fi / VoLTE", "NFC & Accessories", "RMA Workflows", "R&D Escalation"])),
 dict(id="frost", nav="Frost & school", bg="#C9B8FF", ink="#14151A", kicker="Frost Institute • May to July 2025",
  title="Machine Learning Software Engineering Intern", art="gem",
  lead="Applied machine learning to healthcare research under Professor Yusen Wu at the University of Miami Frost Institute for Data Science & Computing.",
  body=stats([("Healthcare", "Prediction model research"), ("Prof. Y. Wu", "Faculty mentorship"), ("Python / PySpark", "Clinical data preparation"), ("RAG + LLMs", "Model evaluation")])
    + '<h3>Education</h3><ul class="edu"><li><b>University of Miami</b><span>B.A. Computer Science, Business Technology minor • Dec 2026</span></li><li><b>Miami Dade College</b><span>A.A. Business Administration • 2021 to 2023</span></li></ul>',
  details=more("What I worked on", [
    "Built and evaluated LLM-based solutions with the Claude and MedGemma APIs, documenting performance and limitations.",
    "Prepared large clinical datasets for model training in Python and PySpark and validated pipeline outputs.",
    "Trained embedding models and evaluated RAG pipelines with RAGAS and DeepEval, and presented findings to faculty."],
    ["Python", "Machine Learning", "PySpark", "PyTorch", "RAG", "Root-Cause Analysis"])),
 dict(id="agents", nav="AI agents", bg="#8BE3BC", ink="#14151A", kicker="Personal AI project • 2026",
  title="Multi-Agent Personal Assistant", art="net",
  lead="A team of AI agents I set up in OpenBot for my own everyday work, with a person approving anything that gets sent or bought.",
  body=stats([("Multi-agent", "Specialized task routing"), ("Approval first", "Nothing sent unreviewed"), ("20 tasks", "Local vs. cloud model test"), ("EN + ES", "Bilingual workflows")])
    + projects([("The assistant", "How the team works and what it handles.", "OpenBot", GITHUB + "/multi-agent-personal-assistant", "GitHub ↗"),
                ("Local vs. cloud AI benchmark", "Can a model on my own computer replace a paid subscription?", "Automatic grading, synthetic data", GITHUB + "/local-vs-cloud-ai-benchmark", "GitHub ↗")]),
  details=more("What it does", [
    "Helps with calendar, email triage, price checks and research.",
    "Benchmark result for my setup: a small cloud model was the more affordable choice, and local models still earn a spot for private documents.",
    "Supports creative projects such as motion graphics for live church visuals."],
    ["Multi-Agent Orchestration", "Human-in-the-Loop", "Model Evaluation", "Workflow Automation"])),
 dict(id="apps", nav="Apps", bg="#FF9B85", ink="#14151A", kicker="Projects",
  title="Apps I’ve built", art=None, lead="Tools I built to solve real problems, many of them with AI coding agents.",
  body=projects([
    ("CTA Analyzer", "Pulls structured terms out of clinical trial contracts.", "Python, FastAPI, Claude API, OCR, React", None, "Private code"),
    ("RoomForge", "Design a room in 3D in the browser and export the floor plan.", "JavaScript, Three.js", "https://roomforge-spatial-styler.lovable.app", "Open ↗"),
    ("Money Glance", "A private money dashboard for my phone, with Face ID or Touch ID sign-in.", "Cloudflare Workers, D1, passkeys", None, "Private"),
    ("Home dashboard", "One screen for the TVs, speaker and lights at home.", "Home Assistant", None, "At home"),
    ("Prostate Cancer Predictor", "A machine learning demo app.", "Python, Streamlit", GITHUB + "/prostate-cancer-predictor", "GitHub ↗")]),
  details=None),
 dict(id="community", nav="Games & church", bg="#FFE066", ink="#14151A", kicker="Projects • Community",
  title="Games & church tech", art=None, lead="Things I make for fun and for the people around me.",
  body=projects([
    ("Trailblaze", "A daily path puzzle with a leaderboard.", "TypeScript, React", "https://trailblaze-daily-grid.lovable.app", "Play ↗"),
    ("Neon Night Court", "An original arcade basketball game.", "TypeScript, React, Cloudflare D1", "https://neon-buzzer-beater.pages.dev", "Play ↗"),
    ("Grupo Semanal", "A one-button presenter for a Tuesday Bible study, in Spanish.", "HTML, JavaScript", "https://joseatw12.github.io/estudio-biblico/", "Open ↗"),
    ("Youth Huddle visuals", "LED wall and screens for students ages 11 to 17. I also play electric guitar at church.", "Resolume, ProPresenter", None, "Live events")]),
  details=None),
]
contact_links = [("Email", MAIL, "mailto:" + MAIL), ("LinkedIn", "linkedin.com/in/joseq-tech", LINKEDIN), ("GitHub", "github.com/joseatw12", GITHUB)]
NAV = [c["nav"] for c in CARDS] + ["Contact"]
IDS = [c["id"] for c in CARDS] + ["contact"]
INK = [c["ink"] for c in CARDS] + ["#14151A"]

def top(i):
    bars = ''.join(f'<a href="#{IDS[k]}" class="{"on" if k <= i else ""}" aria-label="{e(NAV[k])}"><i></i></a>' for k in range(len(NAV)))
    return (f'<header class="top"><nav class="bars" aria-label="Chapters">{bars}</nav><div class="who"><a class="name" href="#overview">JOSE QUINTERO</a>'
            f'<a class="pill" href="#contact">Contact</a></div></header>')

cards = ''
for i, c in enumerate(CARDS):
    art = f'<div class="art" data-art="{c["art"]}" aria-hidden="true"></div>' if c["art"] else ''
    H = 'h1' if i == 0 else 'h2'
    extra = f'<div class="more" id="more-{c["id"]}" hidden>{c["details"]}</div>' if c["details"] else ''
    btn = f'<button class="btn det" aria-expanded="false" aria-controls="more-{c["id"]}">Details</button>' if c["details"] else ''
    cards += (f'<section class="card" id="{c["id"]}" style="--bg:{c["bg"]};--ink:{c["ink"]}" aria-label="{e(c["nav"])}">{top(i)}'
              f'<div class="in"><p class="kick">{e(c["kicker"])}</p><{H}>{e(c["title"])}</{H}>{art}<p class="lead">{e(c["lead"])}</p>{c["body"]}{extra}</div>'
              f'<div class="foot">{btn}<a class="btn next" href="#{IDS[i+1]}">Next: {e(NAV[i+1])} →</a></div></section>\n')
links = ''.join(f'<li><a href="{u}"{"" if u.startswith("mailto") else " target=_blank rel=noopener"}><b>{a}</b><span>{e(b)}</span></a></li>' for a, b, u in contact_links)
contact = ('<section class="contact" id="contact" aria-labelledby="contact-name" hidden>'
           '<a class="back" href="#overview">← Back to portfolio</a>'
           '<div class="me"><img src="images/jose.jpg" width="480" height="480" alt="Portrait of Jose Quintero">'
           '<p class="kick">Contact</p><h2 id="contact-name" tabindex="-1">Jose Quintero</h2>'
           '<p class="lead">Technical Support Specialist and Computer Science graduate.<br>Miami, FL • English and Spanish</p>'
           f'<ul class="links">{links}</ul></div></section>\n')

page = open('template.html').read().replace('<!--CARDS-->', cards).replace('<!--CONTACT-->', contact)
open('index.html', 'w').write(page)
print(len(page), 'bytes')
