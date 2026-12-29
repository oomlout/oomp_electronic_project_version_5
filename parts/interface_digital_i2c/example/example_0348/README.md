<!-- atlas-category:start -->
# I²C · Qwiic Scale

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0348 · 53c111

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_scale_qwiic_scale_current/README.md) · [Board pattern](../../../board_pattern_sensor_load_cell/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_scale_qwiic_scale_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 35.56 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | Qwiic Right Angle | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0124/README.md) |
| J3 | PTH | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0124/README.md) |
| J4 | Qwiic Right Angle | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0124/README.md) |
| U1 | NAU7802 | 13 → SCL, 14 → SDA | Signal names on the same device | [B1](../../../functional_block_analog_converter_nau7802/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Qwiic Scale](summary.svg)](summary.svg)
<!-- atlas-category:end -->
