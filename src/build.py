"""Builds the Research India static site into ../public. Run: python3 build.py"""
import os, html
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SITE = "https://researchindia.online"
NAME = "Research India"
DESC = "An open-access, peer-reviewed multidisciplinary journal"
MAIL = "info@researchindia.online"
YEAR = "2026"

LOGO = '''<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="6" fill="#fff"/><path d="M8 11c5-1.6 9-.8 12 1.6v18c-3-2.4-7-3.2-12-1.6z" fill="#0b4f8a"/><path d="M32 11c-5-1.6-9-.8-12 1.6v18c3-2.4 7-3.2 12-1.6z" fill="#0b4f8a" opacity=".7"/><path d="M20 12.6v18" stroke="#c1121f" stroke-width="2"/></svg>'''

NAV = [("index.html","Home"),("about.html","About"),("call-for-papers.html","Call for papers"),
       ("guidelines.html","Submission guidelines"),("policies.html","Peer review &amp; ethics"),
       ("editorial-team.html","Editorial team"),("articles.html","Articles"),("contact.html","Contact")]

def page(fname, title, body, desc=None, head=""):
    desc = desc or f"{NAME}: {DESC}. Submissions welcome from researchers in every country."
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h==fname else ""}>{t}</a>' for h,t in NAV)
    canon = SITE + "/" + ("" if fname=="index.html" else fname)
    full_title = f"{title} | {NAME}" if fname!="index.html" else f"{NAME}: {DESC}"
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{full_title}</title>
<meta name="claude:search" content="A multi-page website for an open-access academic journal called Research India, with pages for aims and scope, call for papers, submission guidelines, peer review and ethics, editorial team, articles and contact. Clean white pages with a deep blue masthead and red accents, set in a serif typeface, like a scholarly journal's homepage.">
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:type" content="website">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Literata:opsz,wght@7..72,400;7..72,600&display=swap">
<link rel="stylesheet" href="assets/style.css">
{head}</head>
<body>
<header class="mast"><div class="wrap">
<a class="brand" href="index.html">{LOGO}<span><b>{NAME}</b><small>{DESC}</small></span></a>
<button class="menu" id="menu" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="nav" id="nav" aria-label="Main">{nav}</nav>
</div></header>
<div class="strip"><div class="wrap"><span><span class="dot"></span>Volume 1, Issue 1 is open for submissions</span><span>Send manuscripts to <a href="mailto:{MAIL}" style="color:#fff">{MAIL}</a></span></div></div>
<main>
{body}
</main>
<footer class="foot"><div class="wrap">
<div class="cols">
<div><h4>{NAME}</h4><p style="margin:0">{DESC}, open to research from every country.</p></div>
<div><h4>For authors</h4><ul><li><a href="call-for-papers.html">Call for papers</a></li><li><a href="guidelines.html">Submission guidelines</a></li><li><a href="policies.html">Peer review &amp; ethics</a></li></ul></div>
<div><h4>Journal</h4><ul><li><a href="about.html">Aims &amp; scope</a></li><li><a href="editorial-team.html">Editorial team</a></li><li><a href="articles.html">Articles</a></li></ul></div>
<div><h4>Contact</h4><ul><li><a href="mailto:{MAIL}">{MAIL}</a></li><li><a href="contact.html">Contact page</a></li></ul></div>
</div>
<small>&copy; {YEAR} {NAME}. Unless stated otherwise, published articles will be available under the licence shown on each article.</small>
</div></footer>
<script>{{const b=document.getElementById('menu'),n=document.getElementById('nav');b.addEventListener('click',()=>{{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)}});document.querySelectorAll('[data-copy]').forEach(x=>x.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(x.dataset.copy);x.textContent='Copied'}}catch(e){{x.textContent='Select and copy'}}}}))}}</script>
</body></html>'''

def phead(crumb, h1, lede):
    return f'<div class="phead"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / {crumb}</div><h1>{h1}</h1><p>{lede}</p></div></div>'

def doc(sections):
    toc = "".join(f'<a href="#{i}">{t}</a>' for i,t,_ in sections)
    body = "".join(f'<h2 id="{i}">{t}</h2>{c}' for i,t,c in sections)
    return f'<div class="wrap doc"><nav class="toc" aria-label="On this page">{toc}</nav><div class="body">{body}</div></div>'

TBD = '<span class="tbd">To be announced</span>'
AREAS = ["Engineering &amp; technology","Physical &amp; earth sciences","Life &amp; environmental sciences","Agriculture","Health &amp; public health","Computer science &amp; AI","Mathematics &amp; statistics","Economics &amp; finance","Management &amp; commerce","Public policy &amp; governance","Law","Education","Social sciences","Humanities &amp; languages"]
areas_html = '<ul class="areas">' + "".join(f"<li>{a}</li>" for a in AREAS) + "</ul>"

STEPS = [("Submit by email","Send your manuscript and cover letter to the journal's address."),
         ("Editor's first check","The editor checks fit with the scope, originality and formatting."),
         ("Double-blind peer review","Independent reviewers assess the work without seeing names."),
         ("Revise and decide","You respond to reviewers; the editor makes the final decision."),
         ("Publish open access","Accepted articles are free for anyone to read online.")]
steps_html = '<ol class="steps">' + "".join(f'<li><span class="n">{i+1}</span><b>{t}</b><span>{d}</span></li>' for i,(t,d) in enumerate(STEPS)) + "</ol>"
GRIDBG = '<svg class="bg" aria-hidden="true"><defs><pattern id="g" width="22" height="22" patternUnits="userSpaceOnUse"><path d="M22 0H0V22" fill="none" stroke="currentColor" stroke-opacity=".08"/></pattern></defs><rect width="100%" height="100%" fill="url(#g)"/></svg>'

home = f'''
<section class="hero"><div class="wrap">
<div>
<h1>Research India</h1>
<p class="lede">An open-access, peer-reviewed journal for original research from every country and every discipline. Free to read, carefully reviewed, and run with clear, published policies.</p>
<div class="btns"><a class="btn" href="guidelines.html">Submit your manuscript</a><a class="btn alt" href="call-for-papers.html">Read the call for papers</a></div>
</div>
<figure class="plate" style="margin:0">{GRIDBG}{steps_html}<figcaption class="cap">Fig. 1. How a manuscript moves through Research India.</figcaption></figure>
</div></section>

