<!-- oomp:reference:start -->
# MI0283QT_v10

[Definition](../../config/part_details/oomp_project_github_watterott_mi0283_qt_adapter_mi0283_qt_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_watterott_mi0283_qt_adapter_mi0283_qt_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `afb5d9a27dac4fb0a7a32d85899072d7fd21ffa062491ed863d5a910ce04c3fb`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_tft` · proposed · proposal · 160 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Check the LCD interface strap, supply bypass jumper and ADS reference before selecting host voltages.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_watterott_mi0283_qt_adapter_mi0283_qt_current/functional_blocks.html
<!-- catalogue-blocks:end -->
