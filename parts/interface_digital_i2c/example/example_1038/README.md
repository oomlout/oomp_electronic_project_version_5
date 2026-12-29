<!-- atlas-category:start -->
# I²C · stm32_board

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_1038 · 7ba59d

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_devnithw_stm32_devboard_stm32_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_stm32/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_devnithw_stm32_devboard_stm32_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 37 × 32.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J4 | Conn_01x04_Pin | 2 → /I2C2_SCL, 3 → /I2C2_SDA | Signal names on the same connector | [B6](../../../functional_block_connector_i2c_header/example/example_0013/README.md) |
| U2 | STM32F103C8Tx | 21 → /I2C2_SCL, 22 → /I2C2_SDA | Signal names on the same device | [B1](../../../functional_block_controller_microcontroller_stm32/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on stm32_board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
