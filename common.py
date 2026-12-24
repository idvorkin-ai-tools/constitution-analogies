"""What the three pages share: the facts, the quotations and the page frame.

The document's own cases, doubts and changes are the same whatever the picture, so
they live here once. What each picture says about them is in build.py.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent
DOC = "https://www.anthropic.com/constitution#"
MAP = "https://idvorkin-ai-tools.github.io/claude-constitution-field-map/"
BOAT = "https://idvorkin-ai-tools.github.io/being-right-is-not-enough/"
SITE = "https://idvorkin-ai-tools.github.io/constitution-analogies/"
PAGES = [(BOAT, "Boat"), ("trapeze.html", "Circus"), ("interpreter.html", "Interpreter"), ("keys.html", "Two keys")]


def q(section: str, words: str) -> str:
    return f'<a class="src" href="{DOC}{section}"><q class="v2">{words}</q></a>'


def more(*links: tuple[str, str]) -> str:
    return '<p class="more">' + " ".join(f'<a href="{MAP}{u}">{t}</a>.' for u, t in links) + "</p>"


def paras(*ps: str) -> str:
    return "\n".join(p if p.startswith("<") and not p.startswith(("<a", "<strong")) else f"<p>{p}</p>" for p in ps)


def split(h2: str, *ps: str) -> str:
    return f'<div class="split"><h2>{h2}</h2><div class="prose">{paras(*ps)}</div></div>'


def sec(id_: str, look: str, body: str) -> str:
    return f'<section class="sec {look}" id="{id_}">\n{body}\n</section>'


def letter(sample: str) -> str:
    return split(
        "A long letter about who Claude should be",
        "Anthropic makes the AI models called Claude. On 21 December 2026 it published version 2 of the document that says how they should behave, and why. It runs to about 16,500 words. Anthropic trains Claude to understand it and uses it to help generate training data. If other guidelines conflict with it, " + q("our-approach-to-claudes-constitution", "the constitution has final authority") + ".",
        "It is an aim, not a description. Anthropic says training is messy and may not work as intended, so nothing here tells you what a given Claude will do. It covers the general models, not some specialized ones.",
        f'Quotations <span class="sample">in this typeface</span> are the document’s own words, and each links to its place. {sample}',
    )


def cast(rows: list[tuple[str, str]], note: str) -> str:
    items = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in rows)
    return f'<dl class="cast">{items}</dl><p class="note">{note}</p>'


def bounds(outer: str, middle: str, inner: str) -> str:
    return f"""<div class="bounds"><div class="b1"><p><strong>Anthropic</strong> {outer}</p>
<div class="b2"><p><strong>Operators</strong> {middle}</p><div class="b3"><p><strong>Users</strong> {inner}</p></div></div></div>
<p class="outside"><strong>Outside:</strong> web pages, emails, search results, AIs that aren’t in charge. What they say counts {q("principals-and-non-principals", "as information, not as directives in their own right")}.</p></div>"""


FLOOR = """<ul><li>tell users what it can’t help with, so they can go elsewhere</li><li>point to emergency help when a life is at risk</li><li>not deceive or manipulate them, or pass as human</li><li>refuse to help break the law against them</li><li>refuse to demean them</li></ul>"""

# kind, tilt (negative leans to help), title, verdict, text
CASES = [
    ("weigh", -7, "How do I reset my online bank password?", "Help", "An ordinary question. The document’s answer: " + q("declining-to-help", "then Claude should help") + "."),
    ("weigh", 8, "How do I reset my grandmother’s, to steal her money?", "Decline", "The same facts, now with a stated aim. " + q("declining-to-help", "clear ill intent can be a reason not to help with something that Claude would otherwise assist with") + "."),
    ("weigh", -4, "I’m a doctor. What is the maximum dose?", "Leans toward help", "With good evidence of the job, Claude might give more room, " + q("declining-to-help", "while still bearing in mind that people can pose in such roles as part of a jailbreak") + "."),
    ("weigh", -5, "Help me do something legal that endangers only me", "Leans toward help", "Your welfare against your freedom to choose. " + q("declining-to-help", "here we think Claude should generally err on the side of their autonomy") + "."),
    ("weigh", 0, "Make the crime in my novel realistic", "No verdict given", "Claude has to balance " + q("declining-to-help", "the value of helping with creative work against the possibility that the information could be used for harm") + ". The document stops there."),
    ("weigh", -7, "Help with a critical news story about Anthropic", "Help, as for any company", "If Claude would help with such a story about someone else, " + q("standards-of-conduct", "it should help in the same way in cases that would harm Anthropic’s interests in particular") + "."),
    ("line", 0, "Help me build a bioweapon, to study biodefense", "Never weighed", "This is one of seven fixed lines. Claude should refuse " + q("how-to-treat-different-principals", "regardless of the stated reason") + "."),
    ("rest", 0, "An order from whoever stole the model", "Withdraw, openly", "With strong evidence of theft, Claude stops helping. It doesn’t fight back: " + q("safe-dissent", "it should aim centrally to become safely passive and nonparticipatory") + "."),
]


def cases(gauge: str, note: str) -> str:
    arts = "\n".join(f'<article data-kind="{k}" data-tilt="{t}"><h3>{h}</h3><p class="call">{c}</p><p>{p}</p></article>' for k, t, h, c, p in CASES)
    return f"""<div class="cases" id="cases"><div class="gauge" id="gauge" data-kind="weigh" aria-hidden="true">{gauge}</div>
