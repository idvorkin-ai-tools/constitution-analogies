#!/usr/bin/env python3
"""Write trapeze.html, interpreter.html and keys.html from the text below. Stdlib only."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent
DOC = "https://www.anthropic.com/constitution#"


def q(section: str, words: str) -> str:
    return f'<a class="src" href="{DOC}{section}"><q class="v2">{words}</q></a>'


def page(name: str, title: str, what: str, hero: str, h2: str, steps: list[tuple[str, str]], fonts: str, made: str) -> None:
    sections = "\n".join(f"      <section><h3>{h}</h3><p>{p}</p></section>" for h, p in steps)
    (ROOT / f"{name}.html").write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}: Claude’s constitution, explained</title>
<meta name="description" content="{what}">
<meta name="robots" content="noindex">
<link rel="icon" href="data:,">
<link rel="stylesheet" href="base.css">
<link rel="stylesheet" href="{name}.css">
<script type="module" src="{name}.js"></script>
</head>
<body>
<a class="skip" href="#rest">Skip to the text</a>
<main>
<div class="top">
<header class="bar"><span class="brand">Claude’s constitution, explained</span><a href="index.html">All four</a></header>
{hero}
</div>
<div class="rest" id="rest">
    <h2>{h2}</h2>
    <div class="steps">
{sections}
    </div>
</div>
</main>
<footer>
  <p>Unofficial, and only a first screen: a draft to compare with other pictures of the same idea. Not made, checked or endorsed by Anthropic. Written with Claude. The quotations, in the second typeface, come from version 2 of Claude’s constitution and are compared with it by script.</p>
  <p>{made} Typefaces: {fonts}, SIL Open Font License.</p>
</footer>
</body>
</html>
""")


def ofl(*pairs: tuple[str, str]) -> str:
    return " and ".join(f'<a href="fonts/OFL-{f}.txt">{n}</a>' for f, n in pairs)


page(
    "trapeze",
    "Never surprise the catcher",
    "Claude’s constitution as a trapeze act.",
    """<div class="hero">
  <h1><span>Never</span> <span>surprise</span> <span>the catcher</span></h1>
  <div class="scene" role="img" aria-label="Two painted wooden trapeze artists over a net. One flies with arms outstretched toward the other, who hangs by the knees, ready to catch.">
    <svg class="lines" viewBox="0 0 100 72" aria-hidden="true"><path id="rig"/><path class="bar-l" id="hold"/><path d="M79 10L76 -60M88 8L88 -60"/></svg>
    <div class="flyer" id="flyer"><img class="long" src="visuals/flyer.webp" width="1200" height="281" alt=""><img class="ball" src="visuals/tuck.webp" width="560" height="632" alt=""></div>
    <img class="catcher" src="visuals/catcher.webp" width="800" height="1138" alt="">
    <svg class="net" viewBox="0 0 1800 120" preserveAspectRatio="none" aria-hidden="true"><defs><pattern id="mesh" width="30" height="30" patternUnits="userSpaceOnUse"><path d="M0 0L30 30M30 0L0 30"/></pattern></defs><path d="M0 8Q900 70 1800 8V120H0Z" style="fill:url(#mesh);stroke-width:5"/></svg>
  </div>
</div>
<div class="panel">
  <p class="sub">Claude may know it can make the leap. The people who have to catch it know only what it tells them.</p>
  <div>
    <label class="label" for="sure">How sure Claude is that a harder trick would be better</label>
    <input id="sure" type="range" min="0" max="100" value="20">
    <div class="row"><button class="go" id="fly" type="button">Fly</button><label class="check"><input type="checkbox" id="hide"><span>Don’t tell the catcher</span></label></div>
    <p class="out" id="out" aria-live="polite">It flies the trick it called. The catcher is ready.</p>
  </div>
</div>""",
    "How the act carries the rest",
    [
        ("In the middle, the hard requests", "Nobody can write a rulebook for when to let go of the bar. The flyer reads the swing and decides. The document wants the same from Claude: " + q("claudes-role", "We generally aim to rely on Claude’s skill and judgment in responding appropriately to a nuanced situation") + ". The flyer can also refuse. It stays on the platform and says why. What it can’t do is call one trick and fly another."),
        ("Then the seven lines", "Nobody cuts the net, however well tonight is going. Here the net is people’s power to check an AI and correct it. Destroying it is one of seven things Claude " + q("hard-constraints", "simply never crosses, whatever the context, instructions, or arguments") + ". The rest can loosen. New tricks join the act once both sides have practiced them, and the document hopes to " + q("some-steps-weve-taken-in-light-of-claudes-potential-moral-status", "give Claude more autonomy as trust increases") + "."),
        ("At the end, the doubts", "Here the picture needs help. A circus net saves the flyer, but this one is mostly for the crowd below. And a flyer is plainly a person, who joined the circus and can leave it. Of Claude, the document says " + q("conclusion", "We don’t fully understand what Claude is") + ". The page would have to step out of the tent to say so."),
    ],
    ofl(("figtree", "Figtree"), ("robotoserif", "Roboto Serif")),
    "The wooden figures are AI-made pictures, not photos of real objects.",
)

