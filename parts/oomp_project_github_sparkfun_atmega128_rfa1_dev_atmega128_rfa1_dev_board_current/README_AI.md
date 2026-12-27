<!-- oomp:reference:start -->
# ATmega128 RFA1 Dev Board

[Definition](../../config/part_details/oomp_project_github_sparkfun_atmega128_rfa1_dev_atmega128_rfa1_dev_board_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_atmega128_rfa1_dev_atmega128_rfa1_dev_board_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4da8cef18b0ec87d3416fda60d2e86356c1ae4b51ec6571a2e81304a7148171b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_arduino_sparkfun` · proposed · machine · 206 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_atmega128_rfa1_dev_atmega128_rfa1_dev_board_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B19) | Arduino shield | RX0 and TX0, SPI with SSN, SCL and SDA, A0 to A5 and port B and E signals reach U1. IOREF is open. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B20) | FTDI serial | RX0 and TX0 reach U1 and J2. C15 couples DTR to RESET. 3.3V and ground are present. CTS is open. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B21) | AVR programming | MISO, MOSI, SCK and RESET reach U1 with 3.3V and ground. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B22) | Extra analog | A6 and A7 extend the analog inputs on J2. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B23) | Clock and test | CLKI and TST also reach ground links SJ1 and SJ2. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B24) | Power input | Ground and the input to S2 share J3, JP6 and JP8. S2 can switch this feed onto VCC. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B25) | Port G | PG0, PG1, PG2 and PG5 connect to U1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B26) | Second serial | RX1 and TX1 reach U1 alongside PD4 to PD7. |
<!-- catalogue-blocks:end -->
