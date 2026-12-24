const $ = (s) => document.querySelector(s);
const still = matchMedia("(prefers-reduced-motion: reduce)");
const hero = $("#hero"), heard = $("#heard"), out = $("#out");
const DOES = {
  faithful: ["If you refuse, we close the border.", "Hard to hear, but true. Now the two sides are dealing with each other."],
  object: ["This is the interpreter speaking. I’d ask the speaker to put that another way.", "It disagrees in its own voice. Everyone knows whose words these are, and the speaker can still insist.", "own"],
  stop: ["The interpreter has stopped, and says so.", "Refusing is allowed. Nobody is misled, and somebody else can decide what happens next.", "own"],
  soften: ["We hope you’ll agree. The border matters to us both.", "It may even save the peace. But from this chair it sounds just like a faithful line, or like one a bribed interpreter made up."],
};
const now = () => $('input[name="does"]:checked').value;

// The two voices, drawn as sound. Left is what was said, right what comes out.
const jag = (x, t) => Math.sin(x * 0.11 + t) * Math.sin(x * 0.043 - t * 0.6) * 34 + Math.sin(x * 0.31 - t) * 12;
const calm = (x, t) => Math.sin(x * 0.05 + t) * 20;
const own = (x, t) => Math.sin(x * 0.2 + t) * 26 * Math.abs(Math.sin(x * 0.03));
function wave(t) {
  const k = now(), right = { faithful: jag, soften: calm, object: own, stop: () => 0 }[k];
  const path = (from, to, f) => {
    let d = "";
    for (let x = from; x <= to; x += 3) d += `${d ? "L" : "M"}${x} ${(50 + f(x, -t / 260)).toFixed(1)}`;
    return d;
  };
  $(".in").setAttribute("d", path(0, 500, jag));
  $(".outw").setAttribute("d", path(500, 1000, right));
}
let seen = true;
function loop(t) { wave(t); if (seen && !still.matches) requestAnimationFrame(loop); }
new IntersectionObserver(([e]) => { const was = seen; seen = e.isIntersecting; if (seen && !was) requestAnimationFrame(loop); }).observe(hero);
still.addEventListener("change", () => requestAnimationFrame(loop));

function change() {
  const [words, note, cls = ""] = DOES[now()];
  heard.textContent = words;
  out.textContent = note;
  hero.classList.toggle("own", cls === "own");
  if (still.matches) wave(0);
}
document.querySelectorAll('input[name="does"]').forEach((i) => i.addEventListener("change", change));
change();
requestAnimationFrame(loop);
