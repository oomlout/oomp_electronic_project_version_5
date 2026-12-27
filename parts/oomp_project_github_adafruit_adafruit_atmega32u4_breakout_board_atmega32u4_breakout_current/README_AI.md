<!-- oomp:reference:start -->
# ATmega32u4 Breakout

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_atmega32u4_breakout_board_atmega32u4_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_atmega32u4_breakout_board_atmega32u4_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `eedd6353d1af26e6059645cfff7bd349ef63d7cd858c36b282eadb0f71aed472`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_usb_adafruit` · partial · machine · 125 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_atmega32u4_breakout_board_atmega32u4_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B12) | Port and SPI | IC1 shares MISO, MOSI and SCK with ISP6. PB0, PD0 to PD7 and PE6 are exposed. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B13) | Port and reference | AREF and PF inputs reach IC1 alongside PB4 to PB7, PC6, PC7 and +5V. |
| [ISP6](oomp_normalized/presentation/functional_blocks.html#B14) | AVR programming | MISO, MOSI, SCK and RST reach IC1 with VCC and ground. |
<!-- catalogue-blocks:end -->
