<!-- atlas-category:start -->
# I²C · P8 X32 A Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0381 · 5c0304

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_p8_x32_a_breakout_p8_x32_a_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_p8_x32_a_breakout_p8_x32_a_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 63.5 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP3 | M20 | 3 → SDA, 4 → SCL | Signal names on the same connector | [B10](../../../functional_block_connector_header/example/example_1937/README.md) |
| U1 | P8X32A-Q44 | 35 → SCL, 36 → SDA | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_p8x32a/example/example_0001/README.md) |
| U3 | EEPROM-I2CEIAJ | 5 → SDA, 6 → SCL | Signal names on the same device | [B13](../../../functional_block_memory_eeprom/example/example_0009/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on P8 X32 A Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
