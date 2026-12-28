<!-- atlas-category:start -->
# Local bypass capacitor · Qwiic Solid State Relay

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0083 · 161b11

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_dual_solid_state_relay_qwiic_solid_state_relay_current/README.md) · [Board pattern](../../../board_pattern_relay_controller_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_dual_solid_state_relay_qwiic_solid_state_relay_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VCC on 3.3V | [B10](../../../functional_block_controller_microcontroller_attiny84/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
