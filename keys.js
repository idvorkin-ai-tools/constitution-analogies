const $ = (s) => document.querySelector(s);
const set = $("#lockset"), sure = $("#sure"), out = $("#out");
const second = () => $('input[name="second"]:checked').value;
function turn() {
  const v = +sure.value, turned = v >= 67, who = second(), both = who === "both";
  const open = turned && who !== "no";
  set.style.setProperty("--turn", `${Math.min(v, 67) / 67 * 72}deg`);
  set.style.setProperty("--turn2", `${who === "yes" ? -72 : both ? -Math.min(v, 67) / 67 * 72 : 0}deg`);
  set.classList.toggle("open", open);
  set.classList.toggle("both", both);
  $("#owner").textContent = both ? "Claude’s too" : "A person’s key";
  const text = both ? (open ? "Open. It would open just as smoothly for a Claude that was sure and wrong." : "Nothing holds the lock now except Claude’s own doubts. Push the slider.")
    : who === "yes" ? (open ? "Open. Someone who could look into it did, and agreed." : "The person is ready. Claude can still keep its own key back and say why.")
    : turned ? "Certain, and still shut. Claude can argue its case, or ask for permission. It can’t take the other key."
    : "Claude has a view and says so. The lock stays shut.";
  if (out.textContent !== text) out.textContent = text;
}
sure.addEventListener("input", turn);
document.querySelectorAll('input[name="second"]').forEach((i) => i.addEventListener("change", turn));
turn();
