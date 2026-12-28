<!-- atlas-category:start -->
# LED current-limiting resistor · BBB Breakout Cape

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0769 · ee108f

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_beagle_bone_black_proto_cape_bbb_breakout_cape_current/README.md) · [Board pattern](../../../board_pattern_prototype_shield/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_beagle_bone_black_proto_cape_bbb_breakout_cape_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R7 | 1K | 1 → Net-(JP1-Pad1), 2 → Net-(D1-PadA) | Only D1 and R7 share Net-(D1-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0925/README.md) |
| R8 | 1K | 1 → Net-(JP2-Pad1), 2 → Net-(D2-PadA) | Only D2 and R8 share Net-(D2-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0926/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
