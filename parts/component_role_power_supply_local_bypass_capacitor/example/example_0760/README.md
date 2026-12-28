<!-- atlas-category:start -->
# Local bypass capacitor · Spectacle LED Control Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0760 · d4099b

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spectacle_led_output_board_spectacle_led_control_board_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spectacle_led_output_board_spectacle_led_control_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDDA on 3.3V | [B5](../../../functional_block_controller_microcontroller_cy8c4245/example/example_0004/README.md) |
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDDD on 3.3V | [B5](../../../functional_block_controller_microcontroller_cy8c4245/example/example_0004/README.md) |
| C4 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U1 at VCCD on VCC | [B5](../../../functional_block_controller_microcontroller_cy8c4245/example/example_0004/README.md) |
| C10 | 0.1uF | 1 → VIN, 2 → GND | Inferred association with U5 at VCC on VIN | [B9](../../../functional_block_analog_switch_sn74lvc1g66/example/example_0004/README.md) |
| C9 | 0.1uF | 1 → VIN, 2 → GND | Inferred association with U4 at VCC on VIN | [B8](../../../functional_block_analog_switch_sn74lvc1g66/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
