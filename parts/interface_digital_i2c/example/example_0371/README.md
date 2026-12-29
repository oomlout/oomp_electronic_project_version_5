<!-- atlas-category:start -->
# I²C · Weather Shield

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0371 · 59aae8

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_weather_shield_weather_shield_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_weather/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_weather_shield_weather_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 53.34 × 59.69 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | ARDUINO_R3_SHIELD | A4 → HV_SDA, A5 → HV_SCL, SCL → HV_SCL, SDA → HV_SDA | Signal names on the same connector | [B21](../../../functional_block_connector_arduino/example/example_0040/README.md) |
| U4 | MPL3115A2LGA8 | 7 → SDA, 8 → SCL | Signal names on the same device | [B10](../../../functional_block_sensor_environmental_mpl3115a2/example/example_0003/README.md) |
| U5 | SI7021 | SCK → SCL, DATA → SDA | Signal names on the same device | [B11](../../../functional_block_sensor_environmental_si7021/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Weather Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
