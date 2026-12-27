<!-- oomp:reference:start -->
# Adafruit Pro Trinket 3v3

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_pro_trinket_pcbs_adafruit_pro_trinket_3v3_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_pro_trinket_pcbs_adafruit_pro_trinket_3v3_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4c6ca1fa7effea3a05905d2705c3412c3ae3a393f888a2818f1eab1a1f1412c2`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_avr_adafruit` · proposed · machine · 118 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pro_trinket_pcbs_adafruit_pro_trinket_3v3_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | Analog channels A6 and A7 | Connect analog inputs to the two extra ADC channels on the ATmega328P. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B12) | UART serial | Connect serial transmit and receive lines · Exposes +3V3, D3, D4, D5, D6, D8, GND and more · connects to IC1 ATmega328P / Q1 reset |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B13) | Digital I/O | Connect external digital inputs or outputs · Exposes A0, A1, A2, A3, A4, A5, AREF and more · connects to IC1 ATmega328P |
| [FTDI0](oomp_normalized/presentation/functional_blocks.html#B14) | UART serial | Connect serial transmit and receive lines · Exposes DTR/RTS, GND, RXD, TXD, VBUS · connects to IC1 ATmega328P / C3 0.1uF |
<!-- catalogue-blocks:end -->
