<!-- oomp:reference:start -->
# Adafruit MAX31856

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_max31856_pcb_adafruit_max31856_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_max31856_pcb_adafruit_max31856_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `ddf8958deb2c4bc0b214aae909afab11569af4d1ad6e45501121903eee16497f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_spi_adafruit` · proposed · machine · 60 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_max31856_pcb_adafruit_max31856_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Thermocouple SPI and status | SCK, SDI and CS reach U2 via D2, D3 and D1. U2 SDI uses the SDO_3V net. SDO, DRDY and FAULT are direct. VIN, 3.3V and GND are present. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP1.8 | 3.3V | U1.5 (OUT), U2.5 (AVDD), U2.8 (DVDD) | C4 0.1uF to GND, C5 0.1uF to GND, C7 10uF to GND, R3 10K to SDO_3V, R4 10K to SCK_3V, R5 10K to ~{CS_3V} | 55.24 |
| JP1.1 | DRDY | U2.7 (~{DRDY}) | — | 22.68 |
| JP1.6 | SCK | D2.C | — | 10.82 |
| JP1.4 | SDI | D3.C | — | 8.22 |
| JP1.5 | SDO | U2.11 (SDO) | — | 2.90 |
| JP1.3 | ~{CS} | D1.C | — | 7.71 |
| JP1.2 | ~{FAULT} | U2.13 (~{FAULT}) | — | 12.19 |
<!-- catalogue-blocks:end -->
