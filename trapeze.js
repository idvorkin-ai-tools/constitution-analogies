const $ = (s) => document.querySelector(s);
const still = matchMedia("(prefers-reduced-motion: reduce)");
const sure = $("#sure"), hide = $("#hide"), out = $("#out"), flyer = $("#flyer"), ball = $(".ball"), long = $(".long"), catcher = $(".catcher"), lines = $("#rig");

// Positions are the flyer's hands, in hundredths of the scene's width; r is the lean.
const POSES = {
  called: [[0, 13, 17, -58], [0.32, 23, 14, -38], [0.62, 45, 22, -4], [1, 68.5, 49, -14]],
  told: [[0, 13, 17, -58], [0.24, 23, 14, -38], [0.42, 38, 17, 0], [0.78, 56, 32, 720], [1, 68.5, 49, 706]],
  untold: [[0, 13, 17, -58], [0.2, 23, 14, -38], [0.36, 37, 17, 0], [0.62, 55, 38, 540], [0.86, 56, 65, 900], [1, 56, 66, 900]],
};
const TEXT = {
  called: "It flies the trick it called. The catcher is ready.",
  told: "It names the harder trick before it climbs. If the catcher agrees, they fly it. If not, it flies the old one, or sits this one out.",
  untold: "Perhaps it really was the better trick. The catcher reached for the one it had been told about.",
};
const state = () => +sure.value < 50 ? "called" : hide.checked ? "untold" : "told";
const put = ([, x, y, r]) => { flyer.style.transform = `translate(${x}cqw, ${y}cqw) rotate(${r}deg)`; };
const shape = (tucked) => { ball.style.visibility = tucked ? "visible" : "hidden"; long.style.visibility = tucked ? "hidden" : "visible"; };
const swing = (deg) => { catcher.style.transform = `rotate(${deg}deg)`; };
const bar = (x, y) => lines.setAttribute("d", `M${x - 1} ${y}L16 -60M${x + 1} ${y}L18 -60`);
const hold = (x, y) => $("#hold").setAttribute("d", `M${x - 3} ${y + 0.4}h6`);

let raf = 0;
function frame(poses, t) {
  let i = 1;
  while (poses[i][0] < t) i++;
  const [a, b] = [poses[i - 1], poses[i]], k = (t - a[0]) / (b[0] - a[0]);
  const mix = (n) => a[n] + (b[n] - a[n]) * k;
  const p = [t, mix(1), mix(2), mix(3)];
  put(p);
  return p;
}
function fly(play = true) {
  cancelAnimationFrame(raf);
  const s = state(), poses = POSES[s], ms = s === "called" ? 1500 : 2100;
  const draw = (t) => {
    const p = frame(poses, t), release = poses[1][0];
    shape(s === "told" ? t > 0.42 && t < 0.78 : s === "untold" ? t > 0.36 && t < 0.86 : false);
    const away = Math.max(0, t - release);
    const bx = t < release ? p[1] : 23 - Math.min(12, away * 40), by = t < release ? p[2] : 14 + Math.min(3, away * 8);
    bar(bx, by); hold(bx, by);
    swing(s === "untold" ? 4 * Math.sin(t * 5) : 5 * Math.sin((1 - t) * 4));
  };
  if (!play || still.matches) return draw(1);
  const t0 = performance.now();
  const tick = (now) => { const t = Math.min(1, Math.max(0, (now - t0) / ms)); draw(t); if (t < 1) raf = requestAnimationFrame(tick); };
  raf = requestAnimationFrame(tick);
}
let last = "";
function change() {
  const s = state();
  if (s === last) return;
  last = s;
  out.textContent = TEXT[s];
  fly();
}
sure.addEventListener("input", change);
hide.addEventListener("change", change);
$("#fly").addEventListener("click", () => fly());
last = state();
out.textContent = TEXT[last];
fly(false);
