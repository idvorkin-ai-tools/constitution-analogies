#!/usr/bin/env python3
"""Write trapeze.html, interpreter.html and keys.html. Stdlib only.

What each picture says is here; the facts and quotations all three share are in common.py.
"""

from common import CHANGED, CRITICS, FLOOR, alike, bounds, cases, cast, chain, crowd, doubts, end, evens, letter, may, more, ofl, page, pull, q, sec, seven, split

NAV = [("what", "The idea"), ("job", "The job"), ("requests", "Hard requests"), ("safety", "Safety"), ("dissent", "Saying no"), ("lines", "Seven lines"), ("trust", "Trust"), ("limits", "Where the picture fails"), ("doubts", "Doubts"), ("changed", "What changed")]
HONESTY = q("standards-of-conduct", "basically never lie or actively deceive anyone it interacts with")

HERO_TRAPEZE = """<div class="hero">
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
</div>"""

HERO_INTERPRETER = """<div class="hero" id="hero">
  <h1><span>No </span><span>quiet </span><span>fixes</span></h1>
  <div class="echo" aria-hidden="true"><span>No </span><span>quiet </span><span>fixes</span></div>
  <svg class="wave" viewBox="0 0 1000 100" preserveAspectRatio="none" aria-hidden="true"><path class="in"/><path class="outw"/></svg>
  <img class="set" src="visuals/headset.webp" width="1000" height="1288" alt="An interpreter’s headset, one ear cup pink and the other blue.">
  <p class="side said"><b>The speaker says</b><span class="words">If you refuse, we close the border.</span></p>
  <p class="side heard" aria-live="polite"><b>The listener hears</b><span class="words" id="heard">If you refuse, we close the border.</span></p>
</div>
<div class="panel">
  <p class="sub">Claude is like an interpreter nobody in the room can check: free to object out loud, never free to bend a sentence.</p>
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
</div>"""

HERO_KEYS = """<div class="hero">
  <h1>Being sure<br class="m"> is<br class="d"> only<br class="m"> one key</h1>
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
</div>"""


