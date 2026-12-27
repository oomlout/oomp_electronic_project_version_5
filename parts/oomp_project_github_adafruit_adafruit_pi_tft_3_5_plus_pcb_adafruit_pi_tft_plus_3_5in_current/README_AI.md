<!-- oomp:reference:start -->
# Adafruit Pi TFT Plus 3.5in

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_pi_tft_3_5_plus_pcb_adafruit_pi_tft_plus_3_5in_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_pi_tft_3_5_plus_pcb_adafruit_pi_tft_plus_3_5in_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `711c0315d667c20919ff35e6415b20e18d64ab7a0088f4bed51cca783b2c16be`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_spi_adafruit` · partial · machine · 204 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm the SOT23 reset part. IC5 value AXP803 differs from AXP083-SAG.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_tft_3_5_plus_pcb_adafruit_pi_tft_plus_3_5in_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B11) | Pi extension | SCLK, MOSI and MISO share the display and touch bus. TXD, RXD, SCL and SDA only pass through to RPI1. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B12) | Pi display host | TFT_CS and RT_CS separate display and touch. EECLK/EEDATA reach U1. UART and main I²C pass to JP1. |
<!-- catalogue-blocks:end -->
