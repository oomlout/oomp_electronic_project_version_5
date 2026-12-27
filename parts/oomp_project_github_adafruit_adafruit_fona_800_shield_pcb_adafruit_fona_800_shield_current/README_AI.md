<!-- oomp:reference:start -->
# Adafruit FONA 800 Shield

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_fona_800_shield_pcb_adafruit_fona_800_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_fona_800_shield_pcb_adafruit_fona_800_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `12381ab06fb9892ef8faa1aadc5325a13741ebf97549f3c1c22f81a685ddbe9c`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_shield_cellular_adafruit` · partial · machine · 330 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm IC1 VHCT versus ABT logic family. Verify SIM800H/L module choice.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_fona_800_shield_pcb_adafruit_fona_800_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B36) | Buzzer | BUZZ- to D3. VBAT to U1. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B37) | GPIO access | D8 to D13 and adjacent host contacts extend M1. Check labels and ground. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B38) | Speaker pair | SPEAKER2+ to U1. SPEAKER2- to U1. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B39) | Battery leads | GND to IC1. VBAT to U1. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B40) | Analog fanout | Analog contacts parallel M1. A4/SDA and A5/SCL are host labels only. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B41) | Modem serial | RXD_5V and TXD_5V join RTS, RI, reset, power and network status. Verify translation before use. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B42) | GPIO access | D2 through D5 share the routing options. Check enabled links before use. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B43) | Arduino power | Supplies and reset reach M1. Contact 8 shares the reserved pad. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B44) | Microphone pair | MIC2+ to U1. MIC2- to U1. |
| [PWM0](oomp_normalized/presentation/functional_blocks.html#B45) | PWM contact | PWM to U1. |
| [M1](oomp_normalized/presentation/functional_blocks.html#B46) | Arduino host | D2 to D5 serve configurable modem paths. A4/SDA and A5/SCL are extensions only. Verify links to JP10. |
<!-- catalogue-blocks:end -->