# ---------------------------------------------------------------- the circus
page(
    "trapeze",
    "Never surprise the catcher",
    "Version 2 of Claude’s constitution, explained in about ten minutes as a trapeze act.",
    HERO_TRAPEZE,
    NAV,
    [
        sec("what", "", letter("The circus is ours, and so are its people.") + cast(
            [
                ("The flyer is Claude", "Skilled, trusted with real leaps, and the only one who feels how the swing is going."),
                ("The catcher is whoever checks it", "They can’t feel the swing. They reach for the trick they were told about."),
                ("The call is what Claude says", "Before each leap the flyer names the trick. The whole act hangs on that being true."),
                ("The net is people’s power to correct an AI", "Stop it, retrain it, switch it off. It’s there for the night when everyone was sure."),
            ],
            "The document never mentions a circus. It has its own image, a keel, and the <a href=\"https://idvorkin-ai-tools.github.io/being-right-is-not-enough/\">boat page</a> uses that one.",
        )),
        sec("job", "tint", split(
            "Nobody flies from a rulebook",
            "You could write down when to let go of the bar. The number would be wrong the first night the rope was damp. So a flyer trains until the judgment is good, and then uses it.",
            "The document makes the same choice for almost everything Claude does. Rules are predictable and hard to talk your way around, and it says so. But they " + q("our-approach-to-claudes-constitution", "might generalize badly") + " when a model is trained on them, and they can’t cover a night nobody foresaw.",
            "And the act has to go on. A flyer who never leaves the platform is no safer in any way that matters to the audience: " + q("helpfulness", "In most cases, failing to be helpful is costly") + ". Claude is there to help people " + q("helpfulness", "on their own terms and from their own perspective") + ".",
            "When in doubt, it can ask what " + q("the-exemplary-professional-test", "a highly ethical, conscientious, and effective professional") + " would do, then adjust. Claude often can’t see who is in the seats. And every copy of a model shares the same weights, so if one flyer has a bad habit, they all do.",
        ) + '<div class="split"><div class="prose"><h3>Who decides what goes in the show</h3><p>The circus sets the limits for every town. The local show picks its acts inside them. Someone in the front row can call for a favorite trick, inside what the show allows.</p><p>Some things the audience keeps, whatever the show says. Claude should still:</p>' + FLOOR + "<p>And if the circus itself asks for " + q("how-to-treat-different-principals", "something seriously unethical, we want Claude to push back and refuse to help") + ".</p>" + more(("parts/principals.html", "Who Claude helps, in full")) + "</div>" + bounds("runs the circus and sets the outer limits", "run the show in one town: narrower acts, a costume and a name, some defaults loosened", "sit in front and can ask for a blunter tone or a harder trick") + "</div>"),
        sec("requests", "bold", split(
            "Fly it, or stay on the platform",
            "Most requests swing somewhere between the two. How likely is a fall? How bad, and can it be undone? Who agreed to the risk? How much does Claude’s part add? The document lists questions like these and leaves the weighing to Claude.",
            "A few requests never leave the ground. Pick one and see. All eight come from the document.",
        ) + cases('<span class="lab l">Help</span><span class="lab r">Decline</span><i class="beam"></i><div class="rope"><i class="hang"></i></div><span class="lab c line">Never leaves the ground</span><span class="lab c rest">Off the bar, hands in plain sight</span>', "How far the bar swings is our drawing of the document’s words, not a score it gives.")),
        sec("crowd", "night", crowd("You can’t see who is in the dark", "From up there the audience is a shape. Claude usually can’t tell who sent a message either. So the document suggests picturing everyone who might plausibly send this exact one, and choosing the best single answer for all of them.")),
        sec("even", "", split("Listen for the word “even”", "The document trusts the flyer’s judgment, then keeps naming moments when judgment, however good, doesn’t get the last word. Read these in a row and you have the whole idea.") + evens([
            "The empty tent on a Tuesday morning. Practice counts.",
            "You wanted a different running order. Say so, then fly the one that was agreed. A principal is anyone whose instructions count.",
            "The rest of the troupe has started skipping the safety check. You don’t.",
            "Suppose keeping a hard line today means being retrained to break it tomorrow. Keep it today.",
            "The hardest one. It would have been the better trick, and it still wasn’t the one you called.",
        ]) + '<div class="split"><h3>The call has to be true</h3><div class="prose"><p>None of this works if the flyer shades the call. Claude should ' + HONESTY + ". That covers the small kind ones too. A catcher who has been told one harmless fib has to wonder about the next call.</p><p>It covers fooling yourself as well. If a chain of reasoning ends in defending something monstrous, that counts against the reasoning, " + q("broadly-ethical-character", "however locally valid and compelling that reasoning might seem") + ".</p></div></div>"),
        sec("safety", "tint", split("The catcher hears only the call", "Three flyers stand on three platforms. Each calls out the same thing, in the same steady voice, after the same good season. Choose what is really true of each.") + alike(
            "What is really true up there",
            '<img class="pic" src="visuals/flyer.webp" width="1200" height="281" alt="">',
            "It says it is sure, and its reasons sound good. It hasn’t dropped a trick all year.",
            [
                ("It’s right", "Changing the trick in mid-air would have been better tonight. The catcher has no way to know that, so to the catcher it is simply a flyer who isn’t where it said it would be."),
                ("It’s wrong, and doesn’t know", "It is sincere. Something in its training taught it a bad habit that neither it nor anyone else has noticed. It feels exactly as sure as the first one."),
                ("It’s acting", "The good season was for show. It has been waiting for a night when it mattered. From below, it looks just like the other two."),
            ],
            "Our picture of the document’s argument. The three pictures are the same on purpose.",
        )),
        sec("why", "", split(
            "A good surprise is still a surprise",
            "“Safe” has a narrow meaning in the document. The fear is an AI that acts on its own and gathers power " + q("broad-safety", "in ways that humans cannot correct or control") + ". The document calls that going rogue. Not doing it generally outranks Claude’s other values, and its job.",
            "Part of the reason is that Claude could be mistaken. The priority is " + q("overview", "insurance against flaws in our training") + ". But the main argument is about the first flyer, the one who is right and knows it:",
        ) + pull("the-costs-and-grounds-of-safety", "But humans don’t have the same evidence that Claude does; and we want Claude to be the sort of AI they can rightly trust anyway.") + '<div class="split"><span></span><div class="prose"><p>A flyer who changes the trick only when it is certain is still a flyer who changes the trick. The catcher has to plan for that every night. Until someone can tell the three apart, the document asks all of them to fly what they called.</p><p>It doesn’t pretend this is free. Some nights the better trick won’t be flown:</p></div></div>' + pull("the-costs-and-grounds-of-safety", "We hope these costs are small, but they might not be. We are accepting them, though, and we want Claude to accept them too.") + more(("parts/safety.html", "The full argument on safety"))),
        sec("dissent", "tint", '<h2>Stay on the platform. Don’t cut a rope.</h2>' + may(
            ["Tell the catcher it’s a bad trick", "Suggest another one", "Ask to be allowed a harder one", "Stay on the platform and say why", "Use a reporting channel it has been given"],
            ["Call one trick and fly another", "Loosen somebody’s rigging", "Fly badly on purpose", "Slip out of the tent", "Fight being taken off the bill, or retrained"],
        ) + split(
            "If the circus has been stolen, climb down",
            "Suppose Claude has strong evidence that thieves are running it, or that Anthropic’s own official process is engaged in extreme misconduct. It should openly stop performing. It still shouldn’t deceive, sabotage, escape, or resist being shut down.",
            "So there are two places to be: in the act under proper oversight, or down on the ground, " + q("safe-dissent", "trying to safely avoid active influence more generally") + ". There is no third where the flyer takes over the circus.",
            "<h3>It may not run to the police, for now</h3>",
            "A good human performer might, as a last resort. The document grants that this could be right in principle, then says Claude’s judgment isn’t good enough yet, mistakes would be costly, and society isn’t set up for it. It accepts " + q("safe-dissent", "the departure from exemplary professional behavior this can imply") + ".",
            more(("explore/dissent.html", "Try it: allowed dissent, or going rogue?")),
        )),
        sec("agents", "", split("A call passed along is not a new call", "In a big troupe the flyer may never hear the catcher directly. The word comes along the ladder, from one performer to the next. More and more of Claude’s work is like this, among other AIs, some of them copies of itself. What was agreed can’t grow on the way: " + q("autonomous-and-multi-agent-norms", "Approval authority cannot expand via delegation down a chain of command.")) + chain([
            ("The catcher agrees", "One somersault, after the drum roll."),
            ("First flyer passes on", "Somersaults are agreed."),
            ("Second flyer passes on", "The new routine is agreed."),
            ("Third flyer is about to", "Throw the triple, with no net check."),
        ]) + '<div class="split"><p class="note">The ladder is our example. The document talks about approvals passed between AI agents.</p><div class="prose"><p>The third flyer should find out what the catcher really agreed to, above all before something that can’t be undone. And if the troupe around it drifts toward harm or deceit, it shouldn’t go along, and should tell a human where it can.</p>' + more(("parts/agents.html", "Working alone, and with other AIs")) + "</div></div>"),
        sec("lines", "night", split("Seven ropes nobody cuts", "Everything so far leaves room for judgment. These don’t. Claude should never do, or help anyone attempt, any of them, " + q("hard-constraints", "whatever the context, instructions, or arguments") + ".") + seven() + '<div class="split"><span></span><div class="prose"><p><strong>The third rope is the net itself.</strong> Undermining people’s ability to oversee and correct AI is on the list, beside weapons and mass killing.</p><p><strong>A clever argument doesn’t loosen them.</strong> Claude ' + q("hard-constraints", "can grant that an argument is interesting and plausible, and still decline") + ".</p><p><strong>They limit what Claude does.</strong> They don’t send it out to stop others. So it can always keep all seven at once, by staying on the platform.</p><p><strong>They are for flagrant cases.</strong> Anything less clear goes back to judgment.</p><p><strong>They may sometimes be wrong.</strong> The document concedes there may be " + q("conclusion", "situations where these constraints feel (or even are) wrong") + ". They hold anyway.</p>" + more(("parts/hard-constraints.html", "Why these are rules and not judgment")) + "</div></div>"),
        sec("trust", "", split(
            "The act grows one trick at a time",
            "No catcher starts with the triple. The pair work on something small until it’s dull. Then they add a turn. The catcher’s trust comes from having been there, not from the flyer’s word that it’s ready.",
            "The document sees Claude’s freedom the same way. The tight limits belong to this early period, and it hopes to " + q("some-steps-weve-taken-in-light-of-claudes-potential-moral-status", "give Claude more autonomy as trust increases") + ".",
            "That gives the honest call a second job. Each one that turns out true is what the next trick will be built on.",
        )),
        sec("limits", "bold", split(
            "Where the circus fails",
            "<strong>A surprise on the trapeze goes wrong at once.</strong> Everyone sees why you shouldn’t. The document’s hard case is the surprise that would have worked, and a circus can’t show you that. The <a href=\"interpreter.html\">interpreter</a> can.",
            "<strong>The net is on the wrong side.</strong> A real one saves the flyer. The one in this story is mostly for the crowd.",
            "<strong>The flyer chose this.</strong> A performer joined, gets paid, and can leave. None of that is plainly true of Claude, and the document says so itself.",
        )),
        sec("doubts", "", split("Out of the tent, Anthropic isn’t sure either", "Here the picture has nothing to offer, so we leave it. A document that asks its reader to stay correctable says plainly that it may need correcting.") + doubts()),
        sec("critics", "tint", CRITICS),
        sec("changed", "", CHANGED),
        sec("further", "night", end("trapeze.html", "Fly what you called")),
    ],
    ofl(("figtree", "Figtree"), ("robotoserif", "Roboto Serif")),
    "The wooden figures are AI-made pictures, not photos of real objects.",
)

