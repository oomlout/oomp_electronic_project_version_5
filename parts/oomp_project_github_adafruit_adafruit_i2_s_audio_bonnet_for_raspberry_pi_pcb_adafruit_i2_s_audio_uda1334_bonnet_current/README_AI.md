<!-- oomp:reference:start -->
# Adafruit I2 S Audio UDA1334 Bonnet

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_i2_s_audio_bonnet_for_raspberry_pi_pcb_adafruit_i2_s_audio_uda1334_bonnet_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_i2_s_audio_bonnet_for_raspberry_pi_pcb_adafruit_i2_s_audio_uda1334_bonnet_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `9737f57b2778ffabfffbe44ca5b2388e95b898da31d8d34bf8a0bb90570975fb`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_dac_adafruit` · proposed · machine · 188 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_i2_s_audio_bonnet_for_raspberry_pi_pcb_adafruit_i2_s_audio_uda1334_bonnet_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B8) | GPIO and clocks | SCL/SDA, SPI and RXD/TXD fan out from Pi. BITCLK and LRCLK reach U1. DATAIN is on JP5. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B9) | GND taps | All assigned contacts share GND. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B10) | VDD taps | All assigned contacts share VDD. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B11) | Audio data | Pin 2 reaches U1 DATAIN. Pin 1 shares GPIO20. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B12) | 5.0V taps | All assigned contacts share 5.0V. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B13) | Pi interface | BITCLK, LRCLK and DATAIN reach U1. SPI, I²C and UART also pass to JP4. |
<!-- catalogue-blocks:end -->
