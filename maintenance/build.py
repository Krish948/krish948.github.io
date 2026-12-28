from pathlib import Path
import json, html, hashlib, shutil
ROOT=Path(__file__).resolve().parent
OUT=ROOT.parent
projects=json.loads((ROOT/'projects.json').read_text())
BASE='https://krish948.github.io/'
GH='https://github.com/Krish948'
LI='https://www.linkedin.com/in/krishkumar-gupta/'
EMAIL='krishgupta948@gmail.com'
PDF_HASH=hashlib.sha256((OUT/'resume.pdf').read_bytes()).hexdigest()
RESUME='resume.pdf?v='+PDF_HASH[:12]
def e(s):return html.escape(str(s),quote=True)
def write(name,data):
    target=OUT/name;target.parent.mkdir(parents=True,exist_ok=True);target.write_text(data,encoding='utf-8')
def btn(href,label,cls='',extra=''):return f'<a href="{e(href)}" class="btn {cls}" {extra}>{e(label)}</a>'
def repo(p):return GH+'/'+p['repo'] if p.get('repo') else ''
def tags(arr):return '<div class="tags">'+''.join(f'<span class="tag">{e(x)}</span>' for x in arr)+'</div>'
def ext(href,label,cls=''):return f'<a class="{cls}" href="{e(href)}" target="_blank" rel="noopener noreferrer">{e(label)} <span aria-hidden="true">↗</span></a>'
def heading(k,h,info=''):return f'<div class="section-head reveal"><div><p class="kicker"><i class="dot"></i>{e(k)}</p><h2>{h}</h2></div>'+ (f'<p>{e(info)}</p>' if info else '')+'</div>'
def visual(p,prefix='',big=False):
    cls='project-visual '+p['color']+(' casevisual' if big else '')
    if p.get('image'):
        cls+=' campus' if p['id']=='campusfix' else ' mango'
        alt='CampusFix public landing page showing ticket reporting and management' if p['id']=='campusfix' else 'Golden mangoes from the DP Mango Mart project'
        inn=f'<img src="{prefix}assets/{p["image"]}" alt="{alt}" loading="{"eager" if big else "lazy"}" decoding="async"><span class="visual-label">{e(p["imageLabel"])}</span>'
    else:
        inn='<div class="diagram" role="img" aria-label="'+e('Concept workflow: '+' to '.join(p['flow']))+'">'+ '<i aria-hidden="true">→</i>'.join(f'<div><strong aria-hidden="true">{v}</strong>{e(t)}</div>' for v,t in zip(('◇','◎','✓'),p['flow']))+'</div><span class="visual-label">Workflow illustration · not a screenshot</span>'
    return f'<div class="{cls}">{inn}</div>'
def card(p):
    gh=ext(repo(p),'GitHub') if repo(p) else ''
    search=' '.join([p['name'],p['category'],p['summary'],p['label'],*p['stack'],*p['features']])
    return f'<article class="project reveal" data-category="{e(p["category"])}" data-search="{e(search.lower())}">{visual(p)}<div class="projectbody"><div class="projectmeta"><span>{e(p["category"].upper())} · {e(p["label"])}</span><span class="status">{e(p["status"])}</span></div><h3>{e(p["name"])}</h3><p>{e(p["summary"])}</p>{tags(p["stack"][:4])}<div class="project-actions"><a href="projects/{e(p["id"])}.html">Case study <span aria-hidden="true">→</span></a>{gh}</div></div></article>'
