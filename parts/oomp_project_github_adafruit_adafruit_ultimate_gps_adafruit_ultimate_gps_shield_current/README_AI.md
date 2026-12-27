<!-- oomp:reference:start -->
# Adafruit Ultimate GPS Shield

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `24e6c97d7e6dccdc9b906fb9a06fbbc33505d54ea5152018df9b81a60c82698d`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_shield_gnss_adafruit` · proposed · machine · 173 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B14) | Arduino power | Parallels the Arduino supplies and reset. Pin 1 goes to RESERVED. |
| [U$9](oomp_normalized/presentation/functional_blocks.html#B15) | Digital and bus | SCL and SDA parallel M1. D11 to D13 differ from the ICSP nets. SD_CS reaches the card path. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B16) | Timing and SD | 1PPS from U1 shares this row with D7, D8, SD_CD and SD_CS. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B17) | Analog fanout | A0 to A5 are host extensions. A4/SDA and A5/SCL labels alone do not join dedicated SDA and SCL. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B18) | Digital fanout | D0 to D7 reach the Arduino header. Check serial selection. |
| [M1](oomp_normalized/presentation/functional_blocks.html#B19) | Arduino host | SPI at ICSP is separate from D11 to D13. Check SD links. Dedicated SDA and SCL differ from A4 and A5 nets. |
<!-- catalogue-blocks:end -->
