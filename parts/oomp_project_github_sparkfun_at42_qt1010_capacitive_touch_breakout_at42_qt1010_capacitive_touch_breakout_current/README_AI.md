<!-- oomp:reference:start -->
# AT42 QT1010 Capacitive Touch Breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_at42_qt1010_capacitive_touch_breakout_at42_qt1010_capacitive_touch_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_at42_qt1010_capacitive_touch_breakout_at42_qt1010_capacitive_touch_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `2f5859c72afe5dcb17386fbae4cc6d893f8fcee04f0d1b5ab890eb5bce52f19e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_input_touch_sparkfun` · proposed · machine · 38 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_at42_qt1010_capacitive_touch_breakout_at42_qt1010_capacitive_touch_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B6) | Sensor plate | PAD reaches SNSK via R1 and shares the JP9 land. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B7) | Touch output | OUT comes from U1. LED controls Q1 via R2. JP7 may link them. Header pin order differs. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B8) | Touch output | OUT comes from U1. LED controls Q1 via R2. JP7 may link them. Header pin order differs. |
<!-- catalogue-blocks:end -->
