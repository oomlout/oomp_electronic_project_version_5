<!-- atlas-category:start -->
# I²C · Adafruit Metro M7 with micro SD

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0254 · 3c3c17

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_m7_with_micro_sd_pcb_adafruit_metro_m7_with_micro_sd_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_m7_with_micro_sd_pcb_adafruit_metro_m7_with_micro_sd_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0052/README.md) |
| IC2 | IMX_RT1010 | 11 → SCL, 12 → SDA | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_imxrt1010/example/example_0001/README.md) |
| IOH0 | 1x10F | 1 → SCL, 2 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0052/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Metro M7 with micro SD](summary.svg)](summary.svg)
<!-- atlas-category:end -->
