<!-- atlas-category:start -->
# Indicator LED · Adafruit A4988 Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0901 · f91a07

Shows power, activity or state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_a4988_breakout_pcb_adafruit_a4988_breakout_current/README.md) · [Board pattern](../../../board_pattern_drive_stepper/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_a4988_breakout_pcb_adafruit_a4988_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | RED | A → DIR, C → Net-(R5B-1) | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0340/README.md) |
| D2 | YELLOW | A → STEP, C → Net-(D2-PadC) | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0340/README.md) |
| D3 | GREEN | A → Net-(R5D-1), C → DIR | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0340/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
