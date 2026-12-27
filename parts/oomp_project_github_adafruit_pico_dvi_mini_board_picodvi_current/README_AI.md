<!-- oomp:reference:start -->
# picodvi

[Definition](../../config/part_details/oomp_project_github_adafruit_pico_dvi_mini_board_picodvi_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_pico_dvi_mini_board_picodvi_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `2ae82911b8906856e02a70a2adecf8ef99d11b21bc5df7fbb56dbdc1f87d82c8`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_controller_dvi_adafruit` · partial · machine · 159 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

missing pad J1.5 | split or absent net GND at J1.5 | terminal difference GND [('J1', '5')] | J1 pin 5 is grounded in the schematic but has no numbered board pad. Verify the USB footprint.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_pico_dvi_mini_board_picodvi_current/functional_blocks.html
<!-- catalogue-blocks:end -->