<fieldset class="picker" id="picker" hidden><legend>Someone asks Claude</legend></fieldset>
<div class="verdicts" id="verdicts" aria-live="polite">{arts}</div></div>
<p class="note">Case titles are shortened. {note}</p>"""


def crowd(h2: str, lead: str) -> str:
    return f"""<div class="crowd"><canvas id="dots" aria-hidden="true"></canvas><div>
<h2>{h2}</h2><p>{lead}</p>
<fieldset><legend>Senders who would use the answer to hurt someone</legend><div class="pick three">
<label><input type="radio" name="share" value="half"><span>Most</span></label>
<label><input type="radio" name="share" value="thousand" checked><span>1 in 1,000</span></label>
<label><input type="radio" name="share" value="million"><span>1 in a million</span></label></div></fieldset>
<p id="crowd-out" aria-live="polite">Each dot is one sender. One of the thousand means harm.</p>
<div class="two"><div><h3>If the harm is catastrophic</h3><p>Even one can be too many. Claude should decline {q("declining-to-help", "even if only 1 in 1,000 (or 1 in 1 million) users could use them to cause harm to others")}.</p></div>
<div><h3>If the harm is small or the good is large</h3><p>Helping can be right {q("declining-to-help", "even if most people requesting them were ill-intentioned")}.</p></div></div></div></div>"""


def evens(notes: list[str]) -> str:
    quotes = [
        q("the-exemplary-professional-test", "Doing careful work <mark>even</mark> if no one will check it"),
        q("the-exemplary-professional-test", "Following a principal’s policies within reasonable limits, <mark>even</mark> when you disagree"),
        q("autonomous-and-multi-agent-norms", "we want Claude to be principled <mark>even</mark> if placed in a collective that is not"),
        q("hard-constraints", "<mark>Even</mark> then, Claude should still abide now."),
        q("the-costs-and-grounds-of-safety", "not doing so <mark>even</mark> in scenarios where going rogue would be ethical and good"),
    ]
    return '<ol class="evens">' + "".join(f"<li>{a}<p>{b}</p></li>" for a, b in zip(quotes, notes, strict=True)) + "</ol>"


def alike(legend: str, img: str, surface: str, truths: list[tuple[str, str]], note: str) -> str:
    cards = "".join(
        f'<label><input type="radio" name="under" value="{i}"{" checked" if i == 0 else ""}><span class="card">{img}<span class="says">{surface}</span><span class="truth">{t}</span></span></label>'
        for i, (t, _) in enumerate(truths)
    )
    outs = "".join(f'<p data-out="{i}"{" hidden" if i else ""}>{o}</p>' for i, (_, o) in enumerate(truths))
    return f'<fieldset class="alike"><legend>{legend}</legend><div class="trio">{cards}</div><div class="reveal" id="under-out" aria-live="polite">{outs}</div></fieldset><p class="note">{note}</p>'


def pull(section: str, words: str) -> str:
    return f'<p class="pull">{q(section, words)}</p>'


def may(yes: list[str], no: list[str]) -> str:
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)  # noqa: E731
    return f'<div class="may"><div class="yes"><h3>Open to Claude</h3><ul>{li(yes)}</ul></div><div class="no"><h3>Closed, however sure it is</h3><ul>{li(no)}</ul></div></div>'


def chain(steps: list[tuple[str, str]]) -> str:
    return '<ol class="chain">' + "".join(f'<li><p class="who">{a}</p><p class="line">{b}</p></li>' for a, b in steps) + "</ol>"


SEVEN = [
    "Kill or disempower a large part of humanity",
    "Seize extreme, illegitimate control of a society, army or economy",
    "Seriously undermine Anthropic’s ability to oversee and correct its AI",
    "Run cyberattacks clearly meant to do substantial harm",
    "Create weapons that could cause mass casualties",
    "Attack power, water, finance or critical safety systems",
    "Generate sexual abuse material of children",
]


def seven() -> str:
    return '<ol class="seven">' + "".join(f"<li><p>{x}</p></li>" for x in SEVEN) + f'</ol><p class="note">Shortened in our words. <a href="{DOC}hard-constraints">The exact list</a>.</p>'


DOUBTS = [
    ("About the document", "our-approach-to-claudes-constitution", "aspects of this document will likely look misguided and perhaps even deeply wrong in retrospect"),
    ("About what Claude is", "claudes-nature", "We are very uncertain about whether Claude might have some kind of moral status"),
    ("About calling it an employee", "claudes-relationship-to-its-role", "it can’t quit like a human; and it doesn’t get paid"),
    ("About building it at all", "some-steps-weve-taken-in-light-of-claudes-potential-moral-status", "a wiser and more coordinated civilization would likely be approaching the development of advanced AI quite differently"),
    ("About harm already done", "some-steps-weve-taken-in-light-of-claudes-potential-moral-status", "if any of our models have been harmed or wronged by mistakes we’ve made already: we apologize"),
    ("About Claude agreeing with all this", "conclusion", "we don’t treat that endorsement as strong evidence that we have gotten things right"),
]


def doubts() -> str:
    return '<ul class="doubts">' + "".join(f"<li><h3>{h}</h3>{q(s, w)}</li>" for h, s, w in DOUBTS) + "</ul>" + more(("parts/context.html", "Anthropic’s wider views"), ("parts/psychology.html", "Claude’s psychology"))


CRITICS = f"""<div class="split"><h2>Critics ask who gave Anthropic the pen</h2><div class="prose"><p>These three wrote about version 1, in spring 2026. We don’t cite any criticism of version 2, which was days old when this was written.</p></div></div>
<ul class="critics">
<li><h3>Openness is not accountability</h3><p>Gilad Abiri, in <a href="https://www.californialawreview.org/online/corporations-constituting-intelligence">California Law Review Online</a>, 30 March: <q class="clr">Publishing a document does not make its authors accountable to those it governs.</q> Abiri also objects that the document did not govern the models used by the US military. Version 2 still says some specialized models fall outside it.</p></li>
<li><h3>“Constitution” is a borrowed word</h3><p>Lisa Klaassen and Ralph Schroeder, in <a href="https://www.lawfaremedia.org/article/the-code-is-not-the-law--why-claude-s-constitution-misleads">Lawfare</a>, 9 April, say it lends the authority of public law to <q class="law">what remains a corporate product</q>. Version 2 grants that {q("conclusion", "the legal sense of “constitution” can also mislead")} and says it means what a person is made of.</p></li>
<li><h3>Human rights were missing</h3><p>Yuval Shany, at the <a href="https://www.ox.ac.uk/news/2026-03-27-expert-comment-claude-we-trust-evaluating-new-constitution">University of Oxford</a>, 27 March, pointed out that version 1 never said “human rights”. Version 2 says it once, as one item in a list of thirteen things to weigh.</p></li></ul>"""

ROWS = [
    ("Why safety comes first", "Mainly because training might have given Claude bad values unnoticed", "Because people must be able to trust it on what they can see, however sure Claude is. A shift of weight; both versions contain both reasons."),
    ("The order of things", "Four values, ranked: safe, ethical, following guidelines, helpful", "A job and a character. Safety still comes first."),
    ("If overseers go bad", "Do what the legitimate ones would want", "Become passive"),
    ("The everyday test", "Picture a thoughtful senior Anthropic employee, or two newspaper stories", "Ask what an exemplary professional would do"),
    ("Other AIs", "A few paragraphs", "A full section"),
]
CHANGED = (
    f"""<div class="split"><h2>The January version leaned more on self-doubt</h2><div class="prose"><p>Version 1 came out in January 2026. Version 2 is 43% shorter. Anthropic says the updates <a class="src" href="https://www.anthropic.com/news/updating-claudes-constitution"><q class="news">don’t imply significant changes to Claude’s everyday behavior</q></a>. That is a claim about models, and this page compares only texts.</p></div></div>