<section><div class="wrap">
<h2>What we publish</h2>
<p class="read" style="color:var(--soft)">Research India is multidisciplinary. We welcome work that is original, clearly argued and useful to other researchers, practitioners or policymakers, wherever it was carried out.</p>
{areas_html}
</div></section>

<section class="band"><div class="wrap">
<h2>Why publish with us</h2>
<div class="grid">
<div class="card"><h3>Open access</h3><p>Every published article is free to read online, with no subscription or sign-in.</p></div>
<div class="card"><h3>Double-blind review</h3><p>Reviewers and authors do not see each other's names, so work is judged on its merits.</p></div>
<div class="card"><h3>Global by design</h3><p>Authors from any country and institution are welcome, including independent researchers.</p></div>
<div class="card"><h3>Clear policies</h3><p>Our review, ethics, authorship and correction policies are published in full before you submit.</p></div>
</div>
</div></section>

<section><div class="wrap two">
<div>
<h2>Call for papers: Volume 1, Issue 1</h2>
<p>We are building our first issue and inviting research articles, review articles, short communications and case studies. Submissions are read in the order they arrive.</p>
<div class="btns"><a class="btn" href="call-for-papers.html">See the full call</a></div>
</div>
<div>
<h2>A note on our status</h2>
<p>Research India is a new journal. We will list an ISSN, DOI registration and any indexing service here only once each has actually been granted, never before.</p>
<p><a href="about.html#details">See the journal's current details</a></p>
</div>
</div></section>
'''

about = phead("About","About the journal","Research India publishes original, peer-reviewed research across disciplines and makes it free for anyone to read.") + doc([
("aims","Aims",'''<p>Research India exists to give careful, original research a clear and open home. We want to publish work that advances knowledge, informs practice and policy, and is written so that readers outside a narrow speciality can follow it.</p>
<p>We are especially keen to hear from early-career and independent researchers, and from researchers working on problems that matter to communities in India and around the world.</p>'''),
("scope","Scope",f'''<p>The journal is multidisciplinary. Subject areas include:</p>{areas_html}<p>Work outside these areas is welcome if it is rigorous and of interest to a broad scholarly readership. If you are unsure whether your manuscript fits, email the editor before submitting.</p>'''),
("types","Article types",'''<table><tbody>
<tr><td>Research article</td><td>Original study with clear methods, results and discussion.</td></tr>
<tr><td>Review article</td><td>A structured or systematic review of existing work on a defined question.</td></tr>
<tr><td>Short communication</td><td>A brief report of new findings that are worth sharing quickly.</td></tr>
<tr><td>Case study</td><td>A detailed study of a single project, site, organisation or event.</td></tr>
</tbody></table>'''),
("open-access","Open access and licence",'''<p>All published articles will be free to read online. We intend to publish under the Creative Commons Attribution 4.0 licence (CC BY 4.0), with authors keeping the copyright in their work. The licence will be shown on each article.</p>'''),
("details","Journal details",f'''<p>These details are kept up to date. Nothing is listed here before it is real.</p>
<table><tbody>
<tr><td>Title</td><td>Research India</td></tr>
<tr><td>Website</td><td>researchindia.online</td></tr>
<tr><td>Editor-in-Chief</td><td>Aguru Manoj Kumar, Independent Researcher</td></tr>
<tr><td>Based in</td><td>India</td></tr>
<tr><td>Access</td><td>Open access</td></tr>
<tr><td>Review model</td><td>Double-blind peer review</td></tr>
<tr><td>Language</td><td>English</td></tr>
<tr><td>Publication frequency</td><td>{TBD}</td></tr>
<tr><td>ISSN (online)</td><td>Not yet assigned</td></tr>
<tr><td>DOI</td><td>Not yet assigned</td></tr>
<tr><td>Indexing</td><td>Not yet indexed</td></tr>
<tr><td>Publication charges</td><td>{TBD}</td></tr>
</tbody></table>'''),
])

cfp = phead("Call for papers","Call for papers: Volume 1, Issue 1","Research India invites original manuscripts from researchers in every country for its first issue.") + doc([
("invite","What we are looking for",'''<p>We invite research articles, review articles, short communications and case studies in any of the journal's subject areas. We value sound methods, honest reporting of results, including negative ones, and clear writing.</p>'''),
("topics","Subject areas",areas_html),
("dates","Timeline",f'''<table><tbody>
<tr><td>Submissions</td><td>Open now and read in the order they arrive</td></tr>
<tr><td>Issue closing date</td><td>{TBD}</td></tr>
<tr><td>Publication of Issue 1</td><td>{TBD}</td></tr>
</tbody></table>'''),
("how","How to submit",f'''<p>Prepare your manuscript as described in the <a href="guidelines.html">submission guidelines</a>, then email it with a cover letter to:</p>
<p class="mail"><a href="mailto:{MAIL}">{MAIL}</a></p>
<p><button class="copy" data-copy="{MAIL}">Copy email address</button></p>
<p>You will receive an acknowledgement once your submission has been received.</p>'''),
("fees","Charges",f'''<p>Publication charges, if any, {TBD.replace("To be announced","will be announced here")} before any manuscript is accepted. No author will be asked to pay anything that is not listed on this website.</p>'''),
])