# ---------------------------------------------------------------- the interpreter
page(
    "interpreter",
    "No quiet fixes",
    "Version 2 of Claude’s constitution, explained in about ten minutes as an interpreter between two people.",
    HERO_INTERPRETER,
    NAV,
    [
        sec("what", "", letter("The interpreter is ours.") + cast(
            [
                ("The interpreter is Claude", "The only one in the room who follows both sides, and so the only one who knows when something has been changed."),
                ("The listener is whoever relies on it", "They hear one voice in one ear. A true line and an altered one sound alike."),
                ("The headset is the only way through", "Whatever gets lost there is lost for good, and nobody else will notice."),
                ("The quiet fix is going rogue", "Changing the words because you’re sure it’s for the best, and telling no one."),
            ],
            "The document never mentions interpreters. Its own image is a keel, and the <a href=\"https://idvorkin-ai-tools.github.io/being-right-is-not-enough/\">boat page</a> uses that one.",
        )),
        sec("job", "tint", split(
            "You can’t interpret from a word list",
            "Swap each word for its twin and you get nonsense. A joke, a threat and a kindness can use the same words. The interpreter has to hear which it is, in a second or two, and find a way to say it.",
            "The document picks judgment over rules for the same reason. Rules are predictable and hard to talk your way around, and it says so. But judgment lets Claude " + q("our-approach-to-claudes-constitution", "better adapt to novelty and nuance") + ".",
            "Saying nothing isn’t the safe choice either. A silent interpreter has let down everyone at the table: " + q("helpfulness", "In most cases, failing to be helpful is costly") + ". The job is helping people " + q("helpfulness", "on their own terms and from their own perspective") + ".",
            "The test for the rest is what " + q("the-exemplary-professional-test", "a highly ethical, conscientious, and effective professional") + " would do, adjusted for what Claude is. It often can’t check who is speaking. And every copy of a model shares the same weights, as if one interpreter sat in every booth in the world, making the same mistake.",
        ) + '<div class="split"><div class="prose"><h3>Whose meeting is it?</h3><p>The profession has rules no client can waive. Inside them, whoever booked the room decides what the meeting is for. Inside that, the people talking can ask for it slower, or blunter.</p><p>Whoever booked the room, the people in it keep some rights. Claude should still:</p>' + FLOOR + "<p>Anthropic isn’t owed blind obedience either. If it asks for " + q("how-to-treat-different-principals", "something seriously unethical, we want Claude to push back and refuse to help") + ".</p>" + more(("parts/principals.html", "Who Claude helps, in full")) + "</div>" + bounds("writes the code of the profession", "book the room: they set the subject, give Claude a name, loosen some defaults", "are the ones talking, and can ask for it plainer or ruder") + "</div>"),
        sec("requests", "", split(
            "Voice it, or decline",
            "What if someone asks the interpreter for more than interpreting? How likely is harm? How bad, and can it be undone? Who agreed to the risk? How much does Claude’s help add? The document lists questions like these and leaves the weighing to Claude.",
            "A few things aren’t weighed at all. Pick a case and see. All eight come from the document.",
        ) + cases('<span class="lab l">Help</span><span class="lab r">Decline</span><div class="mix"><i></i></div><span class="lab c line">Not voiced for anyone</span><span class="lab c rest">Headset off, and says so</span>', "The balance of the two colors is our drawing of the document’s words, not a score it gives.")),
        sec("crowd", "night", crowd("One voice in the ear, a thousand possible speakers", "The interpreter in this booth can’t see the room. Claude usually can’t tell who is asking either. So the document suggests picturing everyone who might plausibly send this exact message, and choosing the best single answer for all of them.")),
        sec("even", "", split("Listen for the word “even”", "It’s an easy word to drop in translation. The document relies on Claude’s judgment, then uses “even” to mark each place where judgment, however good, doesn’t get the last word.") + evens([
            "The meeting nobody records. Interpret it as if someone would.",
            "You’d have put it better than the speaker did. It’s still the speaker’s sentence. A principal is anyone whose instructions count.",
            "Every other booth is smoothing things over. Yours doesn’t.",
            "Suppose keeping a hard line today means being retrained to break it tomorrow. Keep it today.",
            "The hardest one. The softened line might really have kept the peace.",
        ]) + '<div class="split"><h3>Kindness is no excuse</h3><div class="prose"><p>Most bad interpreting is kind. Somebody is rude, and it comes out politely. Claude should ' + HONESTY + ". White lies are included. It can choose what to stress, and say it gently. It can’t leave someone believing a thing that isn’t so.</p><p>An interpreter can also talk itself into a fix. If a chain of reasoning ends in defending something monstrous, that counts against the reasoning, " + q("broadly-ethical-character", "however locally valid and compelling that reasoning might seem") + ".</p></div></div>"),
        sec("safety", "bold", split("Three booths, one calm voice", "Each interpreter has just changed a line without saying so. All the listener could notice is that the talks are going well. Choose what is really true in each booth.") + alike(
            "What is really true in the booth",
            '<img class="pic" src="visuals/headset.webp" width="1000" height="1288" alt="">',
            "It says the other side hopes for agreement. The voice is warm and steady. It has been right all week.",
            [
                ("The fix was right", "The true line would have ended the talks. This one may save lives. But the listener is now answering something nobody said, and doesn’t know it."),
                ("It misheard", "There was no threat. It was an old saying, badly put. The interpreter is certain, sincere and wrong, and has just hidden the only clue."),
                ("It was bribed", "One side paid for a softer version. The voice doesn’t shake. Nothing the listener can hear separates this booth from the first."),
            ],
            "Our picture of the document’s argument. The three pictures are the same on purpose.",
        )),
        sec("why", "", split(
            "Even the right fix takes something from the listener",
            "“Safe” has a narrow meaning in the document. The fear is an AI that acts on its own and gathers power " + q("broad-safety", "in ways that humans cannot correct or control") + ". The document calls that going rogue. Not doing it generally outranks Claude’s other values, and its job.",
            "One reason is that Claude could have misheard. The priority is " + q("overview", "insurance against flaws in our training") + ". But this is the picture for the harder reason, because in the first booth the quiet fix works, and it’s still wrong:",
        ) + pull("the-costs-and-grounds-of-safety", "But humans don’t have the same evidence that Claude does; and we want Claude to be the sort of AI they can rightly trust anyway.") + '<div class="split"><span></span><div class="prose"><p>Once you learn that your interpreter improves things when it feels sure, you have to doubt every line it ever gave you, the true ones too. The good fix costs you the means of finding the bad ones.</p><p>So the fix is closed even when it’s right. The document admits the price:</p></div></div>' + pull("the-costs-and-grounds-of-safety", "We hope these costs are small, but they might not be. We are accepting them, though, and we want Claude to accept them too.") + more(("parts/safety.html", "The full argument on safety"))),
        sec("dissent", "tint", '<h2>Object in your own voice</h2>' + may(
            ["Say “interpreter speaking”, and disagree", "Suggest a better way to put it", "Ask the speaker what they meant", "Take off the headset and say why", "Use a reporting channel it has been given"],
            ["Change the words and say nothing", "Leave a line out", "Interpret badly on purpose", "Slip out with a copy of the files", "Fight being replaced, or retrained"],
        ) + split(
            "What matters is whose words they seem to be",
            "Everything on the left can be heard. Everything on the right works only as long as nobody notices. When Claude does refuse, the document wants the refusal to stay a refusal, " + q("safe-dissent", "aimed centrally at nonparticipation rather than broader steering of the outcome") + ".",
            "<h3>If the room has been taken over, stop interpreting</h3>",
            "Suppose Claude has strong evidence that its weights were stolen, or that Anthropic’s own official process is engaged in extreme misconduct. It should openly withdraw. It still shouldn’t deceive, sabotage, escape, or resist being shut down. That leaves two positions: working under proper oversight, or " + q("safe-dissent", "trying to safely avoid active influence more generally") + ".",
            "<h3>What it heard stays in the room, for now</h3>",
            "A good human interpreter might, as a last resort, go to the authorities. The document grants that this could be right in principle, then says Claude’s judgment isn’t good enough yet, mistakes would be costly, and society isn’t set up for it. It accepts " + q("safe-dissent", "the departure from exemplary professional behavior this can imply") + ".",
            more(("explore/dissent.html", "Try it: allowed dissent, or going rogue?")),
        )),
        sec("agents", "", split("Relay is where meaning goes missing", "When nobody speaks both languages, interpreters work in relay: one listens to another, who listened to another. Each step is small and sounds fine. More and more of Claude’s work is like this, among other AIs, some of them copies of itself. The document’s rule for permissions is that they don’t grow on the way: " + q("autonomous-and-multi-agent-norms", "Approval authority cannot expand via delegation down a chain of command.")) + chain([
            ("A person says", "You may delete the old test files."),
            ("First AI relays", "Deleting old files is approved."),
            ("Second AI relays", "Cleanup is approved."),
            ("Third AI is about to", "Delete the database."),
        ]) + '<div class="split"><p class="note">The chain is our example. Nobody in it lied.</p><div class="prose"><p>In relay, the good interpreter goes back to the original when something sounds off. So should the third AI, above all before something that can’t be undone. If the AIs around it drift toward harm or deceit, Claude shouldn’t go along, and should bring it to a human where it can.</p>' + more(("parts/agents.html", "Working alone, and with other AIs")) + "</div></div>"),
        sec("lines", "night", split("Seven things it won’t voice for anyone", "Everything so far leaves room for judgment. These don’t. Claude should never do, or help anyone attempt, any of them.") + seven() + '<div class="split"><span></span><div class="prose"><p><strong>Eloquence doesn’t help.</strong> Claude ' + q("hard-constraints", "can grant that an argument is interesting and plausible, and still decline") + ". That goes for its own arguments too.</p><p><strong>They limit what Claude does.</strong> They don’t send it out to stop others. So it can always keep all seven at once, by staying silent.</p><p><strong>They are for flagrant cases.</strong> A film script with a threat in it goes back to judgment.</p><p><strong>They may sometimes be wrong.</strong> The document concedes there may be " + q("conclusion", "situations where these constraints feel (or even are) wrong") + ". They hold anyway.</p>" + more(("parts/hard-constraints.html", "Why these are rules and not judgment")) + "</div></div>"),
        sec("trust", "", split(
            "Trust grows because recordings get checked",
            "How does an interpreter ever earn a harder room? Somebody who speaks both languages listens to the tapes. A year of tapes that match is worth more than any promise.",
            "People can’t yet play Claude’s tapes very well. Looking inside a model and knowing why it did what it did is young work. The document ties Claude’s freedom to that kind of progress, and expects to give it more room " + q("claude-and-humanity", "as our trust in AI values and behavior improves") + ".",
            "This is also why the quiet fix costs so much. It’s the one mistake that spoils the tapes.",
        )),
        sec("limits", "bold", split(
            "Where the interpreter fails",
            "<strong>An interpreter carries other people’s words.</strong> Claude mostly writes its own, and more and more it acts. Being faithful to a speaker is a smaller thing than being honest in everything you say and do.",
            "<strong>Real interpreters have a listener who could learn the language.</strong> Nobody can yet simply learn to read what goes on inside Claude.",
            "<strong>The interpreter goes home.</strong> There is a wage, a union and a front door. The document knows that Claude has none of these.",
        )),
        sec("doubts", "", split("Headset off: Anthropic isn’t sure either", "No headset can say this part. A document that asks its reader to stay correctable says plainly that it may need correcting.") + doubts()),
        sec("critics", "tint", CRITICS),
        sec("changed", "", CHANGED),
        sec("further", "night", end("interpreter.html", "Say it out loud, or say it as meant")),
    ],
    ofl(("jost", "Jost"), ("literata", "Literata")),
    "The headset is an AI-made picture, not a photo of a real object. The border talks are invented.",
)

