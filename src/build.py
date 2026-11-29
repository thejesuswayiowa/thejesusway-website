"""Builds The Jesus Way website into ../site/  (run: python3 build.py)

Things the director may want to change are in SETTINGS below.
Each page is a block of HTML in PAGES; the header, footer and menu are shared.
"""
import os, shutil, html

# ---------------- SETTINGS ----------------
PHONE = "712-305-5831"
PHONE_LINK = "+17123055831"
EMAIL = "thejesuswayiowa@gmail.com"
MAIL_ADDRESS = "The Jesus Way Ministries<br>315 2nd Ave SE<br>Le Mars, IA 51031"
# Bed availability shown on the home page and Project 5:17 page.
# kind: "open" (green dot) or "wait" (gold dot)
AVAILABILITY = {"kind": "wait", "text": "Call or email for current bed availability at the 2nd Ave House."}
YEAR = "2026"
# ------------------------------------------

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "site")

NAV = [("about.html", "About"), ("project-517.html", "Project 5:17"),
       ("harbor-house.html", "Harbor House"), ("ground-zero-ranch.html", "Ground Zero Ranch"),
       ("get-involved.html", "Get Involved"), ("resources.html", "Resources")]

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{TITLE}}</title>
<meta name="description" content="{{DESC}}">
<link rel="icon" href="assets/favicon.png">
<meta property="og:title" content="{{TITLE}}">
<meta property="og:description" content="{{DESC}}">
<meta property="og:image" content="assets/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&family=Zilla+Slab:ital,wght@0,600;0,700;1,500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="index.html"><img src="assets/logo.png" alt="" width="52" height="52"><span>The Jesus Way<small>Christian Discipleship &amp; Re-Entry Ministries</small></span></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="mainnav">Menu</button>
<nav class="main" id="mainnav" aria-label="Main">{{NAV}}<a class="btn" href="referrals.html"{{CTA_CUR}}>Refer or Apply</a></nav>
</div></header>
<main>
"""

FOOT = """</main>
<footer><div class="wrap">
<div>
<p class="verse">&ldquo;I am the way, the truth, and the life: no man cometh unto the Father, but by me.&rdquo; <span style="font-style:normal;font-size:15px">John 14:6</span></p>
<p>The Jesus Way Ministries is a Christian discipleship and re-entry ministry in Le Mars, Iowa, helping men coming home from prison rebuild their lives on Christ.</p>
</div>
<div>
<h3>Contact</h3>
<ul>
<li>Phone: <a href="tel:{{PHONE_LINK}}">{{PHONE}}</a></li>
<li>Email: <a href="mailto:{{EMAIL}}">{{EMAIL}}</a></li>
</ul>
</div>
<div>
<h3>Quick links</h3>
<ul>
<li><a href="referrals.html">For counselors &amp; officers</a></li>
<li><a href="apply.html">Apply online</a></li>
<li><a href="project-517.html">Project 5:17 housing</a></li>
<li><a href="get-involved.html">Pray, give or volunteer</a></li>
<li><a href="about.html#beliefs">What we believe</a></li>
</ul>
</div>
<p class="legal">&copy; {{YEAR}} The Jesus Way, an Iowa nonprofit corporation. The Jesus Way Ministries is not a 501(c)(3) organization, so gifts are not tax-deductible. Residence in our homes is part of a ministry program, not a rental tenancy.</p>
</div></footer>
<script>
{
const b=document.querySelector('.menu-btn'),n=document.getElementById('mainnav');
if(b&&n){b.addEventListener('click',()=>{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)})}
// Show/hide follow-up questions (data-show="fieldname=value" on a wrapper)
const sync=()=>{document.querySelectorAll('[data-show]').forEach(el=>{const[k,v]=el.dataset.show.split('=');const c=document.querySelector('[name="'+k+'"]:checked');el.classList.toggle('hidden',!(c&&c.value===v))})};
document.addEventListener('change',sync);sync();
// Forms only submit on the live site (Netlify). Anywhere else, show a preview note instead.
const live=/thejesuswayiowa\\.com$|netlify\\.app$/.test(location.hostname);
document.querySelectorAll('form[data-netlify]').forEach(f=>f.addEventListener('submit',e=>{
 if(live)return;e.preventDefault();
 let m=f.querySelector('.preview-msg');if(!m){m=document.createElement('p');m.className='preview-msg';f.appendChild(m)}
 m.textContent='Preview only: on the live website this form will be sent to The Jesus Way Ministries.';}));
}
</script>
</body>
</html>
"""

def avail():
    k = AVAILABILITY["kind"]
    return f'<div class="status{" wait" if k=="wait" else ""}"><i></i><span>{AVAILABILITY["text"]} <a href="tel:{PHONE_LINK}">{PHONE}</a></span></div>'

def pagehead(tag, title, sub):
    return f"""<section class="pagehead"><div class="wrap">{f'<span class="tag">{tag}</span>' if tag else ''}<h1>{title}</h1><p>{sub}</p></div></section>"""

# ---------- form helpers ----------
def txt(name, label, hint="", kind="text", req=False, area=False):
    r = " required" if req else ""
    h = f'<span class="hint">{hint}</span>' if hint else ""
    if area:
        return f'<label>{label}{h}<textarea name="{name}"{r}></textarea></label>'
    return f'<label>{label}{h}<input type="{kind}" name="{name}"{r}></label>'

def radio(name, q, options=("Yes", "No"), req=False):
    r = " required" if req else ""
    o = "".join(f'<label><input type="radio" name="{name}" value="{html.escape(x)}"{r if i==0 else ""}> {x}</label>' for i, x in enumerate(options))
    return f'<p class="q">{q}</p><div class="opts" role="radiogroup">{o}</div>'

def checks(name, q, options):
    o = "".join(f'<label><input type="checkbox" name="{name}" value="{html.escape(x)}"> {x}</label>' for x in options)
    return f'<p class="q">{q}</p><div class="opts">{o}</div>'

def show(cond, inner):
    return f'<div data-show="{cond}">{inner}</div>'

def form_open(name, extra=""):
    return f'<form class="f" name="{name}" method="POST" action="thanks.html" data-netlify="true" netlify-honeypot="company"{extra}><input type="hidden" name="form-name" value="{name}"><p class="hidden"><label>Leave this empty: <input name="company"></label></p>'

ROAD = """<svg class="road" viewBox="0 80 600 350" role="img" aria-label="A winding road leading to a house at sunrise">
<circle class="sun" cx="410" cy="170" r="66" fill="#f2b544"/>
<path d="M0 430 C50 320 150 232 310 214 C450 200 550 300 600 430Z" fill="#5cbfc3"/>
<path d="M20 430 C90 330 230 280 370 262 C480 250 570 340 590 430Z" fill="#8fd4d6"/>
<path d="M80 430 C150 360 420 350 360 285 C330 252 300 236 318 214 L332 214 C322 236 352 252 392 282 C470 340 330 380 500 430Z" fill="#fff"/>
<path d="M80 430 C150 360 420 350 360 285 C330 252 300 236 318 214" fill="none" stroke="#2a9fa4" stroke-width="3"/>
<path d="M500 430 C330 380 470 340 392 282 C352 252 322 236 332 214" fill="none" stroke="#2a9fa4" stroke-width="3"/>
<g transform="translate(296 168)">
<rect x="0" y="22" width="56" height="34" fill="#12585b"/>
<path d="M-6 24 L28 0 L62 24Z" fill="#0d4245"/>
<rect x="9" y="31" width="12" height="12" fill="#f2b544"/><rect x="34" y="34" width="12" height="22" fill="#f2b544"/>
<rect x="26" y="-16" width="4" height="18" fill="#fff"/><rect x="21" y="-11" width="14" height="4" fill="#fff"/>
</g>
</svg>"""

WAVE = '<svg class="wave" viewBox="0 0 1200 36" preserveAspectRatio="none" aria-hidden="true"><path d="M0 36 C300 0 900 0 1200 36Z"/></svg>'

PAGES = {}

# ---------------- HOME ----------------
PAGES["index.html"] = ("The Jesus Way | Christian Discipleship & Re-Entry Ministries",
"Christian discipleship and re-entry housing in Le Mars, Iowa, for men coming home from prison and any man ready to rebuild.", f"""
<section class="hero"><div class="wrap">
<div>
<h1>A new start for men ready to rebuild</h1>
<p>The Jesus Way Ministries is a Christian discipleship and re-entry ministry in Le Mars, Iowa. Our first calling is men coming home from prison, but our door is open to any man ready to rebuild his life. We give men a stable home, a church family, and accountability while they find work and rebuild their lives on Christ.</p>
<div class="actions"><a class="btn gold" href="referrals.html">Refer someone or apply</a><a class="btn ghost" href="project-517.html">See the program</a></div>
<p class="verse">&ldquo;Therefore, if anyone is in Christ, he is a new creation. The old has passed away; behold, the new has come.&rdquo; 2 Corinthians 5:17</p>
</div>
{ROAD}
</div></section>

