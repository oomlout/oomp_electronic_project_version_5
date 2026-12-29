<!-- atlas-category:start -->
# Local bypass capacitor · Spectacle Accelerometer Input Board

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0368 · 65bfe5

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spectacle_accelerometer_input_board_spectacle_accelerometer_input_board_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_acceleration/example/example_0017/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spectacle_accelerometer_input_board_spectacle_accelerometer_input_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C7 | 10uF | A → 3.3V, C → GND | Recorded association with U3 at VDD on 3.3V | [B6](../../../functional_block_sensor_motion_adxl345/example/example_0002/README.md) |
| C8 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VDD on 3.3V | [B6](../../../functional_block_sensor_motion_adxl345/example/example_0002/README.md) |
| C10 | 0.1uF | 1 → VIN, 2 → GND | Inferred association with U5 at VCC on VIN | [B12](../../../functional_block_analog_switch_sn74lvc1g66/example/example_0002/README.md) |
| C2 | 1.0uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VDD on 3.3V | [B26](../../../functional_block_unresolved_device/example/example_0127/README.md) |
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VDD on 3.3V | [B26](../../../functional_block_unresolved_device/example/example_0127/README.md) |
| C4 | 0.1uF | 1 → VCC, 2 → GND | Inferred association with U1 at VCCD on VCC | [B26](../../../functional_block_unresolved_device/example/example_0127/README.md) |
| C9 | 0.1uF | 1 → VIN, 2 → GND | Inferred association with U4 at VCC on VIN | [B11](../../../functional_block_analog_switch_sn74lvc1g66/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
