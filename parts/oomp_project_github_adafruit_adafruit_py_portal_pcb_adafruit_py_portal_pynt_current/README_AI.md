<!-- oomp:reference:start -->
# Adafruit Py Portal Pynt

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_pynt_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_pynt_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `69a00ed9ca6bb65b40bd8c67b48fd068e815e3fedd330a8011ed22b2129ff945`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_controller_adafruit` · partial · machine · 364 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm U4 ALS-PT21 versus PT26-21C footprint.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_pynt_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [X3](oomp_normalized/presentation/functional_blocks.html#B31) | SWD debug | SWDIO and SWCLK reach the controller. Check reset and target supply before attaching a probe. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B38)

Input side · U$2.49

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