<section class="band"><div class="wrap">
<h2>How can we help you?</h2>
<div class="grid paths">
<div class="card"><h3>I'm a counselor or officer</h3><p>Refer a man in two minutes, download the application packet, or check whether we have a bed.</p><a class="more" href="referrals.html">Counselor &amp; officer portal &rarr;</a></div>
<div class="card"><h3>I want to apply</h3><p>Read the house rules, sign the acknowledgement, then apply online or with the PDF packet.</p><a class="more" href="referrals.html#ways">Ways to apply &rarr;</a></div>
<div class="card"><h3>I'm family of someone inside</h3><p>Learn how the home works and how you can support your loved one as he comes home.</p><a class="more" href="resources.html#families">For families &rarr;</a></div>
<div class="card"><h3>I want to help</h3><p>Pray with us, give, volunteer, or hire a man who is ready to work.</p><a class="more" href="get-involved.html">Get involved &rarr;</a></div>
</div>
</div></section>

<section class="band tint"><div class="wrap">
<h2 style="text-align:center">One ministry, different levels of care</h2>
<p class="lead" style="text-align:center;margin:0 auto 28px">Each home and program meets men where they are, with a different level of care, all built on the same foundation.</p>
<div class="tree">
<div class="trunk"><img src="assets/logo.png" alt="" width="76" height="76"><h3>The Jesus Way Ministries</h3></div>
<svg class="limbs" viewBox="0 0 1100 44" preserveAspectRatio="none" aria-hidden="true"><path d="M550 0 V18 M550 18 C550 30 183 22 183 44 M550 18 V44 M550 18 C550 30 917 22 917 44"/></svg>
<div class="branches">
<div class="card"><span class="chip open">Open now</span><h3>Project 5:17 Housing</h3><p>Christ-centered sober living for men coming home from prison and others ready to rebuild, with church, Bible study, and one-on-one discipleship.</p><a class="more" href="project-517.html">Learn more &rarr;</a></div>
<div class="card"><span class="chip plan">Planned</span><h3>Harbor House</h3><p>Structured re-entry homes where the gospel is freely offered, but church is an open invitation, not a requirement.</p><a class="more" href="harbor-house.html">Learn more &rarr;</a></div>
<div class="card"><span class="chip vision">Vision</span><h3>Ground Zero Ranch</h3><p>A future residential ranch where men can get sober and grow in Christ before moving on to transitional housing.</p><a class="more" href="ground-zero-ranch.html">Learn more &rarr;</a></div>
</div>
</div>
</div></section>

<section class="band"><div class="wrap two">
<div>
<h2>What life in the home looks like</h2>
<ul class="checks">
<li>A furnished home with utilities, phone, internet, and TV included</li>
<li>Sunday worship together at a local church</li>
<li>House Bible study every other Thursday and a monthly one-on-one with the director</li>
<li>A shared kitchen kept stocked through local food pantries, so no one goes hungry while looking for work</li>
<li>Steady work (most men find a job within about 30 days), a 9:30 p.m. curfew, and a sober, accountable home that everyone helps keep clean</li>
</ul>
<a class="btn" href="project-517.html">Program details</a>
</div>
<div>
<h2>For counselors and officers</h2>
<p>We work with prison counselors, case managers, and parole and probation officers across Iowa. Send us a referral, or download the application packet to give to your client.</p>
{avail()}
<a class="btn" href="referrals.html">Go to the portal</a>
</div>
</div></section>

