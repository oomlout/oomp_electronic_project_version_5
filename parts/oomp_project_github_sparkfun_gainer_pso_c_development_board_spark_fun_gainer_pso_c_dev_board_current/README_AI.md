<!-- oomp:reference:start -->
# Spark Fun Gainer PSo C Dev Board

[Definition](../../config/part_details/oomp_project_github_sparkfun_gainer_pso_c_development_board_spark_fun_gainer_pso_c_dev_board_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_gainer_pso_c_development_board_spark_fun_gainer_pso_c_dev_board_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `ceb98e12c19b5d97e150c72e74345c6bfb263448c529454fa83fc52bcd61eaa6`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_psoc_sparkfun` · proposed · machine · 116 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_gainer_pso_c_development_board_spark_fun_gainer_pso_c_dev_board_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B9) | Analog signals | Measure or supply an analog signal · Exposes AIN1, AIN2, AIN3, AIN4 · connects to U1 CY8C29466-24SOIC |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B10) | Analog signals | Measure or supply an analog signal · Exposes AOUT1, AOUT2, AOUT3, AOUT4 · connects to U1 CY8C29466-24SOIC |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B11) | Digital inputs | DIN1 through DIN4 reach four independent PSoC pins. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B12) | Digital outputs | DOUT1 through DOUT4 reach four independent PSoC pins. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B13) | I2C and reset | I2CSCL and I2CSDA accompany XRES, 5V and ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B14) | Ground access | Connect the common return · Exposes GND |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B15) | Power rails | Exposes 3.3V, 5V, GND |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B16) | Power rails | Exposes 3.3V, 5V, GND |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B17) | UART serial | Connect serial transmit and receive lines · Exposes RX, TX · connects to U1 CY8C29466-24SOIC |
<!-- catalogue-blocks:end -->
