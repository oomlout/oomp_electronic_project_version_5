<!-- oomp:reference:start -->
# arduino block

[Definition](../../config/part_details/oomp_project_github_sparkfun_edison_arduino_block_arduino_block_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_edison_arduino_block_arduino_block_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b1cc4cc93151002a9ead6b4cb4e7639c9eaaddbb6635efa7040eaadb455541ec`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_sparkfun` · proposed · machine · 259 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_edison_arduino_block_arduino_block_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | FTDI programming | Serial TX and RX cross to U4. DTR reaches RESET via C2. VCC and ground included. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B11) | ADC pair | U4 analog channels A4 and A5 connect here. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B12) | ADC pair | U4 analog channels A6 and A7 connect here. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B13) | Analog and SPI | U4 A0-3, D10 and MISO/MOSI/SCK accompany reset, VIN, VCC and ground. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B14) | Serial and GPIO | U4 D2-9 and ARD_RX/TX with reset and ground. U5 shares the UART. |
| [U3](oomp_normalized/presentation/functional_blocks.html#B15) | Edison expansion stack | Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. UART and reset options reach U5. |
<!-- catalogue-blocks:end -->
