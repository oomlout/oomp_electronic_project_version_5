<!-- atlas-category:start -->
# I²C · Qwiic OLED Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0477 · 754248

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_micro_oled_qwiic_oled_breakout_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_i2c/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_micro_oled_qwiic_oled_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 27.305 × 29.464 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | QWIIC_RIGHT_ANGLE | 3 → D1/SDA/PICO, 4 → D0/SCL/SCK | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0104/README.md) |
| J2 | QWIIC_RIGHT_ANGLE | 3 → D1/SDA/PICO, 4 → D0/SCL/SCK | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0104/README.md) |
| J4 | CONN_041X04_NO_SILK_NO_POP | 3 → D1/SDA/PICO, 4 → D0/SCL/SCK | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0104/README.md) |
| OLED1 | OLED0.66 | 16 → D0/SCL/SCK, 17 → D1/SDA/PICO, 18 → D1/SDA/PICO | Signal names on the same device | [B1](../../../functional_block_display_panel_oled/example/example_0026/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Qwiic OLED Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
