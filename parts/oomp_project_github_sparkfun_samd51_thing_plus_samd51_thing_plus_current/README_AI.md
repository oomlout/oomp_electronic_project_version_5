<!-- oomp:reference:start -->
# SAMD51 Thing Plus

[Definition](../../config/part_details/oomp_project_github_sparkfun_samd51_thing_plus_samd51_thing_plus_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_samd51_thing_plus_samd51_thing_plus_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `fb3f060f224f7158d710a0b9895b64d94f82f60fa464c5bd165266f3561bc753`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_thing_plus_sparkfun` · proposed · machine · 201 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_samd51_thing_plus_samd51_thing_plus_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B20) | Thing Plus SPI | MISO, MOSI and SCK reach U2 with A0 to A5, D0, D1, D4, reset, 3.3V and ground. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B21) | Thing Plus I/O | SCL and SDA reach J3 with D5, D6, D9 to D13, EN and battery and USB rails on J1. |
<!-- catalogue-blocks:end -->