PROFILE={"@context":"https://schema.org","@type":"Person","name":"Krish Gupta","url":BASE,"jobTitle":"Computer Engineering Undergraduate","alumniOf":{"@type":"CollegeOrUniversity","name":"Shree L. R. Tiwari College of Engineering"},"sameAs":[GH,LI],"knowsAbout":["Full-stack development","Artificial intelligence","Workflow automation","Student leadership"]}
def shell(title,desc,content,path='',prefix='',home=False,recruiter=False):
    pageurl=BASE+path
    nav=''.join(f'<a href="{prefix}index.html#{i}">{t}</a>' if not home else f'<a href="#{i}">{t}</a>' for i,t in [('about','About'),('work','Projects'),('experience','Experience'),('skills','Skills'),('achievements','Awards'),('contact','Contact')])
    data=json.dumps(PROFILE if home else {"@context":"https://schema.org","@type":"WebPage","name":title,"description":desc,"url":pageurl,"author":{"@type":"Person","name":"Krish Gupta","url":BASE}},ensure_ascii=False).replace('<','\\u003c')
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{e(desc)}"><meta name="theme-color" content="#0b100d"><title>{e(title)}</title>
<link rel="canonical" href="{pageurl}"><link rel="icon" href="{prefix}favicon.svg" type="image/svg+xml">
{'<meta name="robots" content="noindex">' if path=="404.html" else ""}<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{pageurl}"><meta property="og:image" content="{BASE}assets/social-card.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Krish Gupta — portfolio and software projects"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{BASE}assets/social-card.png">
<script type="application/ld+json">{data}</script><link rel="stylesheet" href="{prefix}style.css"><script src="{prefix}theme.js"></script><script src="{prefix}data.js" defer></script><script src="{prefix}logic.js" defer></script><script src="{prefix}app.js" defer></script></head>
<body data-root="{prefix}" data-page="{'home' if home else 'recruiter' if recruiter else 'detail'}"><a class="skip" href="#main-content">Skip to content</a><div class="progress" aria-hidden="true"></div>
<header class="header"><div class="wrap navrow"><a class="brand" href="{prefix}index.html" aria-label="Krish Gupta home"><span class="logomark" aria-hidden="true">KG.</span><span>Krish Gupta</span></a><nav class="nav" id="main-nav" aria-label="Main navigation">{nav}</nav><div class="navtools"><button class="icon-btn palette-open nojs-hide" type="button" data-open="palette" aria-label="Open command palette" title="Quick navigation (Ctrl+K)">⌕ <kbd>Ctrl K</kbd></button><button class="icon-btn theme-toggle nojs-hide" type="button" aria-label="Toggle light mode" title="Switch appearance">☼</button>{btn(prefix+'recruiter.html','Recruiter view','sm recruiter-link', 'aria-current='+chr(34)+'page'+chr(34) if recruiter else '')}{btn(prefix+RESUME,'Résumé ↓','sm primary nav-resume','download="Krish_Gupta_Resume.pdf"')}<button class="icon-btn menu-toggle nojs-hide" type="button" aria-label="Open navigation" aria-expanded="false" aria-controls="main-nav">☰</button></div></div></header>
{content}
<footer class="footer"><div class="wrap footrow"><a class="brand" href="{prefix}index.html"><span class="logomark" aria-hidden="true">KG.</span><span>Krish Gupta</span></a><span>© 2026 Krish Gupta · Mumbai, India</span><div class="actions"><a href="{prefix}privacy.html">Privacy</a><a href="{prefix}index.html#home">Back to top ↑</a></div></div></footer>
<div class="float-tools nojs-hide"><button class="btn primary" type="button" data-open="assistant">✳ Ask Krish</button><button class="icon-btn" type="button" data-open="terminal" aria-label="Open developer terminal" title="Developer terminal">&gt;_</button></div><div id="toast" class="toast" role="status" aria-live="polite"></div>
<dialog id="palette" aria-labelledby="palette-title"><div class="dialog-head"><h2 id="palette-title">Quick navigation</h2><button class="icon-btn" type="button" data-close aria-label="Close quick navigation">×</button></div><div class="dialog-content"><label for="command-query" class="kicker">Search pages and commands</label><input class="dialog-input" type="search" id="command-query" placeholder="e.g. CampusFix, awards, theme" autocomplete="off"><div id="command-results" class="command-results"></div><p class="dialog-note">Ctrl / Cmd + K to open · Esc to close</p></div></dialog>
<dialog id="assistant" aria-labelledby="assistant-title"><div class="dialog-head"><div><h2 id="assistant-title">Ask Krish</h2><p class="dialog-note">Portfolio knowledge assistant · on-device</p></div><button class="icon-btn" type="button" data-close aria-label="Close assistant">×</button></div><div class="dialog-content"><div id="assistant-log" class="assistant-log" role="log" aria-live="polite" aria-label="Assistant conversation"><div class="bubble">Hi! Ask me about Krish’s projects, skills, awards, education or experience. I answer from his portfolio information.</div></div><div class="suggestions"><button class="btn sm" data-question="What are your strongest projects?">Top projects</button><button class="btn sm" data-question="What hackathons did you win?">Hackathons</button><button class="btn sm" data-question="How can I contact Krish?">Contact</button></div><form class="inline-form" id="assistant-form"><input class="dialog-input" id="assistant-query" aria-label="Ask about Krish" placeholder="Ask a question…" maxlength="240" required autocomplete="off"><button class="btn primary" type="submit">Send</button></form><p class="dialog-note">No external AI API or chat storage. Answers are limited to verified portfolio facts.</p></div></dialog>
<dialog id="terminal" aria-labelledby="terminal-title"><div class="dialog-head"><h2 id="terminal-title">Developer terminal</h2><button class="icon-btn" type="button" data-close aria-label="Close terminal">×</button></div><div class="dialog-content"><div class="terminal-log" id="terminal-log" role="log" aria-live="polite">krish@portfolio:~$ help<br>Commands: whoami, projects, skills, achievements, experience, contact, resume, theme, clear, help</div><form class="inline-form terminal-form" id="terminal-form"><input class="dialog-input" id="terminal-query" aria-label="Terminal command" placeholder="Type a command…" maxlength="80" autocomplete="off" required spellcheck="false"><button class="btn primary" type="submit">Run</button></form><p class="dialog-note">Interactive portfolio navigation only. No shell access.</p></div></dialog>
<noscript><style>.nav{{position:static!important;display:flex!important;flex-wrap:wrap}}.navrow{{height:auto;min-height:64px;flex-wrap:wrap}}.nojs-hide{{display:none!important}}</style></noscript>
</body></html>'''
exp=[("Sep – Dec 2026","Web Development Intern","Persevex LLP","Contributed to responsive web interfaces and application functionality; applied development and debugging skills to practical assignments."),("Oct 2026","Student Mentor & Evaluator","Navdisha Yuva Prerna / PitchVerse · VPPCOEVA","Invited to evaluate student innovations and give feedback on feasibility, technical implementation and presentation."),("2026","Campus Ambassador","Persevex","Represented the organization in the student community and supported outreach and opportunity awareness.")]
lead=[("2026 – Present","Admin Head","Computer Society of India · SLRTCE","Coordinate administrative operations, communication, documentation and student chapter initiatives."),("2026 – Present","Head of Web Development Club","SWDC · SLRTCE","Lead web development initiatives and encourage practical collaborative learning."),("2025 – 2026","Technical Coordinator","E-Cell · SLRTCE","Supported technical operations, entrepreneurship initiatives and events."),("2025 – 2026","Documentation Co-Head","CSI · SLRTCE","Coordinated documentation, records and organizational reporting.")]
skillgroups=[("{}", "Languages",["Python","JavaScript","TypeScript","Java","SQL"]),("</>","Web development",["React","HTML5","CSS3","Tailwind CSS","Node.js","Express","REST APIs"]),("▤","Databases",["PostgreSQL","Supabase","MongoDB","SQLite"]),("✳","AI & automation",["Generative AI","Prompt engineering","LLM integration","n8n","Workflow automation"]),("⌘","Tools & platforms",["Git","GitHub","VS Code","Docker","Linux","Vercel"]),("◇","Professional skills",["Team coordination","Mentoring","Documentation","Event management","Project planning","Communication"])]
certs=[("OCI","Oracle Cloud Infrastructure AI Foundations","Oracle"),("AI","AI For All","Intel"),("G","Google Workspace Tools","Google Workspace"),("GC","Google Cloud Arcade","Hands-on cloud learning labs")]
articles=[{"id":"tenant-workflows","title":"Designing tenant-aware workflows","header":"Full-stack · Architecture","desc":"A technical note on separating institutional data and routing role-aware work in CampusFix.","body":[("The core problem","A maintenance platform is more than a ticket form. Institutions require separation of data, permissions and operational responsibilities. CampusFix’s public documentation describes tenant-scoped reporting, assignments and management."),("Model the lifecycle before the interface","An issue moves from reporting to triage, assignment, repair evidence and verified completion. Define allowed transitions and ownership before building visual dashboards."),("Make authorization a data-layer concern","Use identity-backed membership, database row-level security and scoped storage rather than trusting only frontend route guards. Treat privileged operations as separate capabilities requiring authorization."),("Pilot before broad rollout","Verify tenant isolation, migrations, authenticated workflows and external integrations with test data before onboarding real users. CampusFix is presented as a pilot candidate, not a security-certified system.")],"project":"campusfix","repo":"CampusFIx"},{"id":"consistent-alerts","title":"One alert, many channels","header":"Full-stack · Public safety","desc":"A technical note on preserving a consistent message across different communication channels.","body":[("The core problem","Emergency communication often requires writing the same message for several channels with different length and tone constraints. Rewriting manually can change the meaning."),("Keep a canonical alert","Represent the core intent using structured fields such as what happened, priority, location and recommended action. Satark’s README describes a single-source workflow that adapts a base alert to multiple channel formats."),("Separate generation from publishing","Generate variants for human review, preserve the canonical source and record the variants in history. Avoid assuming that generation is the same as delivery."),("Protect the workflow","Authenticated authoring, role-aware modification and a human-in-the-loop review reduce operational risk. Satark’s external dispatch integrations remain roadmap items.")],"project":"satark","repo":"Satark"}]
def timeline(rows,label):return f'<div class="panel timeline reveal"><h3 class="group">{e(label)}</h3>'+''.join(f'<article class="timelineentry"><div class="date">{e(d)}</div><h4>{e(t)}</h4><p class="org">{e(o)}</p><p>{e(s)}</p></article>' for d,t,o,s in rows)+'</div>'
def section(id,inner):return f'<section id="{id}" class="section"><div class="wrap">{inner}</div></section>'
hero=f'''<main id="main-content"><section class="hero" id="home"><div class="wrap hero-grid"><div class="hero-enter"><p class="kicker"><i class="dot"></i>Computer Engineering · Mumbai, India</p><h1>Krish Gupta<span>.</span></h1><h2>Building practical software with AI, automation &amp; full-stack development.</h2><p>Third-year Computer Engineering student, hackathon podium winner and student leader. I turn real problems into thoughtful software experiences.</p><div class="actions">{btn('#work','Explore projects →','primary')}{btn(RESUME,'Download résumé ↓','','download="Krish_Gupta_Resume.pdf"')}{btn('recruiter.html','Recruiter view')}</div><div class="hero-links">{ext(GH,'GitHub')}{ext(LI,'LinkedIn')}<a href="mailto:{EMAIL}">Email ↗</a></div></div><div class="hero-art hero-enter"><div class="orbcard"><div class="orbtop"><span>KRISH_GUPTA</span><span>DEVELOPER / BUILDER</span></div><div class="orbit" aria-hidden="true"><div class="ring"><i></i></div><div class="ring r2"><i></i></div><div class="ring r3"><i></i></div><div class="core">KG<span>.</span></div><div class="orbnode node1">JS</div><div class="orbnode node2">AI</div><div class="orbnode node3">DB</div></div><div class="orbfoot"><span>FULL-STACK · AI · AUTOMATION</span></div></div><button class="terminal-mini nojs-hide" data-open="terminal" type="button" aria-label="Launch interactive developer terminal"><b>› krish@portfolio</b><span>whoami<br>projects<br>skills</span><br>Launch terminal →</button></div></div></section>
<div class="statbar"><div class="wrap statgrid"><div class="stat"><strong>2<em>×</em></strong><span>Hackathon podiums</span></div><div class="stat"><strong>7.85<em>/10</em></strong><span>CGPA</span></div><div class="stat"><strong>2028</strong><span>Expected graduation</span></div><div class="stat"><strong class="small">Student mentor</strong><span>PitchVerse · 2026</span></div></div></div>'''
about=section('about',heading('About me','Curiosity into <em>creation.</em>')+f'''<div class="aboutgrid"><div class="panel aboutcopy reveal"><h3>Technology, leadership and problem solving.</h3><p>I study Computer Engineering at Shree L. R. Tiwari College of Engineering. My interests include web development, AI-powered tools, workflow automation and defensive cybersecurity.</p><p>Alongside building projects, I contribute to student technical communities, mentor student ideas and support team initiatives. I value practical learning, collaboration and solutions that serve real people.</p><div class="actions">{btn('recruiter.html','View professional overview','sm')}{btn(RESUME,'View résumé','sm','target="_blank" rel="noopener"')}</div></div><div class="panel edu reveal"><p class="kicker">Education</p><h3>Shree L. R. Tiwari College of Engineering</h3><p>Bachelor of Engineering · Computer Engineering</p><p>Third year · Maharashtra, India</p><div class="edu-row"><div><small>CGPA</small><strong>7.85/10</strong></div><div><small>Graduation</small><strong>2028</strong></div></div></div></div>''')
work=section('work',heading('Selected work','Ideas brought <em>to life.</em>','Explore project case studies, technology choices and documented scope.')+'<div class="project-tools nojs-hide"><div class="filters" role="group" aria-label="Project category">'+''.join(f'<button type="button" class="filter" data-filter="{x}" aria-pressed="{str(x=="All").lower()}">{x}</button>' for x in ['All','SaaS','AI','Full-stack','Security'])+'</div><input type="search" id="project-search" class="search" placeholder="Search projects or skills…" aria-label="Search projects"></div><p id="project-count" class="resultcount" role="status" aria-live="polite">'+str(len(projects))+' projects</p><div class="projects">'+''.join(map(card,projects))+'</div><div id="empty-projects" class="panel" hidden><h3>No matching projects</h3><p>Try a different search or category.</p><button class="btn sm" id="reset-search">Clear filters</button></div><div class="actions" style="margin-top:20px">'+btn(GH,'View GitHub profile ↗','sm','target="_blank" rel="noopener noreferrer"')+'</div>')
experience=section('experience',heading('Experience & leadership','Growing through <em>experience.</em>')+'<div class="experiencegrid">'+timeline(exp,'Professional experience')+timeline(lead,'Positions of responsibility')+'</div>')
skills=section('skills',heading('Skills','My developer <em>toolkit.</em>','Technical and professional skills from my résumé and project work.')+'<div class="skillsgrid">'+''.join(f'<div class="panel skill reveal"><div class="skill-icon" aria-hidden="true">{e(icon)}</div><h3>{e(title)}</h3>{tags(vals)}</div>' for icon,title,vals in skillgroups)+'</div>')
awards=section('achievements',heading('Awards & learning','Milestones <em>that matter.</em>')+'''<div class="awardgrid"><article class="panel award gold reveal"><div class="rank">1st<small>Rank</small></div><div><p class="kicker">Software track</p><h3>Jarvis 2.0</h3><p>First rank in the software track.</p></div></article><article class="panel award bronze reveal"><div class="rank">3rd<small>Rank</small></div><div><p class="kicker">24-hour hackathon</p><h3>Design Hackathon</h3><p>Third rank in the design hackathon.</p></div></article></div><div class="certgrid">'''+''.join(f'<article class="panel cert reveal"><span class="certmark" aria-hidden="true">{e(mark)}</span><strong>{e(t)}</strong><p>{e(org)}</p></article>' for mark,t,org in certs)+'''</div><div class="panel community reveal"><h3>Beyond the classroom</h3><p>Student Mentor &amp; Evaluator · Navdisha Yuva Prerna &amp; PitchVerse; DLLE Student Member; NSS volunteer (completed in second year). Campus Ambassador · Persevex.</p><p>Worked on academia–industry collaboration for Smart India Hackathon and participated in AI and automation innovation challenges.</p></div>''')
notes=section('notes',heading('Technical notes','Learning <em>in public.</em>','Short technical reflections based on documented project design.')+'<div class="articlegrid">'+''.join(f'<article class="panel articlecard reveal"><p class="kicker">{e(a["header"])}</p><h3>{e(a["title"])}</h3><p>{e(a["desc"])}</p><a href="notes/{a["id"]}.html">Read note →</a></article>' for a in articles)+'</div>')
contact=f'''<section id="contact" class="wrap"><div class="contactbox reveal"><div><p class="kicker"><i class="dot"></i>Contact</p><h2>Let's build something together.</h2><p>For internships, student initiatives, technical collaborations or professional enquiries, connect with me.</p><div class="actions">{btn('mailto:'+EMAIL,'Send email ↗','primary')}<button class="btn nojs-hide" data-copy="{EMAIL}" type="button">Copy email</button><button class="btn nojs-hide" data-share type="button">Share portfolio</button></div><div class="contactlinks"><a href="mailto:{EMAIL}">{EMAIL}</a>{ext(GH,'GitHub')}{ext(LI,'LinkedIn')}</div></div><aside class="sharebox"><img src="assets/portfolio-qr.png" width="132" height="132" alt="QR code for krish948.github.io" loading="lazy"><div><h3>Scan my portfolio</h3><p>Save or share this link with your network.</p><a href="assets/portfolio-qr.png" download="Krish_Gupta_Portfolio_QR.png">Download QR code ↓</a></div></aside></div></section></main>'''
write('index.html',shell('Krish Gupta — Developer Portfolio & Résumé','Computer Engineering undergraduate in Mumbai. Explore Krish Gupta’s software, AI and security projects, leadership, awards and résumé.',hero+about+work+experience+skills+awards+notes+contact,home=True))
for p in projects:
    prefix='../'; links=btn(repo(p),'View GitHub repository ↗','primary','target="_blank" rel="noopener noreferrer"') if repo(p) else ''
    content=f'''<main class="subpage" id="main-content"><a class="back" href="../index.html#work">← All projects</a><div class="subhero"><p class="kicker"><i class="dot"></i>{e(p["category"])} · {e(p["status"])}</p><h1>{e(p["name"])}</h1><p>{e(p["summary"])}</p><div class="actions">{links}{btn('../recruiter.html','Recruiter view','sm')}</div></div>{visual(p,prefix,True)}<div class="casegrid"><section class="panel"><h2>The problem</h2><p>{e(p["problem"])}</p></section><section class="panel"><h2>Solution approach</h2><p>{e(p["solution"])}</p></section><section class="panel"><h2>Project scope</h2><ul>{''.join(f'<li>{e(s)}</li>' for s in p["features"])}</ul></section><section class="panel"><h2>Technology &amp; workflow</h2>{tags(p["stack"])}<p style="margin-top:12px">{e(' → '.join(p["flow"]))}</p></section><section class="panel full"><h2>Contribution &amp; context</h2><p>{e(p["role"])}</p></section><section class="panel full evidence"><h2>Evidence &amp; current scope</h2><p>{e(p["evidence"])}</p>{'<p style="margin-top:10px">'+ext(repo(p)+'#readme','Repository documentation')+'</p>' if repo(p) else ''}</section></div><div class="actions" style="margin-top:20px">{btn('../index.html#work','Explore other projects')}</div></main>'''
    write(f'projects/{p["id"]}.html',shell(f'{p["name"]} — Krish Gupta',p['summary'],content,f'projects/{p["id"]}.html',prefix))
