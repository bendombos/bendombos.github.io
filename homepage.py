# Homepage of Benedek Dombos.
# Run this file after every change: the page index.html is rewritten and opens in the browser.
# The folder "files" contains the picture and the PDF of the notes (any file name).

# --- INPUT -------------------------------------------------------------------
#
#   empty line            separates two entries
#   [text](address)       link
#   arXiv:2508.02664      link to arXiv
#   A_n^(1)               affine type

NAME    = "Benedek Dombos"
PICTURE = "files/profile-picture.jpg"
EMAIL   = "dombos.tab@gmail.com"
ADDRESS = "https://bendombos.github.io/"

BIOGRAPHY = """
I’m a PhD candidate in mathematics at the University of Geneva.
My PhD advisor is [Jehanne Dousse](https://www.unige.ch/~doussej/).

Previously, I did my MSc studies at the University of Bonn,
my advisor was [Jacob Matherne](https://jpmather.math.ncsu.edu/).
I did my BSc studies at Loughborough University,
my advisor was [József Lőrinczi](https://scholar.google.com/citations?user=i2sIi-UAAAAJ).
"""

INTERESTS = """
Andrews–Gordon-type identities
Combinatorial models for affine crystals
Tableau statistics and q,t-combinatorics
"""

# title / authors or journal / links
PREPRINTS = """
Grounded partitions of type A_n^(1) at level ℓ, Andrews–Gordon type identities and cylindric partitions
With [Jehanne Dousse](https://www.unige.ch/~doussej/) and [Jihyeug Jang](https://jihyeugjang.github.io/)
arXiv:2612.18559

A_1^(1)-Grounded partitions at levels 1 and 2, Part II: affine crystal structure
With [Jihyeug Jang](https://jihyeugjang.github.io/)
arXiv:2611.17443

A_1^(1)-Grounded partitions at levels 1 and 2, Part I: bijections
With [Jihyeug Jang](https://jihyeugjang.github.io/)
arXiv:2508.02664
"""

PUBLISHED = """
A New Grounded Partition Identity of Type D_4^(3)
Symmetry, Integrability and Geometry: Methods and Applications (SIGMA) 22 (2026), 042, 17 pp.
arXiv:2410.21879 [Journal article](https://sigma-journal.com/2026/042/) [DOI](https://doi.org/10.3842/SIGMA.2026.042)
"""

NOTES = """
Combinatorics notes
These notes are updated from time to time.
"""

TEACHING = "I taught the exercise classes and helped design the exercise sheets for the following courses."

# semester / course / lecturer / level / language
COURSES = """
Autumn 2026
Algebraic combinatorics
Lecturer: Jehanne Dousse
MSc course
English

Autumn 2026
Modular forms
Lecturer: András Szenes
MSc course
English

Spring 2026
Discrete mathematics
Lecturer: Jehanne Dousse
BSc course
French

Autumn 2025
Representation theory of finite groups
Lecturer: András Szenes
MSc course
English

Spring 2025
Discrete mathematics
Lecturer: Jehanne Dousse
BSc course
French

Spring 2025
Combinatorics on words
Lecturer: Jehanne Dousse
MSc course
English

Autumn 2024
Modular forms
Lecturer: András Szenes
MSc course
English
"""

# conference or institute / seminar, place / month year / title / further lines
TALKS = """
University of Geneva
Informal Seminar
April 2026
Two statistics on words

Rényi Institute
Analysis Seminar · Budapest
April 2026
Grounded partitions at level 2: bijections and affine crystal structure
Based on joint work with Jihyeug Jang.

SLC 95
Lyon
March 2026
Affine crystal graphs on grounded partitions
Based on joint work with Jihyeug Jang.
[Slides](https://www.mat.univie.ac.at/~slc/wpapers/s95vortrag/Dombos.pdf)

University of Geneva
Graduate Seminar
October 2025
Grounded partitions at level 2
Based on joint work with Jihyeug Jang.

SLC 94
Bad Boll
September 2025
Bijection between grounded partitions and overpartitions
Based on joint work with Jihyeug Jang.
[Slides](https://www.mat.univie.ac.at/~slc/wpapers/s94vortrag/Dombos.pdf)

ACA 2025
Heraklion, Crete
July 2025
Decomposition of affine crystals in levels 1 and 2
Based on joint work with Jihyeug Jang.

ICJ, Lyon
Séminaire de Combinatoire et Théorie des Nombres
June 2025
Affine crystals at levels 1 and 2
Based on joint work with Jihyeug Jang.
"""

