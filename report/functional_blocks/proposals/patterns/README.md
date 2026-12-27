# One board, one square

[Interactive prototype](explorer.html) · [Classification guide](../../../../boards/functional_blocks/PATTERN_GUIDE.md) · [Proposed pattern rules](../../../../boards/functional_blocks/pattern_preview/patterns.yaml)

Open the downloaded HTML locally. Start with **Modules**, open **Power**, then choose **Enlarge Power**. Each child carries its full design ID. Select a component to see its pins, nets and confirmed oom.lt link where one exists. Click a segment inside any ID or use the index below the square. Board and block levels open GitHub navigation. Component parents filter the confirmed parts in these three examples. Exact matches open oom.lt. The segment boundaries come from stored taxonomy paths, including the electronics library’s web.yaml files.

![A controller as six modules, the same board with Power opened, and all components](inside.png)

## How a board qualifies

A board qualifies for a `board_pattern` when its modules satisfy **all** required roles and the required connections exist. Extra modules are allowed. A module may supply more than one role. Keep the full set of matches for search. Choose the most specific supported primary purpose for browsing. Escalate unrelated ties for review.

| Proposed rule | Required evidence | What may vary |
|---|---|---|
| `board_pattern_lighting_addressable_led` | An addressable light, external control reaching it, power and return | Count, output header, ring, shield, bypass, vendor |
| `board_pattern_mcu_breakout_usb_c` | A programmable MCU, programming access, exposed I/O and USB-C data reaching the MCU | Indicator, regulator, test contacts, vendor |

| Example and hosted explorer | How it qualifies | Count | Square |
|---|---|---|---|
| [SparkFun WS2812B](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ws2812_breakout_spark_funws2812b_breakout_current/functional_blocks.html#B3) | JP1 feeds U1 and supplies both rails. B1 covers two requirements. | 4 blocks, 4 parts | [Inside](9cb623-square-3.svg) |
| [Adafruit NeoPixel Ring](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_pixel_ring_adafruit_neo_pixel_ring_12_current/functional_blocks.html#B1) | JP1 feeds LED1, eleven links continue to LED12, JP3 and JP4 supply the rails. Same pattern. | 13 blocks, 24 parts | [Inside](178a0c-square-3.svg) |
| [Adafruit CH552 QT Py](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ch552_qt_py_pcb_adafruit_ch552_qt_py_current/functional_blocks.html#B5) | Programming, USB data and exposed I/O qualify it as an MCU breakout. IC1 drives its pixel internally. No external pixel command path is established. | 15 blocks, 23 parts | [Inside](5fe10d-square-3.svg) |

[Compare all three](compare.png) · [Enlarged power circuit](power-detail.svg) · [Example placements](family.png)

The square shows containment. The colour follows the circuit’s job in this board. The ID preserves the original design taxonomy. For example, D1 has the analog diode ID even though it feeds the regulator. Area is a layout choice. Counts distinguish parts from block instances. One chain has twelve pixels, eight identical bypass instances remain individually selectable. Keep wiring and PCB geometry in the hosted explorer.

## Simplifying navigation

The [path audit](pattern-paths.csv) covers 1,873 catalogue boards. The ten earlier examples are separate. Of 598 existing terminal paths, 595 end in a maker. Removing only those suffixes gives **472 distinct paths**, including parents with direct members. Preserve IDs and original routes. Add vendor, shape, count and compatibility as filters. Keep source attribution in the design taxonomy.

Unify `lighting/addressable`, `lighting/addressable_led` and the addressable shield path after reviewing the evidence. One common definition gives the SparkFun breakout a place alongside the ring. Review conversion, GNSS and programming aliases next. The [pixel review queue](pixel-review.csv) identifies 128 projects by block path. The first pass suggests 33 for lighting review. The other 95 include controller candidates, mixed functions and boards with incidental indicators. These are leads, not approved assignments.

For rollout, keep a shared registry with aliases and requirements, store the reviewed role bindings with each board, then derive the index and diagrams from those bindings. Check all old routes, mixed boards, reused designs and partial records before switching navigation. Include rule and template versions in rebuild decisions.

The current catalogue comparison can select the first block, which is a header on the SparkFun example. Link to the block proving the main function, here B3. Use Pages for web explorers and GitHub navigation for taxonomy. Keep the standalone HTML for offline use. Include shared catalogue web assets in Pages packaging and its workflow triggers before changing hosted loaders.

## Scope and reproduction

This is a local proposal. The two test rules use reviewed example bindings and specific pin checks for three boards. A general extractor for other boards, indirect command paths and competing patterns remains future work. The [catalogue viewer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/) uses these three proposals alongside the saved classifications for other boards.

From the checkout root, use Python with the project dependencies. The optional visual check also uses Playwright and Edge.

```powershell
python -m boards.functional_blocks.pattern_preview.working
python -m unittest boards.functional_blocks.pattern_preview.test_membership
python -m boards.functional_blocks.pattern_preview.verify
```

The generator writes the standalone HTML and audit CSVs. The visual check renders the square views and contact sheets, exercises expansion, selection, keyboard access and offline operation, and checks the visible taxonomy text. The earlier physical illustration is a separate design study.
