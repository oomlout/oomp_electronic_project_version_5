<!-- atlas-category:start -->
# Indicator LED · ludus Proto Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0318 · 59dd1b

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_ludus_proto_shield_ludus_proto_shield_current/README.md) · [Board pattern](../../../board_pattern_motor_shield_parallel/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ludus_proto_shield_ludus_proto_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | Yellow | A → Net-(LED1-PadA), C → AOUT2 | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0567/README.md) |
| LED2 | Yellow | A → Net-(LED2-PadA), C → BOUT2 | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0568/README.md) |
| LED3 | BLUE | A → AOUT2, C → Net-(LED3-PadC) | Two-terminal LED in an indicator circuit | [B1](../../../functional_block_indicator_activity/example/example_0564/README.md) |
| LED4 | BLUE | A → BOUT2, C → Net-(LED4-PadC) | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0565/README.md) |
| LED5 | BLUE | A → D13, C → Net-(LED5-PadC) | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0566/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