# --- STYLE -------------------------------------------------------------------

STYLE = """
:root { --ink: #142445; --muted: #526078; --blue: #163ac4; --line: #dce2ee; --wash: #f3f6fc;
        --serif: Georgia, 'Times New Roman', serif }
* { box-sizing: border-box }
body { margin: 0; background: #fff; color: var(--ink); line-height: 1.65;
       font-family: Inter, 'Segoe UI', Arial, sans-serif; -webkit-font-smoothing: antialiased }
.shell { width: min(1120px, calc(100% - 96px)); margin: auto }
h1, h2, h3, p, ul { margin: 0 }
h1, h2, h3 { font-family: var(--serif); font-weight: normal }
h1 { font-size: 1.8rem; line-height: 1.3; letter-spacing: -.02em }
h2 { font-size: 1.9rem; line-height: 1.25; letter-spacing: -.025em }
h3 { font-size: 1.5rem; line-height: 1.4; letter-spacing: -.01em }
a { color: var(--blue); text-decoration-thickness: 1px; text-underline-offset: .22em }
a:hover { text-decoration-thickness: 2px }
a:focus-visible { outline: 3px solid var(--blue); outline-offset: 5px; border-radius: 2px }

.topbar { border-bottom: 1px solid var(--line) }
.nav { display: grid; grid-template-columns: repeat(4, 1fr) }
.nav a { position: relative; display: flex; align-items: center; justify-content: center; height: 80px;
         color: var(--muted); font-size: .95rem; font-weight: 500; text-decoration: none; white-space: nowrap }
.nav a:hover { background: var(--wash) }
.nav a:hover, .nav a[aria-current] { color: var(--blue) }
.nav a[aria-current]::after { content: ''; position: absolute; bottom: 14px; width: 32px; height: 2px; background: var(--blue) }

main { min-height: calc(100vh - 182px); padding-bottom: 5rem }
.page { display: none; padding-top: 3rem; scroll-margin-top: 100vh }
.page.active { display: block }
.eyebrow { margin-bottom: 1rem; color: var(--blue); font-size: .85rem; font-weight: 600; letter-spacing: .12em; text-transform: uppercase }

.hero { display: flex; justify-content: space-between; align-items: flex-start; gap: 4rem; padding-bottom: 2.5rem }
.hero h1 { margin-bottom: 1rem }
.hero p { max-width: 570px; line-height: 1.75 }
.hero p + p { margin-top: 1.75rem }
.hero a, .paper p a { color: inherit; text-decoration-color: #a7b1c5 }
.hero a:hover, .paper p a:hover { color: var(--blue); text-decoration-color: var(--blue) }
.portrait { flex: none; width: 270px }
.portrait img { display: block; width: 270px; height: 270px; object-fit: cover; border-radius: 4px }
.portrait address { margin-top: 1.4rem; font-style: normal; font-size: .95rem; overflow-wrap: anywhere }
.portrait span { display: block; margin-bottom: .15rem; color: var(--muted); font-size: .78rem; font-weight: 600; letter-spacing: .1em; text-transform: uppercase }
.research { display: grid; grid-template-columns: 1fr 2fr; gap: 3rem; border-top: 1px solid var(--line); padding-top: 2.75rem }
.research h2 { margin-bottom: 1.5rem }
.research p { max-width: 280px; color: var(--muted) }
.research ul { padding-left: 1.2rem }
.research li { padding: .4rem 0 }
.research li:first-child { padding-top: 0 }
.research li::marker { color: var(--blue) }

.group { display: grid; grid-template-columns: 185px minmax(0, 1fr); gap: 2rem; padding: 2rem 0; border-top: 1px solid var(--line) }
h1 + .group { margin-top: 2.75rem }
.group h2 { padding-top: .35rem; color: var(--muted); font: 600 .87rem/1.25 Inter, 'Segoe UI', Arial, sans-serif; letter-spacing: .1em; text-transform: uppercase }
.paper + .paper { margin-top: 1.6rem; padding-top: 1.6rem; border-top: 1px solid var(--line) }
.paper h3 { margin-bottom: .55rem }
.paper p { margin-bottom: .65rem; color: var(--muted); font-size: .96rem }
.links { display: flex; flex-wrap: wrap; gap: 1.5rem; font-size: .92rem; font-weight: 500 }
sub, sup { font-size: .65em; line-height: 0; position: relative; vertical-align: baseline }
sub { bottom: -.23em }
sup { top: -.65em }

.note { width: calc(50% - .7rem); margin: 1.5rem 0 4rem; padding: 1.8rem 2rem 1.6rem; background: var(--wash); border-top: 3px solid var(--blue) }
.note h3 { margin-bottom: .55rem; font-size: 1.7rem; line-height: 1.25 }
.note p { margin-bottom: 1rem; color: var(--muted); line-height: 1.75 }
.note .size { margin: 0; font-size: .85rem }
.teaching { margin: .75rem 0 2rem; color: var(--muted) }
.course { display: grid; grid-template-columns: 185px minmax(0, 1fr) 160px; gap: 2rem; padding: 1.55rem 0; border-bottom: 1px solid var(--line) }
.teaching + .course { border-top: 1px solid var(--line) }
.course h3 { margin-bottom: .25rem; font-size: 1.4rem }
.course p { color: var(--muted); font-size: .94rem }
.course > div:first-child { padding-top: .25rem; color: var(--muted); font-size: .95rem }
.course > div:last-child { padding-top: .25rem; color: var(--muted); font-size: .9rem; text-align: right }

.talk { display: grid; grid-template-columns: 230px minmax(0, 1fr); gap: 2.25rem; padding: 1.9rem 0; border-bottom: 1px solid var(--line) }
h1 + .talk { margin-top: 2.7rem; border-top: 1px solid var(--line) }
.talk > div:first-child { color: var(--muted); font-size: .94rem; line-height: 1.6 }
.talk strong { display: block; color: var(--blue); font-size: 1rem; font-weight: 500 }
.talk h3 { margin-bottom: .4rem; font-size: 1.45rem }
.talk p { color: var(--muted); font-size: .94rem }
.talk .links { margin-top: .7rem; font-size: .9rem }

footer { border-top: 1px solid var(--line); color: var(--muted); font-size: .86rem }
footer .shell { padding: 2.4rem 0 }
.missing { padding: 1rem; color: #b00020; text-align: center }

@media (max-width: 1000px) {
  .shell { width: calc(100% - 64px) }
  .group { grid-template-columns: 145px minmax(0, 1fr) }
  .course { grid-template-columns: 145px minmax(0, 1fr) 110px; gap: 1.4rem }
  .talk { grid-template-columns: 190px minmax(0, 1fr) }
}
@media (max-width: 760px) {
  .shell { width: calc(100% - 40px) }
  .nav { display: flex; justify-content: space-between }
  .nav a { height: 64px; font-size: .9rem }
  .nav a[aria-current]::after { bottom: 10px; width: 24px }
  .page { padding-top: 2.5rem }
  .hero { flex-direction: column; gap: 2rem }
  .research { grid-template-columns: 1fr; gap: 1.3rem; padding-top: 2rem }
  .group { grid-template-columns: 1fr; gap: 1rem; padding: 1.6rem 0 }
  .note { width: 100%; padding: 1.5rem }
  .course { grid-template-columns: 1fr auto; gap: .4rem 1rem; padding: 1.35rem 0 }
  .course > div:first-child { grid-column: 1 / -1; padding: 0 }
  .talk { grid-template-columns: 1fr; gap: .6rem; padding: 1.5rem 0 }
}
"""