<section class="band deep"><div class="wrap two">
<div><h2>Why &ldquo;The Jesus Way&rdquo;?</h2>
<p>Jesus didn't disciple from a distance. He called men &ldquo;that they should be with him&rdquo; (Mark 3:14). He lived with them, ate with them, invested in them personally, and corrected them when they went wrong. We want to do ministry the way He did: by coming alongside each man.</p>
<p>The name also points to the One we follow. Jesus said, &ldquo;I am the way, the truth, and the life&rdquo; (John 14:6). Housing, jobs and accountability matter, but only Christ can make a man new.</p>
<p><a href="about.html#the-way">How we do ministry &rarr;</a></p></div>
<div><h2>The good news</h2>
<p>Every one of us has sinned and fallen short of the glory of God. Jesus Christ, God the Son, lived the perfect life we could not live, died in the place of sinners, and rose again. Everyone who repents and trusts in Him is forgiven and made new, by grace alone through faith alone.</p>
<p><a href="about.html#beliefs">Read what we believe &rarr;</a></p></div>
</div></section>
""")

# ---------------- ABOUT ----------------
BELIEFS = [
("The Bible", "Scripture is the inspired, inerrant Word of God and the only sufficient, certain and infallible rule of faith and life."),
("God", "There is one living and true God, eternally existing in three persons: Father, Son, and Holy Spirit."),
("God's sovereignty", "God rules over all things according to His wise and holy purpose, and works all things for His glory and the good of His people."),
("Sin", "All people fell in Adam and are, by nature, dead in sin and unable to save themselves."),
("Jesus Christ", "Jesus is fully God and fully man. He lived without sin, died as a substitute for sinners, rose bodily from the dead, and will return in glory."),
("Salvation", "Salvation is by grace alone, through faith alone, in Christ alone. Those God saves He also keeps to the end."),
("The Christian life", "Believers turn from sin, grow in holiness by the Spirit, and do good works as the fruit of faith, not the root of it."),
("The church", "Christ gathers His people into local churches, where the Word is preached, believers are baptized, and the Lord's Supper is observed."),
]
PAGES["about.html"] = ("About | The Jesus Way Ministries", "Who we are, why we started, and what we believe.",
pagehead("About us", "Who we are", "A small ministry with a simple aim: point men coming home from prison to Jesus, and walk with them while they rebuild.") + WAVE + f"""
<section class="band"><div class="wrap two">
<div>
<h2>Our story</h2>
<p>The Jesus Way Ministries began in Le Mars, Iowa, when director Jeremiah Crosby opened a home to men being released on parole who had nowhere stable to go. For the past several years the ministry has quietly housed, discipled, and worked alongside men as they find jobs, join a church, and learn to live faithfully.</p>
<p>That home became Project 5:17, named for 2 Corinthians 5:17. Our hope is to grow, adding homes and programs, so that more men can hear the gospel and get a real second chance.</p>
<p>The Jesus Way Ministries is legally registered as The Jesus Way, an Iowa nonprofit corporation.</p>
</div>
<div>
<img src="assets/logo.png" class="logo-big" alt="The Jesus Way logo" width="420" height="420" style="display:block;margin:0 auto;max-width:360px">
</div>
</div></section>
<section class="band deep" id="the-way"><div class="wrap">
<h2>Ministry the way Jesus did it</h2>
<p class="lead" style="color:#d4ecea">Our name means more than a slogan. Jesus didn't run a program from an office. He called men &ldquo;that they should be with him&rdquo; (Mark 3:14), and He shared life with them. That is the pattern we follow.</p>
<div class="grid" style="margin-top:22px">
<div class="card"><h3>We live alongside</h3><p>Jesus lived with His disciples. We share life with the men we serve: church, Bible study, and the ups and downs of everyday life.</p></div>
<div class="card"><h3>We invest personally</h3><p>Jesus poured Himself into a few. We know each man by name and meet with him one-on-one.</p></div>
<div class="card"><h3>We correct in love</h3><p>Jesus corrected His disciples directly when they went wrong. We hold men accountable because we care where they're headed.</p></div>
<div class="card"><h3>We point to Christ</h3><p>Jesus is the Way. Everything we do aims to bring men to Him and help them follow Him for life.</p></div>
</div>
</div></section>
<section class="band tint" id="beliefs"><div class="wrap">
<h2>What we believe</h2>
<p class="lead">Our beliefs follow the Second London Baptist Confession of Faith (1689). Here is a short summary.</p>
<div class="grid">{''.join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t,d in BELIEFS)}</div>
<p style="margin-top:22px">The full Statement of Faith, including our statement on marriage and sexuality, is part of the <a href="forms/project-517-application-packet.pdf">Project 5:17 Application Packet (PDF)</a>.</p>
</div></section>
""")

# ---------------- PROJECT 5:17 ----------------
PAGES["project-517.html"] = ("Project 5:17 Housing | The Jesus Way Ministries", "State-approved, Christ-centered sober living in Le Mars, Iowa.",
pagehead("Open now", "Project 5:17 Housing", "State-approved, Christ-centered sober living, built around church, work, and accountability.") + WAVE + f"""
<section class="band"><div class="wrap two">
<div>
<h2>A home with a purpose</h2>
<p>Project 5:17 homes are state-approved residences. Our first calling is men coming home from prison, but our door is open to any man ready to rebuild his life. Each man gets a stable, sober place to live while he finds work, joins a church, and grows as a follower of Christ.</p>
<div class="facts">
<div class="fact"><b>$500</b><span>monthly program dues, or $115 weekly / $230 every two weeks</span></div>
<div class="fact"><b>30 days</b><span>goal for finding work. Until then, job hunting is your full-time job.</span></div>
<div class="fact"><b>3+ months</b><span>preferred commitment, and always subject to parole or probation terms for men under supervision</span></div>
</div>
<p class="small">The first month's dues are normally due on arrival. The director can waive this case by case.</p>
</div>
<div>
<img src="assets/project517-logo.png" class="logo-big" alt="Project 5:17 logo" width="400" height="400" style="display:block;margin:0 auto;max-width:320px">
</div>
</div></section>

<section class="band tint"><div class="wrap two">
<div>
<h2>Included</h2>
<ul class="checks">
<li>A furnished room, shared by no more than two men</li>
<li>All utilities paid</li>
<li>Landline phone, a computer with internet, and TV</li>
</ul>
</div>
<div>
<h2>The weekly rhythm</h2>
<ul class="checks">
<li><b>Sunday:</b> worship together at Le Mars Bible Church</li>
<li><b>Every other Thursday, 6 p.m.:</b> house Bible study</li>
<li><b>Monthly:</b> one-on-one discipleship with the director</li>
<li><b>Ongoing:</b> the Fundamentals of the Faith workbook and daily devotions</li>
</ul>
</div>
</div></section>