# Recruiter overview content. Unknown numbers and award metadata are intentionally
# visible edit slots; replace the bracketed fields only with verified details.
def recruiter_project(p):
    case_url=f'projects/{p["id"]}.html'
    gh_url=repo(p)
    demo_url=p.get('demo_url') or p.get('live_url') or p.get('demo') or ''
    def link_slot(url,label,external=False):
        if not url:
            return f'<a href="#" class="recruiter-link-pending" aria-disabled="true" tabindex="-1" title="URL not provided">{e(label)}<span class="sr-only"> (URL pending)</span></a>'
        attrs=' target="_blank" rel="noopener noreferrer"' if external else ''
        return f'<a href="{e(url)}"{attrs}>{e(label)}</a>'
    return f'''<article class="recruiter-project"><h3>{e(p['name'])}</h3><p>{e(p['summary'])}</p>{tags(p['stack'])}<div class="recruiter-project-links" aria-label="{e(p['name'])} links">{link_slot(case_url,'Case study →')}{link_slot(gh_url,'GitHub ↗',True)}{link_slot(demo_url,'Live demo ↗',True)}</div></article>'''
recprojects=''.join(recruiter_project(p) for p in projects[:3])
recskills=[
    ('Frontend',['React','TypeScript','JavaScript']),
    ('Backend & DB',['Node.js','Python','SQL','PostgreSQL','Supabase']),
    ('AI & Automation',['LLM integration','n8n']),
    ('Tools',['Git','Docker']),
]
recskillrows=''.join(f'<div class="recruiter-skill-row"><dt>{e(group)}</dt><dd>{tags(vals)}</dd></div>' for group,vals in recskills)
recawards=[
    ('Jarvis 2.0','1st rank · Software track','[year]','[organizer]','[count]'),
    ('24-hour Design Hackathon','3rd rank','2026','[organizer]','[count]'),
]
recawardrows=''.join(f'''<li class="recruiter-award"><strong>{e(name)}</strong><span class="recruiter-rank">{e(rank)}</span><p class="recruiter-meta">Year: {e(year)} · Organizer: {e(org)} · Team count: {e(count)}</p></li>''' for name,rank,year,org,count in recawards)
reclead=[
    ('Admin Head','CSI','2026 – Present','Coordinated administrative operations and supported [metric] chapter initiatives.'),
    ('Head of Web Development Club','SWDC','2026 – Present','Led web development and collaborative learning across [metric] initiatives.'),
    ('Former Technical Coordinator','E-Cell','2025 – 2026','Supported technical operations for [metric] entrepreneurship events.'),
]
recleadrows=''.join(f'''<li class="recruiter-role"><h3>{e(role)} · {e(org)}</h3><span class="recruiter-tenure">{e(tenure)}</span><p><strong>Impact:</strong> {e(impact)}</p></li>''' for role,org,tenure,impact in reclead)
recexperience=[
    ('Web Development Intern','Persevex LLP','Sep – Dec 2026','Contributed responsive interfaces and application functionality across [metric] practical assignments.',['Web development','Responsive UI','Debugging']),
    ('Student Mentor & Evaluator','Navdisha Yuva Prerna / PitchVerse · VPPCOEVA','Oct 2026','Evaluated [metric] student projects and provided feasibility, technical and presentation feedback.',['Mentoring','Technical evaluation','Communication']),
    ('Campus Ambassador','Persevex','2026','Supported student outreach and raised opportunity awareness among [metric] students.',['Community outreach','Communication','Coordination']),
]
recexperiencerows=''.join(f'''<article class="recruiter-experience"><h3>{e(role)} <span class="recruiter-org">· {e(org)}</span> <span class="recruiter-tenure">({e(tenure)})</span></h3><ul class="recruiter-outcomes"><li>{e(outcome)}</li></ul>{tags(skills_used)}</article>''' for role,org,tenure,outcome,skills_used in recexperience)
rec=f'''<main class="subpage recruiter" id="main-content">
  <a class="back" href="index.html">← Full portfolio</a>
  <div class="subhero">
    <p class="kicker">Recruiter view</p>
    <h1>Krish Gupta.</h1>
    <p class="recruiter-subtitle">Computer Engineering undergraduate · Full-stack development, AI &amp; automation · Mumbai, India</p>
    <div class="actions recruiter-actions">
      {btn(RESUME,'Download résumé ↓','primary','download="Krish_Gupta_Resume.pdf"')}
      {btn(RESUME,'View PDF','','target="_blank" rel="noopener noreferrer"')}
      <button type="button" class="btn nojs-hide" id="print-profile">Print overview</button>
      {btn('mailto:'+EMAIL,'Email Krish')}
    </div>
  </div>
  <div class="recruitergrid">
    <section class="panel full recruiter-profile" aria-labelledby="recruiter-profile-title">
      <h2 id="recruiter-profile-title">Profile</h2>
      <p>Third-year Computer Engineering student with experience in web development, AI-powered solutions, workflow automation, student leadership and mentoring.</p>
      <p class="recruiter-availability"><i class="dot" aria-hidden="true"></i>Open to Software Engineering, Full-Stack &amp; AI Internships</p>
      <div class="recruiter-contact"><a href="mailto:{EMAIL}">{EMAIL}</a><span aria-hidden="true">·</span>{ext(GH,'GitHub')}<span aria-hidden="true">·</span>{ext(LI,'LinkedIn')}</div>
    </section>
    <section class="panel recruiter-education" aria-labelledby="recruiter-education-title">
      <h2 id="recruiter-education-title">Education</h2>
      <h3>Shree L. R. Tiwari College of Engineering</h3>
      <p>B.E. Computer Engineering</p>
      <p class="recruiter-meta">Expected graduation: 2028 · CGPA: 7.85/10</p>
      <div class="recruiter-section-break">
        <h2>Awards</h2>
        <ul class="recruiter-list">{recawardrows}</ul>
      </div>
    </section>
    <section class="panel recruiter-skills-leadership" aria-labelledby="recruiter-skills-title">
      <h2 id="recruiter-skills-title">Technical skills</h2>
      <dl class="recruiter-skill-list">{recskillrows}</dl>
      <div class="recruiter-section-break">
        <h2>Leadership</h2>
        <ul class="recruiter-list">{recleadrows}</ul>
      </div>
    </section>
    <section class="panel full recruiter-projects" aria-labelledby="recruiter-projects-title">
      <div class="recruiter-section-head"><h2 id="recruiter-projects-title">Featured projects</h2><a class="recruiter-all-projects" href="index.html#work">All case studies →</a></div>
      <div class="project-list">{recprojects}</div>
    </section>
    <section class="panel full recruiter-experience-panel" aria-labelledby="recruiter-experience-title">
      <h2 id="recruiter-experience-title">Experience</h2>
      <div class="recruiter-experience-list">{recexperiencerows}</div>
    </section>
  </div>
</main>'''
write('recruiter.html',shell('Recruiter overview — Krish Gupta','Concise professional overview of education, work, leadership, skills, awards and featured projects.',rec,'recruiter.html',recruiter=True))
for a in articles:
    body=f'<main class="subpage articlebody" id="main-content"><a class="back" href="../index.html#notes">← Technical notes</a><div class="subhero"><p class="kicker">{e(a["header"])}</p><h1>{e(a["title"])}</h1><p>{e(a["desc"])}</p></div>'+''.join(f'<section><h2>{e(h)}</h2><p>{e(p)}</p></section>' for h,p in a['body'])+f'<p>Source: {ext(GH+"/"+a["repo"]+"#readme","project repository documentation")}. This note describes architecture and scope, not an independent production audit.</p><div class="actions">{btn("../projects/"+a["project"]+".html","View project case study","primary")}</div></main>'
    write('notes/'+a['id']+'.html',shell(a['title']+' — Krish Gupta',a['desc'],body,'notes/'+a['id']+'.html','../'))
