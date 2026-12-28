<!-- atlas-category:start -->
# Local bypass capacitor · EL Sequencer

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0345 · 5cf2a6

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_el_sequencer_el_sequencer_current/README.md) · [Board pattern](../../../board_pattern_lighting/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_el_sequencer_el_sequencer_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U3 at VCC on VCC | [B12](../../../functional_block_controller_microcontroller_atmega328p/example/example_0003/README.md) |
| C6 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U3 at AVCC on VCC | [B12](../../../functional_block_controller_microcontroller_atmega328p/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
