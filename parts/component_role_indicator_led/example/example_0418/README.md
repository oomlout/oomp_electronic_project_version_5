<!-- atlas-category:start -->
# Indicator LED · Bare Bones Arduino

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0418 · 753580

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_eagle_class_tools_bare_bones_arduino_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0014/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_eagle_class_tools_bare_bones_arduino_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | LED5MM | A → Net-(U1-PB2(SS/OC1B)), K → Net-(LED1-C) | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0620/README.md) |
| LED2 | LED5MM | A → Net-(U1-PB1(OC1A)), K → Net-(LED2-C) | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0621/README.md) |
| LED3 | LED5MM | A → Net-(U1-PB0(ICP)), K → Net-(LED3-C) | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0622/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
