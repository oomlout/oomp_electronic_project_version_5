<!-- oomp:reference:start -->
# Mr Roboto

[Definition](../../config/part_details/oomp_project_github_sparkfun_mr_roboto_mr_roboto_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_mr_roboto_mr_roboto_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `aa6fce72320971b52c45c07aa3e4c87456c2000a695765469d05e6848b704aa7`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_controller_lcd_sparkfun` · partial · machine · 114 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm IC1 NCP1402 value against NCP1400 library device before reuse.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mr_roboto_mr_roboto_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP9](oomp_normalized/presentation/functional_blocks.html#B15) | UART serial | Connect serial transmit and receive lines · Exposes DTR, GND, RX-I, TX-O, VCC · connects to U1 ATmega328 / C2 0.1uF |
<!-- catalogue-blocks:end -->