<section class="band"><div class="wrap two">
<div>
<h2>Expectations</h2>
<ul class="checks">
<li>Stay sober: random drug and alcohol testing</li>
<li>Work toward a job from day one. We expect most men to be working within 30 days. If it takes longer, that's okay as long as you're actively and seriously looking, and the director can see it. Staying without work and without real effort isn't an option.</li>
<li>Be home by the 9:30 p.m. curfew</li>
<li>Follow all parole or probation conditions, if you are under supervision</li>
<li>Share your phone's location with the director if you have a smartphone</li>
<li>Pick up food from local food pantries so the house stays stocked for everyone. Food you buy for yourself is yours.</li>
<li>Every man chips in to keep the house clean</li>
<li>Respect the other men and the home</li>
</ul>
<p>Read the full house rules in the <a href="forms/project-517-application-packet.pdf">Project 5:17 Application Packet (PDF)</a> or on the <a href="apply.html">online application</a>.</p>
</div>
<div>
<h2>Who we can accept</h2>
<p>Our first calling is men coming home from prison, including men on parole or probation who need a state-approved place to live. But our door is open to any man who wants to live sober and is willing to take part in church and Bible study. Every applicant is considered case by case.</p>
<div class="note">We are not able to accept men with sexual offenses. Violent charges are considered case by case. Men on parole or probation must be approved by their officer.</div>
<a class="btn" href="referrals.html">Refer or apply</a>
</div>
</div></section>

<section class="band tint" id="houses"><div class="wrap">
<h2>Our homes</h2>
{avail()}
<div class="grid">
<div class="card"><span class="chip open">Open</span><h3>2nd Ave House</h3><p>Le Mars, Iowa. Three bedrooms, up to six men.</p></div>
<div class="card"><span class="chip vision">Future</span><h3>More homes</h3><p>As God provides, we hope to open more Project 5:17 homes. Each will be listed here by its street name.</p></div>
</div>
</div></section>
""")

# ---------------- HARBOR HOUSE ----------------
PAGES["harbor-house.html"] = ("Harbor House | The Jesus Way Ministries", "Planned structured re-entry homes from The Jesus Way Ministries.",
pagehead("Planned", "Harbor House", "Structured re-entry homes for men who need a safe place to land, with the gospel freely offered and church as an open invitation.") + WAVE + f"""
<section class="band"><div class="wrap two">
<div>
<h2>A safe harbor</h2>
<p>Not every man coming home is ready to commit to a church-based program, but every man needs a stable place to live, structure, and people who care. Harbor House is being planned for men in that situation.</p>
<ul class="checks">
<li>Structured program with house rules, sobriety, and accountability</li>
<li>Work expected, with help finding a job</li>
<li>The gospel shared freely, and an open invitation to church and Bible study</li>
<li>Church attendance is <b>not</b> required</li>
</ul>
</div>
<div>
<h2>Where</h2>
<p>Harbor House homes will open wherever God provides a house and a need. Locations will be listed here as they open.</p>
<div class="note">Harbor House is not open yet. If you are a counselor or officer and have men who would fit, please let us know. It helps us plan.</div>
<a class="btn" href="referrals.html#refer">Tell us about a man who would fit</a>
</div>
</div></section>
""")

# ---------------- RANCH ----------------
PAGES["ground-zero-ranch.html"] = ("Ground Zero Ranch | The Jesus Way Ministries", "Our vision for a residential discipleship and recovery ranch.",
pagehead("Vision", "Ground Zero Ranch", "A dream we are praying over: a place in the country where men can get sober, meet Christ, and start over from the ground up.") + WAVE + """
<section class="band"><div class="wrap two">
<div>
<h2>The vision</h2>
<p>Many men need more than a bed when they first get sober. They need time away, hard work, and daily discipleship. Ground Zero Ranch would give men a residential setting built around Scripture, work, and accountability.</p>
<ol class="steps">
<li><span><b>Phase 1: the first 60 days</b>Live at the ranch, get sober, and build a foundation in God's Word.</span></li>
<li><span><b>Phase 2: growing and serving</b>Deeper discipleship, responsibility, and preparing for work.</span></li>
<li><span><b>Next: transitional housing</b>Move into a Project 5:17 home, find a job, and join a local church.</span></li>
</ol>
</div>
<div>
<h2>How you can be part of it</h2>
<p>The details are still being worked out, and we want to follow the Lord's leading. If this vision stirs something in you, we would love to hear from you, especially if you can help with land, buildings, experience running a program like this, or prayer.</p>
<a class="btn" href="get-involved.html#contact">Contact us about the ranch</a>
</div>
</div></section>
""")

# ---------------- REFERRALS PORTAL ----------------
PAGES["referrals.html"] = ("Refer or Apply | The Jesus Way Ministries", "Referral portal for prison counselors, case managers, parole and probation officers, and applicants.",
pagehead("For counselors, officers & applicants", "Refer or apply", "Everything you need to refer a man to Project 5:17, in whatever way works where you are.") + WAVE + f"""
<section class="band"><div class="wrap two">
<div>
<h2>How it works</h2>
<ol class="steps">
<li><span><b>Read the house rules and sign the acknowledgement</b>He reads exactly what he is applying to, then signs that he has read, understands, and agrees.</span></li>
<li><span><b>Complete the application</b>On paper, in the PDF, or online.</span></li>
<li><span><b>We review it</b>The director reads every application and may run a background check. No application is considered without the signed acknowledgement.</span></li>
<li><span><b>Phone interview</b>We talk with the applicant, and with his counselor if helpful.</span></li>
<li><span><b>Parole or probation approval</b>If he is under supervision, his officer must approve the home.</span></li>
<li><span><b>Move in</b>We set a move-in date and welcome him home.</span></li>
</ol>
</div>
<div>
<h2>Before you refer</h2>
{avail()}
<ul class="checks">
<li>First for men coming home from prison, and open case by case to any man ready to rebuild</li>
<li>Willing to stay sober, work, and take part in church and Bible study</li>
<li>$500 monthly program dues (weekly and biweekly options)</li>
</ul>
<div class="note">We cannot accept men with sexual offenses. Violent charges are considered case by case, so please tell us about them.</div>
<p>Questions? Call <a href="tel:{PHONE_LINK}">{PHONE}</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div>
</div></section>