SCRIPT = """
const title = document.title, name = title.split(' · ')[0], links = [...document.querySelectorAll('.nav a')];
function show() {
  const current = links.find(link => link.hash === location.hash) || links[0];
  for (const link of links) link.toggleAttribute('aria-current', link === current);
  for (const page of document.querySelectorAll('.page')) page.classList.toggle('active', '#' + page.id === current.hash);
  document.title = current === links[0] ? title : name + ' · ' + current.textContent;
  scrollTo(0, 0);
}
addEventListener('hashchange', show);
show();
"""

# --- PAGE --------------------------------------------------------------------

import html
import re
import webbrowser
from datetime import date
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
LINK = r'<a href="[^"]+">.+?</a>'


def typeset(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"([A-Z])_(\w)\^\((\d)\)", r"\1<sub>\2</sub><sup>(\3)</sup>", text)
    text = re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', text)
    return re.sub(r"arXiv:(\d{4}\.\d{5})", r'<a href="https://arxiv.org/abs/\1">arXiv:\1</a>', text)


def entries(text):
    return [[typeset(line) for line in block.split("\n")] for block in re.split(r"\n\s*\n", text.strip()) if block]


def body(title, *lines):
    result = f"<h3>{title}</h3>"
    for line in lines:
        only_links = not re.sub(LINK, "", line).strip()
        result += f'<div class="links">{"".join(re.findall(LINK, line))}</div>' if only_links else f"<p>{line}</p>"
    return result


