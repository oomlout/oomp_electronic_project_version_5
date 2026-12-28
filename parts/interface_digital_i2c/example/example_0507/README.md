<!-- atlas-category:start -->
# I²C · Spark Fun Wireless Joy Stick

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0507 · 7c9cc0

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_wireless_joystick_spark_fun_wireless_joy_stick_current/README.md) · [Board pattern](../../../board_pattern_input_joystick/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_wireless_joystick_spark_fun_wireless_joy_stick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 101.6 × 50.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J4 | I2C_STANDARD_NO_SILK | 3 → SDA, 4 → SCL | Signal names on the same connector | [B17](../../../functional_block_connector_header/example/example_1454/README.md) |
| U6 | MAX1704X | 7 → SCL, 8 → SDA | Signal names on the same device | [B3](../../../functional_block_battery_fuel_gauge/example/example_0020/README.md) |
| U8 | ATSAMD21G-A | 31 → SDA, 32 → SCL | Signal names on the same device | [B11](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Wireless Joy Stick](summary.svg)](summary.svg)
<!-- atlas-category:end -->
