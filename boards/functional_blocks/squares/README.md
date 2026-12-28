# Board squares

[Browse the GitHub tables](../../../docs/functional_blocks/README.md) · [Open the viewer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/) · [Classification rules](../PATTERN_GUIDE.md)

The viewer reuses the per-board scripts from the functional block catalogue. It loads one board on demand. Share a selected design with `?board=5fe10d&block=B6`. The same-design list groups exact design paths, preserving each source placement. A category segment opens GitHub navigation. A matched component segment lists related matches in the catalogue, and its last segment opens oom.lt.

## Local rebuild

Run from the project root with the project Python environment and a local electronics checkout. After changing a reviewed example or its rule, regenerate the three standalone samples first.

```powershell
python -m boards.functional_blocks.pattern_preview.working
python -m unittest boards.functional_blocks.pattern_preview.test_membership
python -m boards.functional_blocks.squares.working
python -m boards.functional_blocks.examples.navigation build
python -m boards.functional_blocks.squares.readmes
python -m boards.functional_blocks.squares.navigation
python -m boards.functional_blocks.squares.check
```

The index reads the saved reconciliation rows, design paths, component IDs and component web manifests. Run after a catalogue refresh. The Markdown generator replaces only the square section on existing board pages. The function index groups all occurrences by their stored taxonomy and includes direct board links. Larger categories split into smaller Markdown tables. Featured paths and category roots include an example square on the existing navigation and part pages.

Three examples have reviewed role bindings in the prototype. The square uses [circuit groups](../circuits/README.md) and [connector classifications](../connectors/README.md). Each group represents a display choice. It makes no new claim of electrical equivalence. Preserve the catalogue status, candidates, layout differences and unresolved findings. Check aliases, primary purpose and relationships before extending qualification rules.

## Preview

Use `tools.package_pages.package` with a fresh output directory. Serve that directory locally and open `functional_blocks/squares/`. Check a single design, a dense board, a pilot, a partial board and a non-electrical example. Confirm the links to schematics return to the same block. The original self-contained project explorers and the three sample squares still work offline. Run `python -m boards.functional_blocks.squares.browser_check <packaged-directory>` with Playwright and Edge for the browser checks.
