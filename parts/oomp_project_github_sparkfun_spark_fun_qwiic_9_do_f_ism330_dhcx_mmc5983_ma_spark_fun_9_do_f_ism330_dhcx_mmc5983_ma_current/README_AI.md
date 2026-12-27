<!-- oomp:reference:start -->
# Spark Fun 9 Do F ISM330 DHCX MMC5983 MA

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_ism330_dhcx_mmc5983_ma_spark_fun_9_do_f_ism330_dhcx_mmc5983_ma_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_ism330_dhcx_mmc5983_ma_spark_fun_9_do_f_ism330_dhcx_mmc5983_ma_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `7df774f6e966868fce293bc936d2b9b26f5a1e5aaf41b55a2ec22efe44a48f4e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_i2c_spi_sparkfun` · proposed · machine · 86 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_ism330_dhcx_mmc5983_ma_spark_fun_9_do_f_ism330_dhcx_mmc5983_ma_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B3) | Motion bus | Clock, SDA/PICO and POCI/SA0 share the serial interface. The select here is for U1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B13) | Auxiliary port | ISM interrupts, MAG_INT and MAG_CS share the row with SCX and SDX. |
<!-- catalogue-blocks:end -->
