<!-- atlas-category:start -->
# Local bypass capacitor · PiicoDev MMC5603

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0934 · 60647e

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_core_electronics_ce_piico_dev_magnetometer_mmc5603_piico_dev_magnetometer_mmc5603_current/README.md) · [Board pattern](../../../board_pattern_sensor_magnetic_compass/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_core_electronics_ce_piico_dev_magnetometer_mmc5603_piico_dev_magnetometer_mmc5603_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 2.2u | 1 → +3V3, 2 → GND | Recorded association with U2 at VDD on +3V3 | [B1](../../../functional_block_sensor_magnetic_mmc5603/example/example_0001/README.md) |
| C2 | 100n | 1 → +3V3, 2 → GND | Recorded association with U2 at VDD on +3V3 | [B1](../../../functional_block_sensor_magnetic_mmc5603/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
