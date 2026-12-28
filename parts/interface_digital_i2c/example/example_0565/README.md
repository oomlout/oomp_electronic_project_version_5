<!-- atlas-category:start -->
# I²C · Adafruit Feather STM32 F405 Express

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0565 · 8c696e

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_stm32_f405_express_pcb_adafruit_feather_stm32_f405_express_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0014/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_stm32_f405_express_pcb_adafruit_feather_stm32_f405_express_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0204/README.md) |
| JP3 | HEADER-1X12 | 11 → SCL, 12 → SDA | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0204/README.md) |
| R1 | 10K | 1 → SDA, 2 → SCL | Signal names on the same device | [B4](../../../functional_block_configuration_resistor_network/example/example_0162/README.md) |
| U$3 | STM32F405R | 58 → SCL, 59 → SDA | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_stm32f405r/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Feather STM32 F405 Express](summary.svg)](summary.svg)
<!-- atlas-category:end -->