guide = phead("Submission guidelines","Submission guidelines","Everything you need to prepare and send a manuscript to Research India.") + doc([
("before","Before you submit",'''<ul class="check">
<li>The work is original and has not been published elsewhere.</li>
<li>It is not under consideration by another journal.</li>
<li>All authors have read and agreed to the submission.</li>
<li>Any data, images or text from other sources are properly credited.</li>
<li>Research involving people or animals had the required ethical approval and consent.</li>
</ul>'''),
("format","Preparing your manuscript",'''<table><tbody>
<tr><td>File format</td><td>Word (.docx). A PDF copy may be added.</td></tr>
<tr><td>Language</td><td>English, in clear and plain style.</td></tr>
<tr><td>Length</td><td>Research and review articles: usually 4,000 to 8,000 words. Short communications: up to 3,000 words.</td></tr>
<tr><td>Abstract</td><td>150 to 250 words, stating purpose, methods, main results and conclusion.</td></tr>
<tr><td>Keywords</td><td>4 to 6 keywords.</td></tr>
<tr><td>References</td><td>APA style, 7th edition. Every in-text citation must appear in the reference list.</td></tr>
<tr><td>Figures and tables</td><td>Numbered, with captions, placed in the text near where they are first mentioned. Send high-resolution figures as separate files too.</td></tr>
</tbody></table>
<p>For a research article, we suggest this structure: title, abstract, keywords, introduction, methods, results, discussion, conclusion, declarations and references.</p>'''),
("blind","Preparing for blind review",'''<p>Because review is double-blind, please send two files:</p>
<ul><li><b>Title page</b> with the title, every author's name, affiliation, email and ORCID iD if available, and the corresponding author.</li>
<li><b>Anonymised manuscript</b> with names, affiliations, acknowledgements and self-identifying references removed.</li></ul>'''),
("declare","Declarations",'''<p>At the end of the manuscript, include short statements on:</p>
<ul><li>Funding (or "No funding was received").</li><li>Conflicts of interest.</li><li>Ethical approval and consent, where relevant.</li><li>Data availability.</li><li>Author contributions.</li><li>Use of AI tools: say which tools were used and for what. AI tools cannot be listed as authors.</li></ul>'''),
("send","How to send",f'''<p>Email your title page, anonymised manuscript, figures and a short cover letter to <a href="mailto:{MAIL}">{MAIL}</a>.</p>
<p>Please use this subject line, so your submission is easy to track:</p>
<p><code>Submission: Article type: Short title</code> <button class="copy" data-copy="Submission: Article type: Short title">Copy</button></p>
<p>In the cover letter, say why the work is new, why it suits Research India, and confirm the points under "Before you submit".</p>'''),
("after","After you submit",'''<p>You will receive an acknowledgement. The editor then checks the manuscript's fit and originality, and either sends it for peer review or returns it with reasons. After review you will receive the reviewers' comments and a decision: accept, minor revision, major revision or reject.</p>'''),
])

