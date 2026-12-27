<!-- oomp:reference:start -->
# Adafruit RGB Matrix Feather Wing n RF52

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_rgb_matrix_feather_wing_pcb_adafruit_rgb_matrix_feather_wing_n_rf52_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_rgb_matrix_feather_wing_pcb_adafruit_rgb_matrix_feather_wing_n_rf52_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `8aa7d35bbfc360391e0a7e5a81be61320c922752057b00898194fe9b5297b05f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_breakout_parallel_adafruit` · proposed · machine · 113 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_rgb_matrix_feather_wing_pcb_adafruit_rgb_matrix_feather_wing_n_rf52_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Matrix host row | ADDR_A to D, R1, B2 and CLK share MS1. SCL and SDA pass through. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B3) | Matrix host row | R2, B1, G2 and G1 plus LAT and OE reach JP15. SPI passes through. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B4) | Matrix row 1 | OE, CLK, A and C addresses and red and blue data share JP15. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B5) | Matrix row 2 | Green data, LAT, B and D addresses, ground and separate E contacts share JP15. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B6) | Matrix output | JP2 and JP3 repeat RGB data, CLK, OE, LAT, addresses and separate E contacts. |
| [MS1](oomp_normalized/presentation/functional_blocks.html#B7) | Feather host | RGB and address lines run to JP15. RX and TX carry LAT and OE. SPI and I²C pass through. |
<!-- catalogue-blocks:end -->