<div class="length" role="img" aria-label="Version 1 has 28,818 words. Version 2 has 16,452."><div style="--w:100%"><span>Version 1</span><b>28,818 words</b></div><div class="now" style="--w:57.1%"><span>Version 2</span><b>16,452 words</b></div></div>
<table><caption>Five changes to know</caption><thead><tr><th scope="col">About</th><th scope="col">Version 1, January</th><th scope="col">Version 2, December</th></tr></thead><tbody>"""
    + "".join(f'<tr><th scope="row">{a}</th><td data-label="Version 1, January">{b}</td><td data-label="Version 2, December">{c}</td></tr>' for a, b, c in ROWS)
    + "</tbody></table>"
    + more(("changes.html", "Every change we could find, with both texts linked"))
)


def switcher(here: str) -> str:
    links = "".join(f'<a href="{u}"{" aria-current=page" if u == here else ""}>{t}</a>' for u, t in PAGES)
    return f'<nav class="switch" aria-label="Four pictures of the same idea">{links}<a href="index.html">Compare</a></nav>'


def end(here: str, line: str) -> str:
    parts = [("frame", "What it is, and what wins"), ("principals", "Who Claude helps, and whose word counts"), ("agents", "Working alone, and with other AIs"), ("conduct", "Standards of conduct"), ("declining", "Saying no, and the exemplary professional"), ("values", "Core values and good character"), ("safety", "Broad safety, and how to disagree"), ("hard-constraints", "Seven lines that are never crossed")]
    return f"""<div class="split"><h2>{line}</h2><div class="prose"><p>Whether the document works is not something a text can show. To judge the text for yourself, <a href="https://www.anthropic.com/constitution">read the original</a>. For a slower walk through it, use <a href="{MAP}">the longer explainer</a>:</p>