def papers(heading, text):
    articles = "".join(f'<article class="paper">{body(*lines)}</article>' for lines in entries(text))
    return f'<div class="group"><h2>{heading}</h2><div>{articles}</div></div>\n'


def course(semester, title, lecturer, level, language):
    return (f'<article class="course"><div>{semester}</div><div>{body(title, lecturer)}</div>'
            f"<div>{level}<br>{language}</div></article>\n")


def talk(venue, place, month, *rest):
    return f'<article class="talk"><div><strong>{venue}</strong>{place}<br>{month}</div><div>{body(*rest)}</div></article>\n'


pdfs = sorted((HERE / "files").glob("*.pdf"), key=lambda pdf: pdf.stat().st_mtime)
name, *info = entries(NOTES)[0]
if pdfs:
    name = f'<a href="files/{quote(pdfs[-1].name)}">{name}</a>'
    size = f'<p class="size">PDF · {pdfs[-1].stat().st_size / 1048576:.1f} MB</p>'
else:
    size = '<p class="missing">Put the PDF of the notes into the folder "files".</p>'

biography = "".join(f"<p>{' '.join(lines)}</p>" for lines in entries(BIOGRAPHY))
description = re.sub("<.+?>", "", biography.split("</p>")[0]).replace('"', "&quot;")
interests = "".join(f"<li>{line}</li>" for line in entries(INTERESTS)[0])
icon = quote('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" rx="6" fill="#163ac4"/>'
             f'<text x="20" y="27" text-anchor="middle" font-family="Georgia,serif" font-size="25" fill="white">{NAME[0]}</text></svg>')

page = HERE / "index.html"
page.write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{NAME} · Mathematics</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{ADDRESS}">
<link rel="icon" href="data:image/svg+xml,{icon}">
<style>{STYLE}</style>
<noscript><style>.page {{ display: block }}</style></noscript>
</head>
<body>
<header class="topbar"><nav class="shell nav">
<a href="#home">Home</a><a href="#papers">Papers</a><a href="#teaching">Teaching &amp; notes</a><a href="#talks">Talks</a>
</nav></header>
<main class="shell">
<section id="home" class="page">
<div class="hero"><div><h1>{NAME}</h1>{biography}</div><div class="portrait"><img src="{PICTURE}" alt="{NAME}"><address><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></address></div></div>
<div class="research"><div><h2>Research interests</h2><p>My interests lie broadly in algebraic combinatorics.</p></div><ul>{interests}</ul></div>
</section>
<section id="papers" class="page">
<p class="eyebrow">Research</p><h1>Papers</h1>
{papers("Preprints", PREPRINTS)}{papers("Published", PUBLISHED)}</section>
<section id="teaching" class="page">
<p class="eyebrow">Resources &amp; courses</p><h1>Teaching &amp; notes</h1>
<div class="note">{body(name, *info)}{size}</div>
<h2>Teaching at the University of Geneva</h2><p class="teaching">{typeset(TEACHING)}</p>
{"".join(course(*lines) for lines in entries(COURSES))}</section>
<section id="talks" class="page">
<p class="eyebrow">Conferences &amp; seminars</p><h1>Talks</h1>
{"".join(talk(*lines) for lines in entries(TALKS))}</section>
</main>
<footer><div class="shell">© {date.today().year} {NAME}</div></footer>
<script>{SCRIPT}</script>
</body>
</html>
""", encoding="utf-8")
webbrowser.open(page.as_uri())