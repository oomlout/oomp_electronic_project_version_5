<!-- oomp:reference:start -->
# Adafruit GPS Logger Shield

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_gps_logger_shield_pcb_adafruit_gps_logger_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_gps_logger_shield_pcb_adafruit_gps_logger_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6a6e54febd22ac772c35878c56177529ce6d026e97d0df0fe3d8b3b4d55245ea`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_data_logger_gps_adafruit` · proposed · machine · 158 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_gps_logger_shield_pcb_adafruit_gps_logger_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U3](oomp_normalized/presentation/functional_blocks.html#B9) | Arduino GPS and storage | SW1 routes GPS serial. MISO, MOSI and SCK serve the card alongside SD_CS. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Power and control | Host supply and reset reach the Arduino contacts. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B11) | Digital I/O | Digital row includes the selectable GPS serial contacts on SW1. |
| [U$9](oomp_normalized/presentation/functional_blocks.html#B12) | SPI and control | SCK, MOSI, MISO and SD_CS share the host row. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B13) | Control contacts | SD_CD and SD_CS accompany SW1 taps and 3.3V. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B14) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
<!-- catalogue-blocks:end -->
