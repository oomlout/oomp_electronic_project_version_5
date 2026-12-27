<!-- oomp:reference:start -->
# Qwiic HUD

[Definition](../../config/part_details/oomp_project_github_sparkfun_qwiic_transparent_oled_hud_qwiic_hud_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_qwiic_transparent_oled_hud_qwiic_hud_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e8c23a313745a1fb74793865dc019eaac34230b95e25f472083a2da407629fd5`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_breakout_i2c_sparkfun` · proposed · machine · 69 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_transparent_oled_hud_qwiic_hud_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B3) | HUD I²C | SCL and SDA reach J4 and both Qwiic ports. JP1 controls the pull-up paths. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B10) | HUD reset | RST reaches J4 and the R1 and C1 reset network. |
<!-- catalogue-blocks:end -->
