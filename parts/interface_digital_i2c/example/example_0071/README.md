<!-- atlas-category:start -->
# I²C · INA219 Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0071 · 10983b

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ina219_current_sensor_pcb_ina219_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_sensor_shield_i2c/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ina219_current_sensor_pcb_ina219_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X1276MIL | 11 → SCL, 12 → SDA | Signal names on the same connector | [B7](../../../functional_block_connector_header/example/example_0085/README.md) |
| MS1 | FEATHERWING | 17 → SDA, 18 → SCL | Signal names on the same connector | [B6](../../../functional_block_connector_feather/example/example_0025/README.md) |
| R6 | 10K | 3 → SCL, 4 → SDA | Signal names on the same device | [B1](../../../functional_block_configuration_resistor_network/example/example_0017/README.md) |
| U1 | INA219BIDCNT | 5 → SCL, 6 → SDA | Signal names on the same device | [B3](../../../functional_block_sensor_current_ina219/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on INA219 Feather Wing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
