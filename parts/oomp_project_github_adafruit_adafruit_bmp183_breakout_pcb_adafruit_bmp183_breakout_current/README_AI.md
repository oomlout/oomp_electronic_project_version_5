<!-- oomp:reference:start -->
# Adafruit BMP183 Breakout

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_bmp183_breakout_pcb_adafruit_bmp183_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_bmp183_breakout_pcb_adafruit_bmp183_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `3259b3a8bdf5cd66286062868d3017b73e0f881a66acfe10ae06a1ca62384be5`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_adafruit` · proposed · machine · 33 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bmp183_breakout_pcb_adafruit_bmp183_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | BMP183 SPI | Pins 4/6/7 reach SCK, SDI and CSB through D2/D3/D1. Pin 5 carries SDO directly. +5V, +3V3 and GND are exposed. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP2.2 | +3V3 | U2.5 (OUT), U3.2 (VDD), U3.3 (VDDIO) | C1 10uF to GND, R1 10K to SCK_3.3V, R4 10K to SDI_3.3V | 41.14 |
| JP2.7 | CS_5V | D1.C | — | 3.47 |
| JP2.4 | SCK_5.0V | D2.C | — | 5.07 |
| JP2.6 | SDI_5.0V | D3.C | — | 3.64 |
| JP2.5 | SDO | U3.4 (SDO) | — | 9.21 |
<!-- catalogue-blocks:end -->
