<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit CAN Pal Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0256 · 468122

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_can_pal_pcb_adafruit_can_pal_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_can_pal_pcb_adafruit_can_pal_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C17 | 10uF | 1 → VCC, 2 → GND | Inferred association with IC1 at VIO on VCC | [B3](../../../functional_block_communication_can_transceiver/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
