<!-- atlas-category:start -->
# I²C · Spark Fun Azure Wave Module Thing Plus AW CU488

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0074 · 113898

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_aw_cu488_spark_fun_azure_wave_module_thing_plus_aw_cu488_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_thing_plus/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_aw_cu488_spark_fun_azure_wave_module_thing_plus_aw_cu488_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 77.47 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | THING_PLUS | 1 → PA26/SDA, 2 → PA25/SCL | Signal names on the same connector | [B32](../../../functional_block_connector_header_thing_plus/example/example_0002/README.md) |
| J3 | QWIIC_RA | 3 → PA26/SDA, 4 → PA25/SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0019/README.md) |
| U1 | AW-CU488 | A5 → PA25/SCL, A6 → PA26/SDA | Signal names on the same device | [B5](../../../functional_block_controller_module_aw_cu488/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Azure Wave Module Thing Plus AW CU488](summary.svg)](summary.svg)
<!-- atlas-category:end -->
