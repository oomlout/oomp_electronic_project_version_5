<!-- oomp:reference:start -->
# Qwiic LED Stick

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_qwiic_led_stick_qwiic_led_stick_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_qwiic_led_stick_qwiic_led_stick_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `a7963e1a62fce27bc2036aea57dc9dd46865882f702a0689603c2322d9c256c1`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting_controller_i2c_sparkfun` · proposed · machine · 116 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_led_stick_qwiic_led_stick_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J7](oomp_normalized/presentation/functional_blocks.html#B2) | I2C and supply | SCL/SCK and SDA/COPI share programming pins. J6 adds the return data signal and reset. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B7) | LED data | Connect the LED data path · Exposes CO(10), DO(10), GND, VLED · connects to VLED0 JUMPER-SMT_3_1-NC_TRACE_SILK |
| [J1](oomp_normalized/presentation/functional_blocks.html#B8) | Supply input | Feed the input rail · Exposes GND, VIN |
<!-- catalogue-blocks:end -->
