<!-- atlas-category:start -->
# I²C · Adafruit AMG8833 Feather Wing

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0705 · af4803

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_amg8833_breakout_pcb_adafruit_amg8833_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_sensor_temperature_thermal_array/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_amg8833_breakout_pcb_adafruit_amg8833_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP4 | HEADER-1X12 | 11 → SCL, 12 → SDA | Signal names on the same connector | [B5](../../../functional_block_connector_header/example/example_0897/README.md) |
| MS1 | FEATHERWING | 17 → SDA, 18 → SCL | Signal names on the same connector | [B8](../../../functional_block_connector_header_feather/example/example_0018/README.md) |
| U1 | AMG8833 | 2 → SDA, 3 → SCL | Signal names on the same device | [B1](../../../functional_block_sensor_thermal_infrared_array_amg8833/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit AMG8833 Feather Wing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
