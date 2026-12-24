# Four pictures for “Being right is not enough”

Four full pages that explain version 2 of Claude’s constitution, each through a different picture, and an overview to pick from. Local draft, no remote. Unofficial: not made, checked or endorsed by Anthropic.

- `index.html` compares the four. `trapeze.html`, `interpreter.html` and `keys.html` are written by `python3 build.py`: edit it, not them.
- `build.py` holds what each picture says. `common.py` holds what is the same in all three: the document’s own cases, doubts and changes, and the page frame. `full.css` and `full.js` are shared too.
- `boat/` is a copy of the published page (`idvorkin-ai-tools/being-right-is-not-enough`) with a bar added to reach the others. Change the original first.
- `python3 tools/check.py` compares every quotation with its section of the constitution, and checks every link.
- Pictures were made with Gemini Nano Banana 3. Fonts are under the SIL Open Font License (`fonts/`).
