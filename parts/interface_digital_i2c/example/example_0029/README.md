<!-- atlas-category:start -->
# I²C · Thing Plus ESP32 C6

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0029 · 073941

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c6_thing_plus_esp32_c6_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c6_thing_plus_esp32_c6_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | THING_PLUS_LOGICAL | 1 → IO6/SDA, 2 → IO7/SCL | Signal names on the same connector | [B34](../../../functional_block_connector_header_thing_plus/example/example_0001/README.md) |
| J4 | QWIIC_RIGHT_ANGLE | 3 → IO6/SDA, 4 → IO7/SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0052/README.md) |
| U1 | ESP32-C6-WROOM-1-NARROW | 6 → IO6/SDA, 7 → IO7/SCL | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_esp32/example/example_0038/README.md) |
| U4 | MAX17048 | 7 → IO7/SCL, 8 → IO6/SDA | Signal names on the same device | [B25](../../../functional_block_battery_fuel_gauge/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Thing Plus ESP32 C6](summary.svg)](summary.svg)
<!-- atlas-category:end -->
