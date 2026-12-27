<!-- oomp:reference:start -->
# Adafruit RGB Matrix Shield

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_rgb_matrix_shield_pcb_adafruit_rgb_matrix_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_rgb_matrix_shield_pcb_adafruit_rgb_matrix_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `8c591e188b2097011aa360df1b14a89c5434e83fdc2b0762d761c4709678b377`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_breakout_parallel_adafruit` · proposed · machine · 134 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_rgb_matrix_shield_pcb_adafruit_rgb_matrix_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP6](oomp_normalized/presentation/functional_blocks.html#B14) | Clock and latch | D8 to D10 can feed CLK, OE and LAT. SCL and SDA pass to the host. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B15) | Matrix row 1 | OE, CLK, A and C addresses and red and blue data share JP15. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B16) | Matrix row 2 | Green data, LAT, B and D addresses, ground and separate E contacts share JP15. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B17) | Row address | A0 to A3 can reach ADDR_A through D via jumpers. A4 and A5 pass to U$41. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B18) | Pixel data | D2 to D7 can route to both RGB groups through jumpers. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B19) | Shield power | Reset reaches S4 and +5V reaches MATRIX_PWR0. Pin 8 shares RESERVED. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B20) | Matrix output | JP2 and JP3 repeat RGB data, CLK, OE, LAT, addresses and separate E contacts. |
| [U$41](oomp_normalized/presentation/functional_blocks.html#B21) | Matrix host | D2 through D10 and A0 to A3 reach selectable matrix links. SDA and SCL also appear on JP6. |
<!-- catalogue-blocks:end -->
