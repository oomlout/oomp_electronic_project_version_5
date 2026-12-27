<!-- oomp:reference:start -->
# Machine Learning MM Carrier

[Definition](../../config/part_details/oomp_project_github_sparkfun_micro_mod_machine_learning_carrier_machine_learning_mm_carrier_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_micro_mod_machine_learning_carrier_machine_learning_mm_carrier_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `1c42946a71789f411327a1beacc50ca4258c90362e00b30e277dbbbba0af11bc`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_carrier_micromod_sparkfun` · proposed · machine · 279 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_machine_learning_carrier_machine_learning_mm_carrier_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J14](oomp_normalized/presentation/functional_blocks.html#B2) | I2C and power | 3.3V to MEAS0. GND to U3. I2C_SCL to U4. I2C_SDA to U4. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B26) | Reset | ~{RESET} to J2. |
| [J10](oomp_normalized/presentation/functional_blocks.html#B27) | Ground access | GND to U3. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B28) | Analog and I/O | A0, A1 and PWM0 join D0/HEADER_CS, D1/CAMERA_TRIG and PWM1/CAM_VDD. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B29) | SPI expansion | SPI_CIPO, SPI_COPI and SPI_SCK also reach J11. HEADER_CS selects the external target. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B30) | Serial access | GND to U3. RX1 to J4. TX1 to J4. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B31) | SWD debug | SWDCK and SWDIO reach the MicroMod processor with reset, 3.3V and ground. |
<!-- catalogue-blocks:end -->
