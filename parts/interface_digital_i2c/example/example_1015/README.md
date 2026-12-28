<!-- atlas-category:start -->
# I²C · Spark Fun Thing Plus NORA W306

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_1015 · fc9a1c

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nora_w306_spark_fun_thing_plus_nora_w306_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_nora_w306/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nora_w306_spark_fun_thing_plus_nora_w306_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | THING_PLUS_LOGICAL | 1 → PA26/SDA, 2 → PA25/SCL | Signal names on the same connector | [B50](../../../functional_block_connector_header_thing_plus/example/example_0014/README.md) |
| J3 | QWIIC_RIGHT_ANGLE | 3 → PA26/SDA, 4 → PA25/SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0200/README.md) |
| U1 | UBLOX_NORA_W306 | C1 → PA26/SDA, C2 → PA25/SCL | Signal names on the same device | [B8](../../../functional_block_controller_module_nora_w306/example/example_0001/README.md) |
| U5 | MAX17048 | 7 → PA25/SCL, 8 → PA26/SDA | Signal names on the same device | [B40](../../../functional_block_battery_fuel_gauge/example/example_0032/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Thing Plus NORA W306](summary.svg)](summary.svg)
<!-- atlas-category:end -->
