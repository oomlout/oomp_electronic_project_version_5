<!-- atlas-category:start -->
# I²C · Micro Mod Processor STM32 WB5 MMG

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0104 · 169557

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_processor_stm32_wb5_mmg_micro_mod_processor_stm32_wb5_mmg_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_processor_stm32_wb5_mmg_micro_mod_processor_stm32_wb5_mmg_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD-2222 | 12 → I2C1_SDA, 14 → I2C1_SCL, 51 → I2C3_SDA1, 53 → I2C3_SCL1 | Signal names on the same connector | [B5](../../../functional_block_connector_micromod/example/example_0002/README.md) |
| U1 | STM32WB5MMG | 18 → I2C1_SDA, 35 → I2C3_SCL1, 37 → I2C3_SDA1, 39 → I2C1_SCL | Signal names on the same device | [B3](../../../functional_block_controller_microcontroller_stm32wb5mmg/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Micro Mod Processor STM32 WB5 MMG](summary.svg)](summary.svg)
<!-- atlas-category:end -->