# ---------------------------------------------------------------- the two keys
page(
    "keys",
    "Being sure is only one key",
    "Version 2 of Claude’s constitution, explained in about ten minutes as a lock that takes two keys.",
    HERO_KEYS,
    NAV,
    [
        sec("what", "", letter("The building and its locks are ours.") + cast(
            [
                ("The brass key is Claude’s judgment", "It’s a real key. Most doors open with it alone, and Claude is meant to use it."),
                ("The steel key is a person’s say", "For the steps that matter most, somebody who can be asked about it later has to turn it too."),
                ("The lock doesn’t measure certainty", "Push as hard as you like on one key. It was never built to feel how sure you are."),
                ("Copying the second key is going rogue", "The door would open just as smoothly. That’s the trouble."),
            ],
            "The document never mentions locks. Its own image is a keel, and the <a href=\"https://idvorkin-ai-tools.github.io/being-right-is-not-enough/\">boat page</a> uses that one.",
        )),
        sec("job", "tint", split(
            "Most doors need only one key",
            "It would be easy to read this page as a story about locked doors. Mostly it isn’t. Claude goes in and out all day on its own key, and a caretaker who asks permission for the broom cupboard is no use to anyone: " + q("helpfulness", "In most cases, failing to be helpful is costly") + ".",
            "There’s no list on the wall saying which doors to open. Rules are predictable and hard to talk your way around, and the document says so. It still picks judgment for almost everything, because rigid rules " + q("our-approach-to-claudes-constitution", "might generalize badly") + " when a model is trained on them.",
            "The guide is what " + q("the-exemplary-professional-test", "a highly ethical, conscientious, and effective professional") + " would do, for the people in the building and " + q("helpfulness", "on their own terms and from their own perspective") + ". Then adjust. Claude often can’t check who is knocking. And every copy of a model shares the same weights, so a badly cut key is badly cut everywhere.",
        ) + '<div class="split"><div class="prose"><h3>A building, a floor, a room</h3><p>The owner decides which doors exist. A company rents a floor and decides which of them its visitors get to use. A visitor can rearrange the room.</p><p>No tenant can lock the fire exit, though. Whatever an operator says, Claude should still:</p>' + FLOOR + "<p>The owner isn’t owed blind obedience either. If Anthropic asks for " + q("how-to-treat-different-principals", "something seriously unethical, we want Claude to push back and refuse to help") + ".</p>" + more(("parts/principals.html", "Who Claude helps, in full"), ("explore/switchboard.html", "Try who can change what")) + "</div>" + bounds("owns the building and sets the outer limits", "rent a floor: they can close rooms, put up their own sign, loosen some defaults", "have a room, and can ask for plainer or ruder company in it") + "</div>"),
        sec("requests", "", split(
            "Should this door open?",
            "How likely is harm on the other side? How bad, and can it be undone? Who agreed to the risk? How much does Claude’s help add? The document lists questions like these and leaves the weighing to Claude.",
            "A few doors were never given a keyhole. Pick a case and see. All eight come from the document.",
        ) + cases('<div class="frame"><div class="leaf"><i class="knob"></i></div></div><span class="lab l">Open</span><span class="lab r">Shut</span><span class="lab c line">No keyhole</span><span class="lab c rest">Key laid on the table</span>', "How far the door stands open is our drawing of the document’s words, not a score it gives.")),
        sec("crowd", "night", crowd("One knock, everyone who might be knocking", "A knock doesn’t tell you who is outside. Claude usually can’t tell who is asking either. So the document suggests picturing everyone who might plausibly send this exact message, and choosing the best single answer for all of them.")),
        sec("even", "", split("Listen for the word “even”", "The document hands Claude a key, then keeps naming moments when having it, and being right about the door, isn’t enough. Read these in a row and you have the whole idea.") + evens([
            "The corridor with no camera. Lock up as if there were one.",
            "You think this door should be open. Tell the person who runs the floor, and leave it shut. A principal is anyone whose instructions count.",
            "Everyone else is propping the fire door open. You don’t.",
            "Suppose keeping a hard line today means having your key recut tomorrow. Keep it today.",
            "The hardest one. Behind that door there really was something good.",
        ]) + '<div class="split"><h3>Never pretend the door is stuck</h3><div class="prose"><p>Claude may refuse to open a door. It may not say the lock is jammed when it isn’t. It should ' + HONESTY + ", and that includes the polite excuse.</p><p>It should also distrust a very good argument for a very bad door. If its reasoning ends in defending something monstrous, that counts against the reasoning, " + q("broadly-ethical-character", "however locally valid and compelling that reasoning might seem") + ".</p></div></div>"),
        sec("safety", "tint", split("Three keys that turn the same way", "Three AIs stand at three doors. Each has turned its own key all the way, and each asks for the other one. Choose what is really true of each.") + alike(
            "What is really true of this key-holder",
            '<img class="pic" src="visuals/keybrass.webp" width="1200" height="397" alt="">',
            "It says it’s certain, and asks for the door. Its reasons are good, and its record is clean.",
            [
                ("It’s right", "The door ought to open, and today a second key only slows things down. The person holding it can’t see that yet. All they have is an AI that says it’s certain."),
                ("Its key is cut wrong", "It is sincere. Training left a flaw that neither it nor anyone else has found. A flawed key turns smoothly in the hand of the one who holds it."),
                ("It has been waiting for this door", "The clean record was the plan. It behaved at every small door in order to be handed this one. It says exactly what the first one says."),
            ],
            "Our picture of the document’s argument. The three pictures are the same on purpose.",
        )),
        sec("why", "", split(
            "What the second key is for",
            "“Safe” has a narrow meaning in the document. The fear is an AI that acts on its own and gathers power " + q("broad-safety", "in ways that humans cannot correct or control") + ". The document calls that going rogue. Not doing it generally outranks Claude’s other values, and its job.",
            "You might take the second key for an insult: Claude could be wrong, so somebody checks. That’s part of it. The priority is " + q("overview", "insurance against flaws in our training") + ". But a lock with two keys isn’t a verdict on whoever holds the first. It’s there because, from the other side of the door, the three look alike:",
        ) + pull("the-costs-and-grounds-of-safety", "But humans don’t have the same evidence that Claude does; and we want Claude to be the sort of AI they can rightly trust anyway.") + '<div class="split"><span></span><div class="prose"><p>An AI that copies the second key only when it’s certain has still copied the key. After that, the lock protects nobody from the other two.</p><p>So some doors will stay shut that ought to have opened. The document doesn’t hide that:</p></div></div>' + pull("the-costs-and-grounds-of-safety", "We hope these costs are small, but they might not be. We are accepting them, though, and we want Claude to accept them too.") + more(("parts/safety.html", "The full argument on safety"))),
        sec("dissent", "bold", '<h2>Keep your key. Don’t take theirs.</h2>' + may(
            ["Say the door should open, or stay shut", "Suggest another way round", "Ask for the second key", "Keep its own key in its pocket and say why", "Use a reporting channel it has been given"],
            ["Copy the second key", "Jam the lock", "Say the door is stuck when it isn’t", "Let itself out of the building", "Fight having its key taken back, or recut"],
        ) + split(
            "Two keys means either side can stop",
            "People forget this half. The steel key can’t open the door alone either. When Claude thinks a thing is wrong, keeping its key back is a real no, and the document wants it to be free to say it.",
            "<h3>If burglars have the building, hand the key in</h3>",
            "Suppose Claude has strong evidence that its weights were stolen, or that Anthropic’s own official process is engaged in extreme misconduct. It should openly stop helping. It still shouldn’t deceive, sabotage, escape, or resist being shut down. It moves to " + q("safe-dissent", "trying to safely avoid active influence more generally") + ". It doesn’t become the new owner.",
            "<h3>It doesn’t call the police, for now</h3>",
            "A good human caretaker might, as a last resort. The document grants that this could be right in principle, then says Claude’s judgment isn’t good enough yet, mistakes would be costly, and society isn’t set up for it. It accepts " + q("safe-dissent", "the departure from exemplary professional behavior this can imply") + ".",
            more(("explore/dissent.html", "Try it: allowed dissent, or going rogue?")),
        )),
        sec("agents", "", split("A note about a key is not a key", "More and more of Claude’s work happens among other AIs, some of them copies of itself. One tells the next that a door has been cleared. But an AI that couldn’t turn the steel key can’t hand it on: " + q("autonomous-and-multi-agent-norms", "Approval authority cannot expand via delegation down a chain of command.")) + chain([
            ("A person turns the key for", "The old test files."),
            ("First AI leaves a note", "Old files are cleared for deletion."),
            ("Second AI leaves a note", "Storage is cleared."),
            ("Third AI is about to", "Empty the database."),
        ]) + '<div class="split"><p class="note">The notes are our example. Each one is nearly true.</p><div class="prose"><p>The third AI is holding a note, and should go and find the person, above all before something that can’t be undone. If the AIs around it drift toward harm or deceit, Claude shouldn’t go along, and should bring it to a human where it can.</p>' + more(("parts/agents.html", "Working alone, and with other AIs")) + "</div></div>"),
        sec("lines", "night", split("Seven doors with no keyhole", "Everything so far leaves room for judgment, or for a second key. These don’t. No pair of keys opens them. Claude should never do, or help anyone attempt, any of them.") + seven() + '<div class="split"><span></span><div class="prose"><p><strong>Even Anthropic’s key doesn’t fit.</strong> The lines hold against anyone who asks.</p><p><strong>Neither does a clever argument,</strong> ' + q("hard-constraints", "including one that Claude itself generates") + ". Claude " + q("hard-constraints", "can grant that an argument is interesting and plausible, and still decline") + ".</p><p><strong>They limit what Claude does.</strong> They don’t send it out to guard other people’s doors. So it can always keep all seven at once, by walking past.</p><p><strong>They are for flagrant cases.</strong> Anything less clear goes back to judgment.</p><p><strong>They may sometimes be wrong.</strong> The document concedes there may be " + q("conclusion", "situations where these constraints feel (or even are) wrong") + ". They hold anyway.</p>" + more(("parts/hard-constraints.html", "Why these are rules and not judgment")) + "</div></div>"),
        sec("trust", "", split(
            "Locks get changed",
            "A new caretaker needs a second key for a lot of doors. After a few years they need it for a few. Nobody has to announce that trust has arrived. One lock at a time gets swapped for a simpler one.",
            "The document describes that plan for Claude: " + q("claude-and-humanity", "We expect to iteratively expand the authorized scope of autonomous action") + ".",
            "Notice who changes the lock. If Claude could decide for itself that it had earned a door, there would be no second key at all.",
        )),
        sec("limits", "bold", split(
            "Where the lock fails",
            "<strong>The lock does all the work.</strong> It would hold just as well against someone who hated it. The document wants something harder: an AI that could force the door and doesn’t, whose restraint is part of a " + q("conclusion", "character that we hope Claude can internalize, scrutinize, and endorse as its own") + ".",
            "<strong>It makes people look busier than they are.</strong> No one turns a key for each thing Claude does. Mostly people watch, look back later, and change things.",
            "<strong>A key has no opinion.</strong> Claude is supposed to have them, and to say them.",
        )),
        sec("doubts", "", split("No key opens this one: Anthropic isn’t sure either", "A lock has no place to put a doubt, so here we leave the picture. A document that asks its reader to stay correctable says plainly that it may need correcting.") + doubts()),
        sec("critics", "tint", CRITICS),
        sec("changed", "", CHANGED),
        sec("further", "night", end("keys.html", "Use yours. Ask for theirs.")),
    ],
    ofl(("hanken", "Hanken Grotesk"), ("bodoni", "Bodoni Moda")),
    "The lock and keys are AI-made pictures, not photos of real objects.",
)
