# Four pictures for “Being right is not enough”

Four full pages that explain version 2 of Claude’s constitution, each through a different picture, and an overview that compares them. Live: https://idvorkin-ai-tools.github.io/constitution-analogies/ . Unofficial: not made, checked or endorsed by Anthropic.

- `index.html` compares the four. `trapeze.html`, `interpreter.html` and `keys.html` are written by `python3 build.py`: edit it, not them.
- `build.py` holds what each picture says. `common.py` holds what is the same in all three: the document’s own cases, doubts and changes, and the page frame. `full.css` and `full.js` are shared too.
- The boat is its own site: https://idvorkin-ai-tools.github.io/being-right-is-not-enough/ (repo `idvorkin-ai-tools/being-right-is-not-enough`).
- `main` holds everything; `gh-pages` is what is served, without the scripts: `tools/publish.sh`. `visuals/share-*.jpg` are the pictures shown when a page is shared.
- `python3 tools/check.py` compares every quotation with its section of the constitution, and checks every link.
- Pictures were made with Gemini Nano Banana 3. Fonts are under the SIL Open Font License (`fonts/`).
