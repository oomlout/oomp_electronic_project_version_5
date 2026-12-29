<!-- atlas-category:start -->
# I²C · BMP280-Breakout_v10

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_1044 · 8d51b3

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_watterott_bmp280_breakout_bmp280_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_atmospheric_pressure/example/example_0033/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_bmp280_breakout_bmp280_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 17.2085 × 17.7915 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC2 | BMP280 | 3 → LV_SDA, 4 → LV_SCL | Signal names on the same device | [B1](../../../functional_block_sensor_environmental/example/example_0006/README.md) |
| J2 | MA07-1 | 4 → SCL, 5 → SDA | Signal names on the same connector | [B4](../../../functional_block_connector_header_power_data/example/example_0050/README.md) |
| T3 | BSS138PS | 1 → LV_SDA, 3 → SCL, 4 → LV_SCL, 6 → SDA | Signal names on the same device | [B3](../../../functional_block_level_translation_mosfet/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on BMP280-Breakout_v10](summary.svg)](summary.svg)
<!-- atlas-category:end -->
