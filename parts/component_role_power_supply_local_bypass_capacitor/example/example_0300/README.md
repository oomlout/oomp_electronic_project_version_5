<!-- atlas-category:start -->
# Local bypass capacitor · Lily Pad Dev Simple

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0300 · 5217e7

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_proto_snap_lily_pad_dev_simple_lily_pad_dev_simple_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_proto_snap_lily_pad_dev_simple_lily_pad_dev_simple_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 4.7uF | 1 → VBATT, 2 → GND | Recorded association with U4 at VBAT on VBATT | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0047/README.md) |
| C3 | 1.0uF | 1 → VCC, 2 → GND | Recorded association with U1 at VCC on VCC | [B10](../../../functional_block_controller_microcontroller_atmega328/example/example_0019/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
