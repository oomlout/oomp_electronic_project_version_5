<!-- atlas-category:start -->
# I²C · Adafruit Eye Lights LED Glasses Driver

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0533 · 848244

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_eye_lights_led_glasses_and_driver_pcb_adafruit_eye_lights_led_glasses_driver_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_eye_lights_led_glasses_and_driver_pcb_adafruit_eye_lights_led_glasses_driver_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 58.293 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA_5V, 4 → SCL_5V | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0101/README.md) |
| IC4 | LIS3DH | 4 → SCL, 6 → SDA | Signal names on the same device | [B10](../../../functional_block_sensor_motion_lis3dh/example/example_0005/README.md) |
| MDBT1 | MDBT50 | 22 → SDA, 24 → SCL | Signal names on the same device | [B8](../../../functional_block_controller_module_nrf52840/example/example_0002/README.md) |
| Q2 | BSS138 | 1 → SCL, 3 → SDA_5V, 4 → SDA, 6 → SCL_5V | Signal names on the same device | [B7](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0037/README.md) |
| R5 | 10K | 4 → SCL, 6 → SDA, 7 → SDA_5V, 8 → SCL_5V | Signal names on the same device | [B4](../../../functional_block_configuration_resistor_network/example/example_0146/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Eye Lights LED Glasses Driver](summary.svg)](summary.svg)
<!-- atlas-category:end -->
