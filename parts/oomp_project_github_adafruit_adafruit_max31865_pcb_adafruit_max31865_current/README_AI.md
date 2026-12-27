<!-- oomp:reference:start -->
# Adafruit MAX31865

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_max31865_pcb_adafruit_max31865_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_max31865_pcb_adafruit_max31865_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `3a958957a0cd905dd15a37e9e8b78a83e0d34023a77fbb23ea50107b060ae0ac`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_spi_adafruit` · proposed · machine · 71 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_max31865_pcb_adafruit_max31865_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | RTD SPI and data ready | SDI_5V, SCLK_5V and CS_5V reach U1 via D1, D2 and D3. SDO and DRDY connect directly. VIN, VDD and GND are present. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP1.7 | CS_5V | D3.C | — | 3.55 |
| JP1.8 | DRDY | U1.18 (DRDY) | — | 19.36 |
| JP1.4 | SCLK_5V | D2.C | — | 3.43 |
| JP1.6 | SDI_5V | D1.C | — | 2.67 |
| JP1.5 | SDO | U1.14 (SDO) | — | 18.82 |
| JP1.3 | VDD | FB1.2 (P$2), U1.19 (DVDD), U3.5 (OUT) | C1 0.1uF to GND, C5 10uF to GND, R6 10K to Net-(U1-SDI), R7 10K to Net-(U1-CS), R8 10K to Net-(U1-SCLK) | 43.08 |
<!-- catalogue-blocks:end -->
