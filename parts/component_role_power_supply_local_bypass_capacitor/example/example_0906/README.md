<!-- atlas-category:start -->
# Local bypass capacitor · Dual Port Logging Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0906 · fb2b56

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_data_logger/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C13 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U3 at VCC on VCC | [B6](../../../functional_block_controller_microcontroller_attiny841/example/example_0001/README.md) |
| C22 | 10uF | 1 → VCC, 2 → GND | Recorded association with U3 at VCC on VCC | [B6](../../../functional_block_controller_microcontroller_attiny841/example/example_0001/README.md) |
| C11 | 0.1uF | 1 → VCC, 2 → GND | Inferred association with U2 at VCC on VCC | [B53](../../../functional_block_input_switch/example/example_0735/README.md) |
| C8 | 0.1uF | 1 → VCC, 2 → GND | Inferred association with U4 at VCC on VCC | [B54](../../../functional_block_input_switch/example/example_0736/README.md) |
| C20 | 10uF | 1 → VCC, 2 → GND | Inferred association with U5 at VCC on VCC | [B55](../../../functional_block_input_switch/example/example_0737/README.md) |
| C9 | 0.1uF | 1 → VCC, 2 → GND | Inferred association with U5 at VCC on VCC | [B55](../../../functional_block_input_switch/example/example_0737/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