<section class="band tint" id="ways"><div class="wrap">
<h2>Ways to apply</h2>
<p class="lead">Use whichever fits. Either way, he reads the house rules and signs the acknowledgement before he applies.</p>
<div class="note">An application will not be considered without a signed acknowledgement that he has read, understands, and agrees to the house rules and guidelines.</div>
<div class="grid ways">
<div class="card"><h3>Application packet (PDF)</h3><p>One packet: the house rules first, then the signed acknowledgement, then the application. Print it and fill it out by hand, or type right into the PDF. Return the <b>whole packet</b> by email to <a href="mailto:{EMAIL}">{EMAIL}</a> or <a href="#upload">upload it here</a>.</p><div class="dl"><a class="btn ghost" href="forms/project-517-application-packet.pdf">Download the packet (PDF)</a></div></div>
<div class="card"><h3>Apply online</h3><p>Read the house rules on the website, sign the acknowledgement, then fill out the application. A counselor or family member can do it with him.</p><div class="dl"><a class="btn" href="apply.html">Start the online application</a></div></div>
</div>
</div></section>

<section class="band" id="refer"><div class="wrap">
<h2>Quick referral for counselors and officers</h2>
<p class="lead">Two minutes. Tell us about the man and we will follow up with you.</p>
{form_open("referral")}
<fieldset><legend>About you</legend>
<div class="cols">{txt("referrer_name","Your name",req=True)}{txt("referrer_role","Your role",hint="e.g. prison counselor, PO, case manager")}</div>
<div class="cols">{txt("referrer_org","Facility or office")}{txt("referrer_phone","Phone",kind="tel")}</div>
{txt("referrer_email","Email",kind="email",req=True)}
</fieldset>
<fieldset><legend>About the man you're referring</legend>
<div class="cols">{txt("client_name","Full name",req=True)}{txt("client_doc","Iowa DOC number (if any)")}</div>
<div class="cols">{txt("client_location","Current facility or location")}{txt("client_release","Expected release date",kind="date")}</div>
{radio("client_status","Supervision",("Parole","Probation","Work release","None","Other / not sure"))}
{radio("client_sex_offense","Does he have any sexual offense?",("No","Yes","Not sure"),req=True)}
{radio("client_violent","Does he have any violent charges?",("No","Yes","Not sure"),req=True)}
{show("client_violent=Yes", txt("client_violent_details","Briefly, what happened?",area=True))}
{radio("client_program","Which home would fit best?",("Project 5:17 (church-based)","Harbor House (when open)","Not sure"))}
{txt("client_notes","Anything else we should know?",area=True)}
</fieldset>
<button class="btn" type="submit">Send referral</button>
</form>
</div></section>

<section class="band tint" id="upload"><div class="wrap">
<h2>Upload a completed packet</h2>
<p class="lead">Already filled out the packet on paper or in the PDF? Send it here instead of email. Please include the signed acknowledgement page.</p>
{form_open("application-upload", ' enctype="multipart/form-data"')}
<fieldset><legend>Upload</legend>
<div class="cols">{txt("applicant_name","Applicant's full name",req=True)}{txt("sender_name","Your name (if not the applicant)")}</div>
<div class="cols">{txt("sender_email","Your email",kind="email",req=True)}{txt("sender_phone","Your phone",kind="tel")}</div>
<label>Completed packet<span class="hint">The PDF, or photos of the pages, including the signed acknowledgement page. Up to 8 MB total.</span><input type="file" name="packet_file" accept=".pdf,image/*" required style="margin-top:8px"></label>
<label>More pages (optional)<input type="file" name="more_pages_1" accept=".pdf,image/*" style="margin-top:8px"></label>
<label>More pages (optional)<input type="file" name="more_pages_2" accept=".pdf,image/*" style="margin-top:8px"></label>
</fieldset>
<button class="btn" type="submit">Upload</button>
<p class="formnote">Files are sent over a secure connection and are seen only by the ministry director.</p>
</form>
</div></section>
""")

# ---------------- ONLINE APPLICATION ----------------
YN = ("Yes", "No")
RULES_HTML = open(os.path.join(HERE, "house-rules.html"), encoding="utf-8").read()
ACK_ITEMS = [
 "Program dues are $500 per month, and the first month is due on arrival unless the director approves otherwise.",
 "Residence in the home is part of a ministry program and is not a rental tenancy.",
 "I may be dismissed at any time for violating these expectations, and the ministry may share information about my progress and any violations with my parole or probation officer, if I have one.",
 "I consent to random drug and alcohol testing and to inspection of my belongings.",
 "If I have a smartphone, I will share my location with the director through Google Maps while I live in the home.",
]
ACK = "".join(f'<label><input type="checkbox" name="ack_{i+1}" value="Agreed" required> {t}</label>' for i, t in enumerate(ACK_ITEMS))
APP = f"""
<section class="band"><div class="wrap">
<div class="note" style="max-width:760px">Applying takes three steps: read the house rules, sign the acknowledgement, then fill out the application. The application opens once the acknowledgement is signed. An application will not be considered without a signed acknowledgement. Your answers are sent over a secure connection and seen only by the ministry director. We do not ask for your Social Security number.</div>
{form_open("application")}
<fieldset><legend>Step 1: Read the house rules</legend>
<p>Please read all of this before you apply. It explains how the home runs, what is expected of you, and what we believe. Prefer paper? <a href="forms/project-517-application-packet.pdf">Download the packet (PDF)</a>.</p>
<div class="rules" id="rules" tabindex="0" aria-label="Project 5:17 Ministry Overview, House Rules, and Statement of Faith">
<h3 style="margin-top:0">Project 5:17: Ministry Overview, House Rules, and Statement of Faith</h3>
{RULES_HTML}
<p class="rules-end">End of the house rules.</p>
</div>
<p class="formnote" id="scrollnote">Scroll to the end of the house rules to continue.</p>
</fieldset>
<fieldset id="ack"><legend>Step 2: Resident Acknowledgement and Consent</legend>
<p>I have read the Project 5:17 Ministry Overview, House Rules, and Statement of Faith. I understand what is expected of me if I live at Project 5:17, and I am willing to comply with these expectations. I understand that:</p>
<div class="opts" style="flex-direction:column;align-items:stretch">{ACK}
<label><input type="checkbox" name="ack_agree" value="Agreed" required> <b>I have read, understand, and agree to the house rules and guidelines.</b></label></div>
<div class="cols">{txt("ack_signature","Applicant's full name as signature",req=True)}{txt("ack_date","Date",kind="date",req=True)}</div>
<button type="button" class="btn" id="continue">Continue to the application</button>
<p class="formnote" id="ackmsg" role="status"></p>
</fieldset>
<div id="app-steps">
<h2 style="margin:8px 0 18px">Step 3: The application</h2>
<fieldset><legend>Who is filling this out?</legend>
{radio("filled_by","I am…",("The applicant","A counselor or officer helping him","A family member or friend helping him"),req=True)}
{show("filled_by=A counselor or officer helping him", '<div class="cols">'+txt("helper_name","Your name")+txt("helper_contact","Your phone or email")+'</div>')}
{show("filled_by=A family member or friend helping him", '<div class="cols">'+txt("helper_name_family","Your name")+txt("helper_contact_family","Your phone or email")+'</div>')}
</fieldset>

