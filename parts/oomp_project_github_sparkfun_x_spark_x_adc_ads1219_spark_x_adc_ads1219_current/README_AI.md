<!-- oomp:reference:start -->
# SparkFun Qwiic 24 Bit ADC - 4 Channel (ADS1219)

[Definition](../../config/part_details/oomp_project_github_sparkfun_x_spark_x_adc_ads1219_spark_x_adc_ads1219_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_x_spark_x_adc_ads1219_spark_x_adc_ads1219_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `959db3ff6803ecac641a74fbb2e69ef02c72bc0d17463b36cf341b37de14ecbb`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_analog_converter_i2c_sparkfun_x` · proposed · machine · 89 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_x_spark_x_adc_ads1219_spark_x_adc_ads1219_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J6](oomp_normalized/presentation/functional_blocks.html#B2) | I²C access | SCL/SDA reach U1, both Qwiic sockets and address options. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B17) | Control contacts | DRDY and RESET reach U1 with separate pull-ups. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B18) | ADC and reference | AIN0–3 and REFP/N reach U1. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B19) | Analog supply | VDDA and ground reach the analog bypass branch. Check JP1. |
<!-- catalogue-blocks:end -->