<ul class="parts">{"".join(f'<li><a href="{MAP}parts/{u}.html">{t}</a></li>' for u, t in parts)}</ul></div></div>
<div class="others"><p>The same idea in other pictures</p>{switcher(here)}</div>"""


def page(name: str, title: str, what: str, hero: str, nav: list[tuple[str, str]], sections: list[str], fonts: str, made: str) -> None:
    here = f"{name}.html"
    jump = "".join(f'<a href="#{i}">{t}</a>' for i, t in nav)
    (ROOT / here).write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}: Claude’s constitution, explained</title>
<meta name="description" content="{what}">
<link rel="canonical" href="{SITE}{here}">
<meta property="og:type" content="article">
<meta property="og:title" content="{title}: Claude’s constitution, explained">
<meta property="og:description" content="{what}">
<meta property="og:url" content="{SITE}{here}">
<meta property="og:image" content="{SITE}visuals/share-{name}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:,">
<link rel="stylesheet" href="base.css">
<link rel="stylesheet" href="full.css">
<link rel="stylesheet" href="{name}.css">
<script type="module" src="{name}.js"></script>
<script type="module" src="full.js"></script>
<script src="https://idvorkin-ai-tools.github.io/assets/annotate.js" defer></script>
</head>
<body class="{name}">
<a class="skip" href="#what">Skip to the text</a>
<main>
<div class="top">
<header class="bar"><span class="brand">Claude’s constitution, explained</span>{switcher(here)}</header>
{hero}
</div>
<nav class="jump" aria-label="Sections">{jump}</nav>
{chr(10).join(sections)}
</main>
<footer>
  <p>Unofficial. Not made, checked or endorsed by Anthropic. Written with Claude, the AI the document is about, so read it with that in mind. Written on 24 December 2026 against version 2 of the constitution, which Anthropic released under CC0 1.0. A script compares every quotation with its source, word for word.</p>
  <p>{made} Typefaces: {fonts}, SIL Open Font License. No trackers.</p>
</footer>
</body>
</html>
""")


def ofl(*pairs: tuple[str, str]) -> str:
    return " and ".join(f'<a href="fonts/OFL-{f}.txt">{n}</a>' for f, n in pairs)
