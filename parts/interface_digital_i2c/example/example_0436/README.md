<!-- atlas-category:start -->
# I²C · Spark Fun Photon Weather Shield

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0436 · 6d244f

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_photon_weather_shield_spark_fun_photon_weather_shield_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_weather/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_photon_weather_shield_spark_fun_photon_weather_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 71.12 × 35.56 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | I2C Port | 1 → SCL, 2 → SDA | Signal names on the same connector | [B19](../../../functional_block_connector_header/example/example_2042/README.md) |
| JP9 | PHOTON_TEMPLATE_WIDE_LOCKING | 13 → SDA, 14 → SCL, D0 → SDA, D1 → SCL | Signal names on the same connector | [B23](../../../functional_block_connector_host_photon/example/example_0003/README.md) |
| U2 | HTU21D | SCK → SCL, DATA → SDA | Signal names on the same device | [B6](../../../functional_block_sensor_environmental_htu21d/example/example_0001/README.md) |
| U3 | MPL3115A2LGA8 | 7 → SDA, 8 → SCL | Signal names on the same device | [B7](../../../functional_block_sensor_environmental_mpl3115a2/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Photon Weather Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
