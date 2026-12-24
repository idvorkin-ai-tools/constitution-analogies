const status = document.querySelector("#status");
let timer = 0;
async function copy(text) {
  try { await navigator.clipboard.writeText(text); return true; } catch { /* no permission or plain http */ }
  const box = Object.assign(document.createElement("textarea"), { value: text });
  document.body.append(box);
  box.select();
  const ok = document.execCommand("copy");
  box.remove();
  return ok;
}
document.querySelectorAll("[data-pick]").forEach((b) => b.addEventListener("click", async () => {
  const text = `Pick: ${b.dataset.pick}`, ok = await copy(text);
  b.focus();
  status.textContent = ok ? `Copied “${text}”` : `Couldn’t copy. Type “${text}”.`;
  clearTimeout(timer);
  timer = setTimeout(() => { status.textContent = ""; }, 4000);
}));
