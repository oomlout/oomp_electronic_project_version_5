<!-- oomp:reference:start -->
# KitTen

[Definition](../../config/part_details/oomp_project_github_freetronics_kit_ten_kit_ten_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_freetronics_kit_ten_kit_ten_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `f5d9c36fcae5bca878cbd58224f755a31b7a9a2251828c797f6d146c9ab77dcc`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_avr` · proposed · proposal · 129 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Check JP1 before applying separate USB and barrel supplies. The pinned Eagle board and schematic place IC1.19 on D13_SCK. The converter checks the full netlist and restores a misplaced clock label in the converted copy if needed.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_freetronics_kit_ten_kit_ten_current/functional_blocks.html
<!-- catalogue-blocks:end -->
