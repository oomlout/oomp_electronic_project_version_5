<!-- atlas-category:start -->
# I²C · Adafruit VEML6075

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0931 · e8b92a

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_veml6075_uv_sensor_pcb_adafruit_veml6075_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_ultraviolet/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_veml6075_uv_sensor_pcb_adafruit_veml6075_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 15.24 × 16.5116 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | HEADER-1X5ROUND | 4 → SCL, 5 → SDA | Signal names on the same connector | [B5](../../../functional_block_connector_header/example/example_1176/README.md) |
| Q2 | 2N7002D | 1 → SCL_3V, 3 → SDA, 4 → SDA_3V, 6 → SCL | Signal names on the same device | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0010/README.md) |
| R3 | 10K | 5 → SDA_3V, 6 → SDA, 7 → SCL_3V, 8 → SCL | Signal names on the same device | [B1](../../../functional_block_configuration_resistor_network/example/example_0051/README.md) |
| U$12 | VEML6075 | 2 → SDA_3V, 3 → SCL_3V | Signal names on the same device | [B4](../../../functional_block_sensor_optical_veml6075/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit VEML6075](summary.svg)](summary.svg)
<!-- atlas-category:end -->
