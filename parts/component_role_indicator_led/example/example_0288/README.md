<!-- atlas-category:start -->
# Indicator LED · Logomatic

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0288 · 510205

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_logomatic_logomatic_current/README.md) · [Board pattern](../../../board_pattern_data_logger_storage/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_logomatic_logomatic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | LED RED | A → Net-(LED1-PadA), C → Net-(U1-STAT) | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0537/README.md) |
| LED2 | RED | A → Net-(LED2-PadA), C → STAT0 | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_activity/example/example_0539/README.md) |
| LED3 | LED-RED0603 | A → STAT, C → Net-(LED3-PadC) | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_activity/example/example_0538/README.md) |
| LED4 | GREEN | A → Net-(LED4-PadA), C → STAT1 | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0536/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
