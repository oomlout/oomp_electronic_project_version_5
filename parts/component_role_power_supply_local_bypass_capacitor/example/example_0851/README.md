<!-- atlas-category:start -->
# Local bypass capacitor · Capacitive Soil Sensor

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0851 · ef5a9d

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_soldered_electronics_capacitive_soil_sensor_hardware_design_sensor_capacitive_soil_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_analog/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_capacitive_soil_sensor_hardware_design_sensor_capacitive_soil_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 100n | 1 → GND, 2 → VCC | Recorded association with U1 at VDD on VCC | [B1](../../../functional_block_clock_timer_tlc555/example/example_0002/README.md) |
| C8 | 100n | 1 → VCC, 2 → GND | Recorded association with U2 at VDD on VCC | [B3](../../../functional_block_analog_amplifier_sgm358/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