pol = phead("Peer review &amp; ethics","Peer review and publication ethics","How manuscripts are reviewed, and the standards we expect from authors, reviewers and editors.") + doc([
("review","Peer review process",f'''{steps_html}<p>Each manuscript that passes the editor's first check is sent to at least two independent reviewers with relevant expertise. The editor makes the final decision, taking the reviewers' reports into account.</p>'''),
("blind","Double-blind review",'''<p>Authors and reviewers do not learn each other's identities. Reviewers are asked to declare any conflict of interest and to decline if they cannot be impartial.</p>'''),
("ethics","Publication ethics",'''<p>We use the guidance of the Committee on Publication Ethics (COPE) as our reference for handling ethical questions. Research India is not a member of COPE.</p>
<ul><li><b>Originality:</b> manuscripts that copy the work of others without credit, or that repeat the authors' own published work without disclosure, will be rejected.</li>
<li><b>Authorship:</b> everyone listed as an author must have made a real contribution and agree to the submission.</li>
<li><b>Data:</b> results must not be fabricated or falsified. Editors may ask to see underlying data.</li>
<li><b>Human and animal research:</b> must have the required ethical approval and informed consent.</li>
<li><b>Conflicts of interest:</b> authors, reviewers and editors must declare them.</li></ul>'''),
("reviewers","For reviewers",'''<p>Reviewers keep manuscripts confidential, do not use unpublished findings for their own work, and give fair, specific and courteous comments. Reviewers must not upload manuscripts to AI tools.</p>'''),
("ai","Use of AI tools",'''<p>Authors may use AI tools for language editing or analysis if they say so in the manuscript. Authors remain responsible for everything in it. AI tools cannot be authors, and AI-generated images or data must be clearly labelled.</p>'''),
("corrections","Corrections and retractions",'''<p>If an error is found after publication, we will publish a correction linked to the article. Articles with serious problems, such as misconduct or results that cannot be relied on, will be retracted with a public notice explaining why. Concerns can be raised with the editor by email.</p>'''),
("copyright","Copyright and licence",'''<p>Authors keep the copyright in their work. We intend to publish articles under the Creative Commons Attribution 4.0 licence (CC BY 4.0), which lets anyone share and reuse the work with credit to the authors.</p>'''),
("privacy","Privacy",'''<p>Names and email addresses sent to the journal are used only for handling submissions and reviews, and are not shared with anyone else.</p>'''),
])

