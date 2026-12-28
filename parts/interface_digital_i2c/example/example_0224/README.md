<!-- atlas-category:start -->
# I²C · Photon Battery Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0224 · 3523b4

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_photon_battery_shield_photon_battery_shield_current/README.md) · [Board pattern](../../../board_pattern_battery_shield_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_photon_battery_shield_photon_battery_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 40.64 × 35.57 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP3 | SPARK_PHOTONTEMPLATE_WIDE | 13 → SDA, 14 → SCL, D0 → SDA, D1 → SCL | Signal names on the same connector | [B11](../../../functional_block_connector_host_photon/example/example_0002/README.md) |
| U1 | MAX1704X | 7 → SCL, 8 → SDA | Signal names on the same device | [B7](../../../functional_block_battery_fuel_gauge/example/example_0015/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Photon Battery Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
