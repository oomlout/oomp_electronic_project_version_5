<!-- oomp:reference:start -->
# Arduino Fio

[Definition](../../config/part_details/oomp_project_github_sparkfun_fio_v3_arduino_fio_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_fio_v3_arduino_fio_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `569746ba8afb5fb96347cd1660883b2b71c1e3f38e54482f9318dac8a2fd9f6e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_sparkfun` · proposed · machine · 200 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_fio_v3_arduino_fio_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP6](oomp_normalized/presentation/functional_blocks.html#B25) | External charge | USB_VCC reaches charger U1 and X2, plus ground. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B26) | External power | VBATT and ground shared with JP3 and U1. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B27) | External switch | Connects across S2 from the F1 side of VBATT to RAW. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B28) | XBee CTS | Single contact for U4 CTS. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B29) | Sleep request | Single contact for U4 SLEEP_RQ. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B30) | Digital row | U5 D2-11, D17 and SCK with 3.3V and ground. SCK joins JP4. Remaining SPI lines reach JP2. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B31) | Analog and serial | Access A0-5, AREF, RXI/TXO, reset and MISO/MOSI at U5. SCK is on JP1. Also 3.3V and ground. |
| [U4](oomp_normalized/presentation/functional_blocks.html#B33) | XBee socket | U5 TXO feeds DIN via R8 and DOUT reaches RXI. CTS and SLEEP_RQ reach JP8/9. SJ1 links DIO3 and DTR. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B35) | AVR programming | MISO, MOSI and SCK plus reset, 3.3V and ground reach ATmega32U4 U5 for in-system programming. |
<!-- catalogue-blocks:end -->