ed = phead("Editorial team","Editorial team","The people responsible for Research India.") + f'''
<section><div class="wrap">
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr))">
<div class="card person"><div class="avatar">AM</div><div><div class="role">Editor-in-Chief</div><h3 style="color:var(--ink)">Aguru Manoj Kumar</h3><p>Independent Researcher, India</p><p><a href="mailto:{MAIL}">{MAIL}</a></p></div></div>
<div class="card person"><div class="avatar empty">?</div><div><div class="role">Associate editors</div><h3 style="color:var(--ink)">To be announced</h3><p>Section editors for each subject area will be listed here as they join.</p></div></div>
<div class="card person"><div class="avatar empty">?</div><div><div class="role">Editorial advisory board</div><h3 style="color:var(--ink)">To be announced</h3><p>Board members will be listed here only after they have agreed to serve.</p></div></div>
</div>
</div></section>
<section class="band"><div class="wrap read">
<h2>Join us as a reviewer or editor</h2>
<p>We are looking for researchers who can review manuscripts in their field, or help as section editors. To volunteer, email a short note with your field, current role and a link to your publications or CV.</p>
<p class="mail"><a href="mailto:{MAIL}?subject=Reviewer%20application">{MAIL}</a></p>
</div></section>'''

arts = phead("Articles","Articles","Published articles will appear here, each with its abstract, full text, PDF and citation.") + f'''
<section><div class="wrap">
<div class="issue">
<div class="cover"><small>Research India</small><b>Volume 1<br>Issue 1</b><small>In preparation</small></div>
<div><h2>Our first issue is in preparation</h2>
<p>No articles have been published yet. Volume 1, Issue 1 is open for submissions now, and accepted articles will be listed here as they are published.</p>
<div class="btns"><a class="btn" href="call-for-papers.html">Submit to Issue 1</a><a class="btn alt" href="guidelines.html">Read the guidelines</a></div>
</div></div>
</div></section>'''

contact = phead("Contact","Contact the journal","For submissions, questions about scope, or offers to review.") + f'''
<section><div class="wrap two">
<div>
<h2>Email</h2>
<p class="mail"><a href="mailto:{MAIL}">{MAIL}</a></p>
<p><button class="copy" data-copy="{MAIL}">Copy email address</button></p>
<p>For a submission, please follow the <a href="guidelines.html">submission guidelines</a> and use the subject line shown there.</p>
</div>
<div>
<h2>Write to us</h2>
<form id="cf">
<label for="cn">Your name</label><input id="cn" name="name" autocomplete="name" required>
<label for="ct">Topic</label><select id="ct" name="topic"><option>Question about scope</option><option>Question about my submission</option><option>Offer to review</option><option>Something else</option></select>
<label for="cm">Message</label><textarea id="cm" name="message" required></textarea>
<div class="btns" style="margin-top:16px"><button class="btn" type="submit">Open in my email app</button></div>
<p style="font-size:14px;color:var(--soft);margin-top:10px">This opens a new email to {MAIL} in your own email app. Nothing is sent until you press Send there.</p>
</form>
</div>
</div></section>
<script>{{const f=document.getElementById('cf');f.addEventListener('submit',e=>{{e.preventDefault();const g=i=>document.getElementById(i).value,n=g('cn'),t=g('ct'),m=g('cm');location.href='mailto:{MAIL}?subject='+encodeURIComponent(t+' (from '+n+')')+'&body='+encodeURIComponent(m+'\\n\\n'+n)}})}}</script>'''

nf = phead("Not found","Page not found","The page you were looking for does not exist.") + '<section><div class="wrap"><a class="btn" href="index.html">Go to the home page</a></div></section>'

PAGES = [("index.html","Home",home),("about.html","About the journal",about),("call-for-papers.html","Call for papers",cfp),
         ("guidelines.html","Submission guidelines",guide),("policies.html","Peer review and ethics",pol),
         ("editorial-team.html","Editorial team",ed),("articles.html","Articles",arts),("contact.html","Contact",contact),("404.html","Page not found",nf)]

os.makedirs(os.path.join(OUT,"assets"), exist_ok=True)
for f,t,b in PAGES:
    with open(os.path.join(OUT,f),"w") as fh: fh.write(page(f,t,b))
with open(os.path.join(OUT,"assets","favicon.svg"),"w") as fh:
    fh.write(LOGO.replace('aria-hidden="true"','xmlns="http://www.w3.org/2000/svg"'))
with open(os.path.join(OUT,"CNAME"),"w") as fh: fh.write("researchindia.online\n")
with open(os.path.join(OUT,"robots.txt"),"w") as fh: fh.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
with open(os.path.join(OUT,"sitemap.xml"),"w") as fh:
    fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
             "".join(f"  <url><loc>{SITE}/{'' if f=='index.html' else f}</loc></url>\n" for f,_,_ in PAGES if f!="404.html") + "</urlset>\n")
print("built", len(PAGES), "pages")
