<!-- oomp:reference:start -->
# PWM Block

[Definition](../../config/part_details/oomp_project_github_sparkfun_edison_pwm_block_pwm_block_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_edison_pwm_block_pwm_block_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b00683c8d9541279d8ca72aa161c7d63df16bb44149512c91338230ae60787bb`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_i2c_sparkfun` · proposed · machine · 254 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_edison_pwm_block_pwm_block_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP9](oomp_normalized/presentation/functional_blocks.html#B7) | Channel supply | VCC and ground feed the eight output rows. Check D1 and SJ7 before external supply use. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | PWM 0 | Access U1 CH0 with R13 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | PWM 1 | Access U1 CH1 with R12 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B10) | PWM 2 | Access U1 CH2 with R11 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B11) | PWM 3 | Access U1 CH3 with R10 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B12) | PWM 4 | Access U1 CH4 with R9 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B13) | PWM 5 | Access U1 CH5 with R8 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B14) | PWM 6 | Access U1 CH6 with R7 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B15) | PWM 7 | Access U1 CH7 with R6 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [U4](oomp_normalized/presentation/functional_blocks.html#B16) | Edison expansion stack | Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. GP19/20 reach U2. |
<!-- catalogue-blocks:end -->
