<!-- oomp:reference:start -->
# Arduino Fio

[Definition](../../config/part_details/oomp_project_github_sparkfun_arduino_fio_arduino_fio_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_arduino_fio_arduino_fio_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `a523f6d0c6ecd8dbe32e7395c4fc6a41e7a729896a8885cafb1297f0e5647978`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_xbee_sparkfun` · proposed · machine · 160 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_arduino_fio_arduino_fio_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B15) | Battery access | Access the battery connections · Exposes GND, VBATT |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B16) | XBee flow control | CTS connects to the radio flow-control pin. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B17) | XBee sleep request | SLEEP_RQ reaches the radio sleep control. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B18) | USB input rail | USB_VIN and ground expose the charger input at X1. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B19) | Power switch contacts | The two contacts span S2 between the fused battery and regulator input. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B20) | SPI access | Access the synchronous serial bus · Exposes D2, D3, D4, D5, D6, D7, D8 and more · connects to U3 ATMEGA328 / JP4 AVR_SPI |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B21) | UART serial | Connect serial transmit and receive lines · Exposes A0, A1, A2, A3, A4, A5, A6 and more · connects to U3 ATMEGA328 / C3 0.1uF |
<!-- catalogue-blocks:end -->
