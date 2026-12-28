<!-- atlas-category:start -->
# Local bypass capacitor · Lily Pad Proto Snap Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0182 · 30d43c

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_lily_pad_proto_snap_plus_lily_pad_proto_snap_plus_current/README.md) · [Board pattern](../../../board_pattern_controller_wearable/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lily_pad_proto_snap_plus_lily_pad_proto_snap_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 0.1uF | 1 → GND, 2 → 3.3V | Recorded association with U5 at VCC on 3.3V | [B22](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0010/README.md) |
| C3 | 0.1uF | 1 → GND, 2 → 3.3V | Recorded association with U5 at VCC on 3.3V | [B22](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0010/README.md) |
| C4 | 0.1uF | 1 → GND, 2 → 3.3V | Inferred association with U5 at AVCC on 3.3V | [B22](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0010/README.md) |
| C5 | 1.0uF | 1 → GND, 2 → 3.3V | Recorded association with U5 at AVCC on 3.3V | [B22](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
