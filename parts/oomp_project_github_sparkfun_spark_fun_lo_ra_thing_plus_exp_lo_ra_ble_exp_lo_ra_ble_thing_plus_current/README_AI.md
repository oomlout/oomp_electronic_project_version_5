<!-- oomp:reference:start -->
# exp Lo Ra BLE Thing Plus

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_lo_ra_thing_plus_exp_lo_ra_ble_exp_lo_ra_ble_thing_plus_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_lo_ra_thing_plus_exp_lo_ra_ble_exp_lo_ra_ble_thing_plus_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `c1a56ec2bb0fadb9794074a204860c5d2ee76722bf35f69babde4a0e41bfd20d`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_sparkfun` · proposed · machine · 262 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_lo_ra_thing_plus_exp_lo_ra_ble_exp_lo_ra_ble_thing_plus_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B25) | Power and I2C | U3 D3-9 including A6/7 and labelled SDA1/SCL1. Separate from J6. Also EN, V_BATT and V_USB. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B26) | Thing Plus signals | U3 UART1, D2, SPI on D11-13, A0-5 and reset with 3.3V and ground. One open pad. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B27) | SWD programming | Access U3 via SWD clock, data and reset with 3.3V and ground. No full JTAG path established. |
<!-- catalogue-blocks:end -->
