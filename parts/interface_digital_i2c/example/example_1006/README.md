<!-- atlas-category:start -->
# I²C · Qduino Mini

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_1006 · fa74d4

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_qduino_mini_sfe_qduino_mini_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0033/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qduino_mini_sfe_qduino_mini_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 20.32 × 38.1 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP4 | M12PTH | 3 → SDA, 4 → SCL | Signal names on the same connector | [B19](../../../functional_block_connector_header/example/example_3019/README.md) |
| U1 | ATMEGA32U41:1-LESS_PASTE | 18 → SCL, 19 → SDA | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_atmega32/example/example_0010/README.md) |
| U3 | MAX17048 | P$7 → SCL, P$8 → SDA | Signal names on the same device | [B13](../../../functional_block_battery_fuel_gauge/example/example_0031/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Qduino Mini](summary.svg)](summary.svg)
<!-- atlas-category:end -->