<fieldset><legend>1. Applicant information</legend>
{txt("full_name","Full name (first, middle, last)",req=True)}
<div class="cols">{txt("other_names","Other names used")}{txt("dob","Date of birth",kind="date",req=True)}</div>
<div class="cols">{txt("doc_number","Iowa DOC number (if any)")}{txt("current_location","Current facility or location")}</div>
<div class="cols">{txt("release_date","Expected release or available date",kind="date")}{txt("contact","Phone or email to reach you or your counselor",req=True)}</div>
{radio("photo_id","Do you have a state-issued photo ID?",YN)}
{radio("drivers_license","Do you have a driver's license?",YN)}
{show("drivers_license=Yes", radio("license_suspended","Is it suspended or revoked?",YN))}
{radio("marital","Marital status",("Single","Married","Divorced","Separated","Widowed"))}
{radio("children","Do you have children?",YN)}
{show("children=Yes", txt("children_ages","How many, and what ages?"))}
{radio("child_support","Do you pay child support?",YN)}
{show("child_support=Yes", txt("child_support_plan","How will you keep up with it while in the program?"))}
{txt("family","How do you get along with your family?",area=True)}
</fieldset>

<fieldset><legend>2. Supervision and legal status</legend>
{radio("supervision","Current status",("Parole","Probation","Work release","None","Other"))}
<div class="cols">{txt("county","County or district of supervision")}{txt("po","Parole or probation officer (name and phone)")}</div>
{txt("counselor","Prison counselor or case manager (name, facility, phone, email)")}
{radio("pending_charges","Do you have any pending charges or open court cases?",YN)}
{show("pending_charges=Yes", txt("pending_details","County, charge, and court date"))}
{txt("criminal_history","Criminal history",hint="List your convictions, starting with the most recent. Include the charge, the county or state, and the year.",area=True,req=True)}
{radio("sex_offense","Have you ever been convicted of a sexual offense?",YN,req=True)}
{radio("sex_registry","Are you required to register as a sex offender?",YN,req=True)}
{radio("violent_offense","Have you ever been convicted of a violent offense (assault, robbery, weapons, domestic abuse, etc.)?",YN,req=True)}
{txt("legal_explain","If you answered yes to any of the above, please explain",area=True)}
</fieldset>

<fieldset><legend>3. Spiritual background</legend>
{radio("saved","Do you believe you are saved?",("Yes","No","Unsure"))}
{txt("testimony","Describe your conversion or testimony",area=True)}
{txt("relationship_god","Describe your present relationship with God",area=True)}
{txt("church_now","Do you attend church or a Bible study now? Where?")}
{txt("why","Why do you want to be part of Project 5:17?",area=True,req=True)}
{txt("hope","What do you hope to gain while you are here?",area=True)}
{radio("faith_agree","Have you read the Statement of Faith, and are you willing to attend church and Bible study as required?",YN,req=True)}
</fieldset>

<fieldset><legend>4. Education and work</legend>
{radio("diploma","Do you have a high school diploma or GED?",YN)}
{show("diploma=No", radio("want_ged","Would you like to work toward your GED?",YN))}
{txt("skills","Trade skills, licenses, or certifications")}
{txt("jobs","Jobs you have held (most recent first)",area=True)}
{radio("job_lined_up","Do you have a job lined up in Le Mars?",YN)}
{show("job_lined_up=Yes", txt("job_where","Where?"))}
</fieldset>

<fieldset><legend>5. Health</legend>
{radio("meds","Are you taking any prescribed medications?",YN)}
{show("meds=Yes", txt("meds_list","List each medication, the dose, and what it treats",hint="All medications must be approved before arrival and will be kept locked.",area=True))}
{radio("mental_health","Have you been diagnosed with or treated for any mental health condition?",YN)}
{show("mental_health=Yes", txt("mental_health_details","Please describe (this does not automatically disqualify you)",area=True))}
{txt("physical","Any physical limitations or medical needs we should know about?")}
</fieldset>

<fieldset><legend>6. Alcohol, drugs, and addiction</legend>
{checks("struggles","Which have you struggled with? (check all that apply)",("Alcohol","Drugs","Gambling","Pornography / sexual","Other","None"))}
{txt("drug_of_choice","Drugs of choice and date of last use")}
{txt("treatment","Treatment or recovery programs completed (name and year)",area=True)}
</fieldset>

<fieldset><legend>7. Program dues</legend>
<p>Program dues are $500 per month ($115 weekly or $230 every two weeks). We ask that the first month ($500) be paid on arrival; this may be adjusted case by case.</p>
{radio("first_month","How will the first month be covered?",("Savings","Family","Church / sponsor","Not sure yet"))}
{txt("sponsor","Sponsor name and phone (if any)")}
</fieldset>

<fieldset><legend>8. Emergency contact</legend>
<div class="cols">{txt("ec_name","Name and relationship",req=True)}{txt("ec_phone","Phone",kind="tel",req=True)}</div>
{txt("ec_address","Address")}
{radio("ec_share","May we share information with this person if needed?",YN)}
</fieldset>

