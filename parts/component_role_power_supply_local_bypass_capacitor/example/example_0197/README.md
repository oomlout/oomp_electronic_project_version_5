<!-- atlas-category:start -->
# Local bypass capacitor · Bus Piratea

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0197 · 347e59

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_bus_pirate_bus_piratea_current/README.md) · [Board pattern](../../../board_pattern_interface_bus_adapter/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_bus_pirate_bus_piratea_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U3 at VDD on VCC | [B4](../../../functional_block_controller_microcontroller_pic24/example/example_0002/README.md) |
| C2 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U3 at VDD on VCC | [B4](../../../functional_block_controller_microcontroller_pic24/example/example_0002/README.md) |
| C6 | 0.1uF | 1 → 5V, 2 → GND | Inferred association with U6 at VDD on 5V | [B22](../../../functional_block_analog_switch/example/example_0009/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
