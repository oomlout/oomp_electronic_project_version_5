<!-- oomp:reference:start -->
# Adafruit MAX31850

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_max31850_thermocouple_breakout_board_adafruit_max31850_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_max31850_thermocouple_breakout_board_adafruit_max31850_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `cd1d9fde1da9805bbc65c2fd3c727be0e6268e9f19bfdfc1fa1c813a791dd9a5`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_adafruit` · proposed · machine · 48 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_max31850_thermocouple_breakout_board_adafruit_max31850_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B4) | 1-Wire and address links | Pin 1 carries DATA to U1 DQ. Pins 2–5 expose A3–A0 at SJ4–SJ1 centres. Pins 6–8 carry 3.3V, VIN and GND. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP1.6 | 3.3V | U1.4 (VDD), U2.5 (OUT) | C2 10uF to GND | 17.59 |
| JP1.5 | A0 | SJ1.2, U1.6 (AD0) | — | 23.88 |
| JP1.4 | A1 | SJ2.2, U1.7 (AD1) | — | 18.16 |
| JP1.3 | A2 | SJ3.2, U1.8 (AD2) | — | 15.18 |
| JP1.2 | A3 | SJ4.2, U1.9 (AD3) | — | 11.81 |
| JP1.1 | DATA | SJ1.3, SJ2.3, SJ3.3, SJ4.3, U1.5 (DQ) | — | 36.29 |
<!-- catalogue-blocks:end -->