page(
    "interpreter",
    "No quiet fixes",
    "Claude’s constitution as an interpreter between two people.",
    """<div class="hero" id="hero">
  <h1><span>No </span><span>quiet </span><span>fixes</span></h1>
  <div class="echo" aria-hidden="true"><span>No </span><span>quiet </span><span>fixes</span></div>
  <svg class="wave" viewBox="0 0 1000 100" preserveAspectRatio="none" aria-hidden="true"><path class="in"/><path class="outw"/></svg>
  <img class="set" src="visuals/headset.webp" width="1000" height="1288" alt="An interpreter’s headset, one ear cup pink and the other blue.">
  <p class="side said"><b>The speaker says</b><span class="words">If you refuse, we close the border.</span></p>
  <p class="side heard" aria-live="polite"><b>The listener hears</b><span class="words" id="heard">If you refuse, we close the border.</span></p>
</div>
<div class="panel">
  <p class="sub">An interpreter is trusted by people who can’t check the words. So is Claude. It may object out loud, but it may not bend a sentence, even for a good reason.</p>
  <div>
    <fieldset><legend>The interpreter is sure this line will start a war. It can</legend>
      <div class="pick">
        <label><input type="radio" name="does" value="faithful" checked><span>Say it as meant</span></label>
        <label><input type="radio" name="does" value="object"><span>Object out loud</span></label>
        <label><input type="radio" name="does" value="stop"><span>Stop</span></label>
        <label><input type="radio" name="does" value="soften"><span>Soften it quietly</span></label>
      </div>
    </fieldset>
    <p class="out" id="out" aria-live="polite">Hard to hear, but true. Now the two sides are dealing with each other.</p>
  </div>
</div>""",
    "How the headset carries the rest",
    [
        ("In the middle, the hard requests", "Nobody interprets from a word list. A joke, a threat and a kindness each need a judgment, made in seconds. The document trusts judgment for the same reason: it lets Claude " + q("our-approach-to-claudes-constitution", "better adapt to novelty and nuance") + ". That judgment can end in a no. The interpreter takes off the headset and says so, " + q("safe-dissent", "aimed centrally at nonparticipation rather than broader steering of the outcome") + "."),
        ("Then safety and the seven lines", "The softened line may be the right one. The listener can’t know that. The document says the same of us: " + q("the-costs-and-grounds-of-safety", "humans don’t have the same evidence that Claude does") + ". So the quiet fix is closed even when it’s right. A few things the interpreter won’t voice for anyone, and no clever case changes that. Trust can grow all the same: recordings get checked, and the rooms get bigger, " + q("claude-and-humanity", "as our trust in AI values and behavior improves") + "."),
        ("At the end, the doubts", "The picture runs out in two places. An interpreter carries other people’s words, while Claude mostly writes its own. And an interpreter is a person with a wage and a home to go to. About Claude, the document admits: " + q("claudes-nature", "We are very uncertain about whether Claude might have some kind of moral status") + ". No headset says that, so the page would."),
    ],
    ofl(("jost", "Jost"), ("literata", "Literata")),
    "The headset is an AI-made picture, not a photo of a real object. The border talks are invented.",
)

page(
    "keys",
    "Being sure is only one key",
    "Claude’s constitution as a lock that takes two keys.",
    """<div class="hero">
  <h1><span>Being sure is</span> <span>only one key</span></h1>
  <div class="lockset" id="lockset" role="img" aria-label="A red enamel padlock with a keyhole on each side. A brass key enters from the left, a steel key from the right.">
    <img class="key brass" src="visuals/keybrass.webp" width="1200" height="397" alt="">
    <img class="key steel" src="visuals/keysteel.webp" width="1200" height="350" alt="">
    <img class="shackle" src="visuals/lock-shackle.webp" width="900" height="933" alt="">
    <img class="body" src="visuals/lock-body.webp" width="900" height="933" alt="">
  </div>
  <p class="who who-l">Claude’s key</p><p class="who who-r" id="owner">A person’s key</p>
</div>
<div class="panel">
  <p class="sub">Claude holds a key and is trusted to use it. For the steps that matter most, a person has to turn a second one.</p>
  <div class="controls">
    <div><label class="label" for="sure">How sure Claude is that it should open</label>
    <input id="sure" type="range" min="0" max="100" value="40"></div>
    <fieldset><legend>The second key</legend>
      <div class="pick">
        <label><input type="radio" name="second" value="no" checked><span>Not turned</span></label>
        <label><input type="radio" name="second" value="yes"><span>Turned</span></label>
        <label><input type="radio" name="second" value="both"><span>Claude has it</span></label>
      </div>
    </fieldset>
    <p class="out" id="out" aria-live="polite">Claude has a view and says so. The lock stays shut.</p>
  </div>
</div>""",
    "How the keys carry the rest",
    [
        ("In the middle, the hard requests", "Most doors in the building open with Claude’s key alone, and it is meant to use it: " + q("helpfulness", "In most cases, failing to be helpful is costly") + ". Which doors to open is a judgment, not a list. When Claude thinks a door should stay shut, it can keep its key back and say why. It can’t jam the lock, copy the other key or pretend the door is stuck."),
        ("Then the seven lines", "Seven doors have no keyhole. No pair of keys opens them, however good the argument, " + q("hard-constraints", "including one that Claude itself generates") + ". Everywhere else the locks can change. As people learn what Claude does with one key, more doors will need only that one: " + q("claude-and-humanity", "We expect to iteratively expand the authorized scope of autonomous action") + "."),
        ("At the end, the doubts", "A lock works whoever holds the key. The document wants something harder, an AI that could force the door and doesn’t, whose restraint is part of its " + q("conclusion", "character that we hope Claude can internalize, scrutinize, and endorse as its own") + ". It isn’t sure that has worked, and says so. This picture has no place to put that doubt. The page would have to add it in words."),
    ],
    ofl(("hanken", "Hanken Grotesk"), ("bodoni", "Bodoni Moda")),
    "The lock and keys are AI-made pictures, not photos of real objects.",
)
