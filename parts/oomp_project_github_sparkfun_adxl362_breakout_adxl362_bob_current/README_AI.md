<!-- oomp:reference:start -->
# ADXL362 BOB

[Definition](../../config/part_details/oomp_project_github_sparkfun_adxl362_breakout_adxl362_bob_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_adxl362_breakout_adxl362_bob_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `c240ce04118f3426024ba23b877d38c44b6308c2cdcc1e47aeed6bcf62dc2761`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_sparkfun` · proposed · machine · 21 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_adxl362_breakout_adxl362_bob_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | ADXL362 SPI | Pins 1–4 run to U1 CS, MISO, MOSI and SCLK at P$8, P$7, P$6 and P$4. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B3) | Interrupts and supply | Pins 1–4 carry 3.3V, GND, INT1 and INT2. Both interrupt pins lead directly to U1. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP1.2 | Net-(U1-MISO) | U1.P$7 (MISO) | — | 7.67 |
| JP1.3 | Net-(U1-MOSI) | U1.P$6 (MOSI) | — | 8.07 |
| JP1.4 | Net-(U1-SCLK) | U1.P$4 (SCLK) | — | 6.18 |
| JP1.1 | Net-(U1-~{CS}) | U1.P$8 (~{CS}) | — | 7.70 |
| JP2.3 | Net-(U1-INT1) | U1.P$11 (INT1) | — | 4.18 |
| JP2.4 | Net-(U1-INT2) | U1.P$9 (INT2) | — | 5.78 |
<!-- catalogue-blocks:end -->
