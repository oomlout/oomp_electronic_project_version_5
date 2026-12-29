<!-- atlas-category:start -->
# Local bypass capacitor · BMP280-Breakout_v10

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0947 · 8d51b3

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_watterott_bmp280_breakout_bmp280_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_atmospheric_pressure/example/example_0033/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_bmp280_breakout_bmp280_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 100n | 1 → GND, 2 → VCC | Recorded association with IC2 at VDD on VCC | [B1](../../../functional_block_sensor_environmental/example/example_0006/README.md) |
| C4 | 100n | 1 → GND, 2 → VCC | Recorded association with IC2 at VDDIO on VCC | [B1](../../../functional_block_sensor_environmental/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
