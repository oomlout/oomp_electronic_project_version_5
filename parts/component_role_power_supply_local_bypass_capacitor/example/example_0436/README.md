<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit CAN Bus Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0436 · 772258

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_can_bus_feather_wing_pcb_adafruit_can_bus_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_interface_shield_can/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_can_bus_feather_wing_pcb_adafruit_can_bus_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C11 | 0.1uF | 1 → GND, 2 → 3.3V | Inferred association with IC1 at VIO on 3.3V | [B9](../../../functional_block_communication_can_bus_tja1051/example/example_0001/README.md) |
| C14 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with IC1 at VIO on 3.3V | [B9](../../../functional_block_communication_can_bus_tja1051/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
