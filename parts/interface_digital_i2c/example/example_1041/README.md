<!-- atlas-category:start -->
# I²C · KitTen

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_1041 · 18e808

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_freetronics_kit_ten_kit_ten_current/README.md) · [Board pattern](../../../board_pattern_mcu_avr/example/example_0063/README.md) · [Source pins and placement](../../../oomp_project_github_freetronics_kit_ten_kit_ten_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| H2 | Analog | 5 → A4_SDA, 6 → A5_SCL | Signal names on the same connector | [B2](../../../functional_block_connector_arduino_shield/example/example_0015/README.md) |
| H4 | M100.1 | 9 → A4_SDA, 10 → A5_SCL | Signal names on the same connector | [B2](../../../functional_block_connector_arduino_shield/example/example_0015/README.md) |
| IC1 | ATMEGA328P | 27 → A4_SDA, 28 → A5_SCL | Signal names on the same device | [B1](../../../functional_block_controller_avr/example/example_0009/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on KitTen](summary.svg)](summary.svg)
<!-- atlas-category:end -->