privacy='<main class="subpage articlebody" id="main-content"><a class="back" href="index.html">← Portfolio</a><div class="subhero"><h1>Privacy.</h1><p>This is a static public portfolio hosted on GitHub Pages.</p></div><h2>Local preferences</h2><p>Theme selection is stored in your browser. The knowledge assistant and terminal operate locally; they do not send prompt text to an AI provider or store chat history after a reload.</p><h2>Analytics</h2><p>No portfolio analytics tracker, advertising pixel, cookies or visitor database is configured by this site. GitHub or other external sites may handle requests according to their own policies.</p><h2>Contact and external links</h2><p>Contact buttons open your email application. External links take you to third-party services. Sharing and downloads are initiated by you.</p><button class="btn nojs-hide" type="button" id="reset-preferences">Reset theme preference</button></main>'
write('privacy.html',shell('Privacy — Krish Gupta','Privacy information for the static personal portfolio.',privacy,'privacy.html'))
notfound='<main id="main-content" class="subpage"><div class="subhero"><p class="kicker">404 · Page not found</p><h1>That page moved.</h1><p>Return to the portfolio and find the latest project case studies.</p><div class="actions"><a class="btn primary" href="/">Go home →</a></div></div></main>'
# Use absolute URLs for custom 404 since GitHub serves it at arbitrary nested missing URLs.
write('404.html',shell('Page not found — Krish Gupta','Return to the portfolio.',notfound,'404.html','/'))
data={"base":BASE,"email":EMAIL,"github":GH,"linkedin":LI,"resume":RESUME,"projects":projects,"experience":exp,"leadership":lead,"skills":[[x[1],x[2]] for x in skillgroups],"certifications":[x[1] for x in certs],"awards":["1st rank — Jarvis 2.0 software track","3rd rank — 24-hour Design Hackathon"],"education":"Third-year B.E. Computer Engineering student at Shree L. R. Tiwari College of Engineering, CGPA 7.85/10, expected graduation 2028."}
write('data.js','window.PORTFOLIO = '+json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')+';\n')
write('theme.js','''(() => {try{const t=localStorage.getItem("kg-theme");if(t==="light"||t==="dark")document.documentElement.dataset.theme=t;}catch{} document.documentElement.classList.add("js");})();''')
urls=['','recruiter.html','privacy.html']+[f'projects/{p["id"]}.html' for p in projects]+[f'notes/{a["id"]}.html' for a in articles]
write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE+u}</loc></url>' for u in urls)+'</urlset>\n')
write('robots.txt',f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
write('.nojekyll','')
# Keep the existing, already verified PDF and prebuilt sharing/illustration assets.
print('Generated',len(urls),'indexable pages; PDF SHA-256',PDF_HASH)
