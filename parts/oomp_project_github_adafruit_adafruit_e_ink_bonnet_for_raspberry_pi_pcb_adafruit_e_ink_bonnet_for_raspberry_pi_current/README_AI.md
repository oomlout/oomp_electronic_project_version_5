<!-- oomp:reference:start -->
# Adafruit E Ink Bonnet for Raspberry Pi

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_e_ink_bonnet_for_raspberry_pi_pcb_adafruit_e_ink_bonnet_for_raspberry_pi_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_e_ink_bonnet_for_raspberry_pi_pcb_adafruit_e_ink_bonnet_for_raspberry_pi_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `2da10acfbbf25111001a71fba4f46ec6cfeb19d033ddfc35f2d5be84d92489da`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_shield_spi_adafruit` · proposed · machine · 239 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_e_ink_bonnet_for_raspberry_pi_pcb_adafruit_e_ink_bonnet_for_raspberry_pi_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B4) | Pi expansion | EPD controls and SPI share this row with BCLK/LRCLK/DIN, SCL/SDA, RXD/TXD and GPIO. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Power rails | Shared contacts on +5V. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | Power rails | Shared contacts on 3.3V. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B12) | Ground access | Shared contacts on GND. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B13) | Pi e-paper and audio I/O | EPD_CS, EPD_DC, EPD_RST and EPD_BUSY accompany SPI and the BCLK, LRCLK and DIN audio path. |
<!-- catalogue-blocks:end -->