<fieldset><legend>9. Certification and release</legend>
<p class="q">By submitting, I certify that:</p>
<div class="opts" style="flex-direction:column">
<label><input type="checkbox" name="cert_honest" value="Yes" required> I have answered every question honestly and completely.</label>
<label><input type="checkbox" name="cert_read" value="Yes" required> I have read the Ministry Overview, House Rules, and Statement of Faith, understand them, and am willing to follow them.</label>
<label><input type="checkbox" name="cert_release" value="Yes" required> I authorize The Jesus Way to run a background check and to speak with my parole or probation officer and prison counselor (if any) about my application and, if accepted, my progress in the program.</label>
<label><input type="checkbox" name="cert_false" value="Yes" required> I understand that false or missing information may result in my application being denied or my dismissal from the program.</label>
</div>
<div class="cols">{txt("signature","Applicant's full name as signature",req=True)}{txt("sign_date","Date",kind="date",req=True)}</div>
</fieldset>
<button class="btn" type="submit">Submit application</button>
<p class="formnote">After you submit, the director will contact you or your counselor. Questions? Call {PHONE}.</p>
</div>
</form>
<script>
{{
const rules=document.getElementById('rules'),ack=document.getElementById('ack'),steps=document.getElementById('app-steps'),
 note=document.getElementById('scrollnote'),cont=document.getElementById('continue'),msg=document.getElementById('ackmsg');
steps.classList.add('hidden');ack.disabled=true;
const unlock=()=>{{if(ack.disabled&&rules.scrollTop+rules.clientHeight>=rules.scrollHeight-40){{ack.disabled=false;note.textContent='Thank you for reading. Please complete the acknowledgement below.'}}}};
rules.addEventListener('scroll',unlock);unlock();
cont.addEventListener('click',()=>{{
 const missing=[...ack.querySelectorAll('input[required]')].filter(i=>i.type==='checkbox'?!i.checked:!i.value.trim());
 if(missing.length){{msg.textContent='Please check every box and sign with your full name and the date to continue.';missing[0].focus();return}}
 steps.classList.remove('hidden');cont.classList.add('hidden');msg.textContent='Acknowledgement signed. Please complete the application below.';
 steps.scrollIntoView({{behavior:'smooth'}});
}});
}}
</script>
</div></section>
"""
PAGES["apply.html"] = ("Apply Online | The Jesus Way Ministries", "Online application for Project 5:17 housing.",
pagehead("Project 5:17", "Online application", "Read the house rules, sign the acknowledgement, and apply, all in one place. Allow about 30 minutes.") + WAVE + APP)

# ---------------- GET INVOLVED ----------------
PAGES["get-involved.html"] = ("Get Involved | The Jesus Way Ministries", "Pray, give, volunteer, or hire. Ways to support The Jesus Way Ministries.",
pagehead("", "Get involved", "This work depends on God's people. Here's how you can be part of it.") + WAVE + f"""
<section class="band"><div class="wrap">
<div class="grid">
<div class="card"><h3>Pray</h3><p>Pray for the men in our homes, for their families, and for open doors for new homes and the ranch. Send us your email below and we'll share prayer needs.</p></div>
<div class="card"><h3>Hire</h3><p>Own a business or manage a crew? Our men start looking for work the day they arrive. A second-chance employer can change a man's whole future.</p></div>
<div class="card"><h3>Volunteer</h3><p>Lead or join a Bible study, mentor a man, help with rides to work and appointments, or help with repairs on the homes.</p></div>
<div class="card"><h3>Give items</h3><p>Men often arrive with almost nothing. Work clothes and boots, bedding, toiletries, and bikes are always useful. Please call before dropping off.</p></div>
</div>
</div></section>
<section class="band tint"><div class="wrap two">
<div>
<h2>Give</h2>
<p>Gifts help cover rent, utilities, food, and program costs for men who are just getting on their feet.</p>
<div class="note">The Jesus Way Ministries is a registered Iowa nonprofit but is <b>not</b> a 501(c)(3) organization, so gifts are not tax-deductible.</div>
<p>To give, contact us at <a href="tel:{PHONE_LINK}">{PHONE}</a> or <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div>
<div id="contact">
<h2>Contact us</h2>
{form_open("contact")}
{txt("name","Your name",req=True)}
<div class="cols">{txt("email","Email",kind="email",req=True)}{txt("phone","Phone",kind="tel")}</div>
<label>I'm interested in<select name="topic"><option>Praying</option><option>Volunteering</option><option>Hiring a man</option><option>Giving</option><option>Donating items</option><option>Ground Zero Ranch</option><option>Something else</option></select></label>
{txt("message","Message",area=True)}
<button class="btn" type="submit">Send</button>
</form>
</div>
</div></section>
""")

# ---------------- RESOURCES ----------------
PAGES["resources.html"] = ("Resources | The Jesus Way Ministries", "Helpful resources for men coming home and their families.",
pagehead("", "Resources", "Helpful links for men coming home from prison and for the families who love them.") + WAVE + f"""
<section class="band"><div class="wrap">
<h2>For men coming home</h2>
<div class="grid">
<div class="card"><h3>Jobs</h3><p>IowaWORKS offers job listings, résumé help, and training.</p><a class="more" href="https://www.iowaworks.gov">iowaworks.gov &rarr;</a></div>
<div class="card"><h3>ID and driver's license</h3><p>Get a state ID or reinstate your license through the Iowa Department of Transportation.</p><a class="more" href="https://iowadot.gov">iowadot.gov &rarr;</a></div>
<div class="card"><h3>Iowa Department of Corrections</h3><p>Information on parole, probation, and re-entry in Iowa.</p><a class="more" href="https://doc.iowa.gov">doc.iowa.gov &rarr;</a></div>
<div class="card"><h3>Addiction help, 24/7</h3><p>Free, confidential help finding treatment: SAMHSA's National Helpline, 1-800-662-4357.</p><a class="more" href="https://www.samhsa.gov/find-help/helplines/national-helpline">samhsa.gov &rarr;</a></div>
<div class="card"><h3>In crisis?</h3><p>Call or text 988 any time to reach the Suicide &amp; Crisis Lifeline.</p><a class="more" href="https://988lifeline.org">988lifeline.org &rarr;</a></div>
<div class="card"><h3>Need something local?</h3><p>Ask us about food pantries, churches, and recovery meetings near Le Mars.</p><a class="more" href="tel:{PHONE_LINK}">{PHONE} &rarr;</a></div>
</div>
</div></section>
<section class="band tint" id="families"><div class="wrap two">
<div>
<h2>For families</h2>
<p>Having someone you love come home from prison brings hope and worry together. Here is how you can help.</p>
<ul class="checks">
<li>Encourage him to apply early, before his release date.</li>
<li>Help him gather his ID, Social Security card, and paperwork.</li>
<li>If you can, help with the first month's program dues.</li>
<li>Pray for him, and keep in touch. Stable family relationships matter.</li>
<li>Respect the house rules: visits and outings go through the director.</li>
</ul>
</div>
<div>
<h2>Questions?</h2>
<p>We're glad to talk with families. Call <a href="tel:{PHONE_LINK}">{PHONE}</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<a class="btn" href="referrals.html#ways">Get the application</a>
</div>
</div></section>
""")

# ---------------- THANKS / 404 ----------------
PAGES["thanks.html"] = ("Thank You | The Jesus Way Ministries", "Your message was received.",
pagehead("", "Thank you", "We received it. The director will be in touch soon.") + WAVE + f"""
<section class="band"><div class="wrap"><p class="lead">If it's urgent, call <a href="tel:{PHONE_LINK}">{PHONE}</a>.</p><a class="btn" href="index.html">Back to home</a></div></section>
""")
PAGES["404.html"] = ("Page not found | The Jesus Way Ministries", "Page not found.",
pagehead("", "Page not found", "That page doesn't exist, but the way home is easy to find.") + WAVE +
"""<section class="band"><div class="wrap"><a class="btn" href="index.html">Go to the home page</a></div></section>""")

FIELD_NAMES = {'referrer_name': 'Referrer name', 'referrer_role': 'Referrer role', 'referrer_org': 'Referrer facility or office', 'referrer_phone': 'Referrer phone', 'referrer_email': 'Referrer email', 'client_name': 'Name of man referred', 'client_doc': 'Iowa DOC number', 'client_location': 'Current location', 'client_release': 'Expected release', 'client_status': 'Supervision', 'client_sex_offense': 'Sexual offense', 'client_violent': 'Violent charges', 'client_violent_details': 'Violent charges: what happened', 'client_program': 'Best fit', 'client_notes': 'Notes', 'applicant_name': 'Applicant name', 'sender_name': 'Sent by', 'sender_email': 'Sender email', 'sender_phone': 'Sender phone', 'packet_file': 'Completed packet', 'more_pages_1': 'More pages 1', 'more_pages_2': 'More pages 2', 'ack_1': 'Ack - program dues', 'ack_2': 'Ack - not a rental tenancy', 'ack_3': 'Ack - dismissal and PO contact', 'ack_4': 'Ack - drug testing and inspection', 'ack_5': 'Ack - location sharing', 'ack_agree': 'Agrees to house rules', 'ack_signature': 'Acknowledgement signed by', 'ack_date': 'Acknowledgement date', 'filled_by': 'Filled out by', 'helper_name': 'Helper name', 'helper_contact': 'Helper contact', 'helper_name_family': 'Family helper name', 'helper_contact_family': 'Family helper contact', 'full_name': 'Full name', 'other_names': 'Other names', 'dob': 'Date of birth', 'doc_number': 'Iowa DOC number', 'current_location': 'Current location', 'release_date': 'Release date', 'contact': 'Best contact', 'photo_id': 'Has photo ID', 'drivers_license': 'Has drivers license', 'license_suspended': 'License suspended', 'marital': 'Marital status', 'children': 'Has children', 'children_ages': 'Children and ages', 'child_support': 'Pays child support', 'child_support_plan': 'Child support plan', 'family': 'Family relationships', 'supervision': 'Supervision', 'county': 'Supervision county', 'po': 'Parole or probation officer', 'counselor': 'Prison counselor or case manager', 'pending_charges': 'Pending charges', 'pending_details': 'Pending charge details', 'criminal_history': 'Criminal history', 'sex_offense': 'Sexual offense conviction', 'sex_registry': 'Must register as sex offender', 'violent_offense': 'Violent offense conviction', 'legal_explain': 'Legal explanation', 'saved': 'Believes he is saved', 'testimony': 'Testimony', 'relationship_god': 'Relationship with God', 'church_now': 'Current church', 'why': 'Why Project 517', 'hope': 'Hopes to gain', 'faith_agree': 'Will attend church and Bible study', 'diploma': 'Diploma or GED', 'want_ged': 'Wants GED', 'skills': 'Skills and certifications', 'jobs': 'Work history', 'job_lined_up': 'Job lined up', 'job_where': 'Job location', 'meds': 'Prescribed medications', 'meds_list': 'Medication list', 'mental_health': 'Mental health history', 'mental_health_details': 'Mental health details', 'physical': 'Physical or medical needs', 'struggles': 'Has struggled with', 'drug_of_choice': 'Drug of choice and last use', 'treatment': 'Treatment programs', 'first_month': 'First month dues covered by', 'sponsor': 'Sponsor', 'ec_name': 'Emergency contact', 'ec_phone': 'Emergency contact phone', 'ec_address': 'Emergency contact address', 'ec_share': 'May share info with emergency contact', 'cert_honest': 'Certifies answers are honest', 'cert_read': 'Certifies read the house rules', 'cert_release': 'Authorizes background check and contact', 'cert_false': 'Understands false info policy', 'signature': 'Application signed by', 'sign_date': 'Application date', 'name': 'Name', 'email': 'Email', 'phone': 'Phone', 'topic': 'Interested in', 'message': 'Message'}

def rename_fields(page):
    import re
    def sub(m):
        k=m.group(2)
        return m.group(1)+FIELD_NAMES.get(k,k)+m.group(3)
    page=re.sub(r'(<(?:input|textarea|select)[^>]*? name=")([^"]+)(")',sub,page)
    page=re.sub(r'(data-show=")([^="]+)(=)',sub,page)
    return page

def build():
    if os.path.isdir(OUT):
        for f in os.listdir(OUT):
            p = os.path.join(OUT, f)
            if f in ("assets", "forms"):
                continue
            os.remove(p) if os.path.isfile(p) else shutil.rmtree(p)
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    shutil.copy(os.path.join(HERE, "site.css"), os.path.join(OUT, "assets", "site.css"))
    for fname, (title, desc, body) in PAGES.items():
        nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == fname else ""}>{t}</a>' for h, t in NAV)
        page = (HEAD.replace("{{TITLE}}", html.escape(title)).replace("{{DESC}}", html.escape(desc))
                .replace("{{NAV}}", nav).replace("{{CTA_CUR}}", ' aria-current="page"' if fname in ("referrals.html", "apply.html") else "")
                + body + FOOT.replace("{{PHONE}}", PHONE).replace("{{PHONE_LINK}}", PHONE_LINK)
                .replace("{{EMAIL}}", EMAIL).replace("{{MAIL}}", MAIL_ADDRESS).replace("{{YEAR}}", YEAR))
        page = rename_fields(page)
        with open(os.path.join(OUT, fname), "w", encoding="utf-8") as fh:
            fh.write(page)
    print("built", len(PAGES), "pages into", os.path.normpath(OUT))

if __name__ == "__main__":
    build()
