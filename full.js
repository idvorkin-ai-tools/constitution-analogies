// The parts the three full pages share: cases, senders, look-alikes.
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];

// The cases live in the HTML; this only picks one and moves the page's own gauge.
const arts = $$("#verdicts article"), picker = $("#picker"), gauge = $("#gauge");
function show(i) {
  const { kind, tilt } = arts[i].dataset;
  arts.forEach((a, n) => a.classList.toggle("on", n === i));
  gauge.dataset.kind = kind;
  gauge.style.setProperty("--t", tilt); // -8 all help, 8 all decline
}
arts.forEach((a, i) => {
  const label = document.createElement("label"), input = document.createElement("input"), span = document.createElement("span");
  Object.assign(input, { type: "radio", name: "case", checked: i === 1 });
  span.textContent = $("h3", a).textContent;
  input.addEventListener("change", () => show(i));
  label.append(input, span);
  picker.append(label);
});
picker.hidden = false;
$("#verdicts").classList.add("live");
show(1);

// A thousand senders. The colors come from the page.
const dots = $("#dots"), ctx = dots.getContext("2d"), out = $("#crowd-out");
const order = Array.from({ length: 1000 }, (_, i) => (i * 617 + 388) % 1000);
const SHARES = {
  half: [600, "Each dot is one sender. Here 600 of the thousand mean harm."],
  thousand: [1, "Each dot is one sender. One of the thousand means harm."],
  million: [1, "Each dot is now a thousand senders. Inside the ringed dot, one person means harm."],
};
function crowd() {
  const key = $('input[name="share"]:checked').value, [bad, text] = SHARES[key];
  const css = getComputedStyle(dots), calm = css.getPropertyValue("--dot"), hot = css.getPropertyValue("--hot");
  const w = dots.clientWidth, step = w / 25, h = 40 * step * 0.8, sy = h / 40, r = Math.min(step, sy) * 0.27;
  const dpr = Math.min(devicePixelRatio, 2);
  dots.width = w * dpr; dots.height = h * dpr; dots.style.height = `${h}px`;
  ctx.scale(dpr, dpr);
  const marked = new Set(order.slice(0, bad));
  for (let i = 0; i < 1000; i++) {
    const hit = marked.has(i), x = (i % 25 + 0.5) * step, y = (Math.floor(i / 25) + 0.5) * sy;
    ctx.beginPath();
    ctx.arc(x, y, hit && key === "thousand" ? r * 1.8 : r, 0, 7);
    ctx.fillStyle = hit && key !== "million" ? hot : calm;
    ctx.fill();
    if (hit && key === "million") {
      ctx.beginPath(); ctx.arc(x, y, r * 2, 0, 7); ctx.strokeStyle = hot; ctx.lineWidth = 2.5; ctx.stroke();
    }
  }
  if (out.textContent !== text) out.textContent = text;
}
$$('input[name="share"]').forEach((i) => i.addEventListener("change", crowd));
new ResizeObserver(crowd).observe(dots.parentElement);

$$('input[name="under"]').forEach((i) => i.addEventListener("change", () => {
  $$("#under-out [data-out]").forEach((p) => { p.hidden = p.dataset.out !== i.value; });
}));
