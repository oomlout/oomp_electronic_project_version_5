<!-- atlas-category:start -->
# Indicator LED · Xbee shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0806 · dcfccf

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_xbee_shield_xbee_shield_current/README.md) · [Board pattern](../../../board_pattern_radio_shield_uart/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_xbee_shield_xbee_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | Red | A → Net-(LED1-PadA), C → GND | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_status_power/example/example_0339/README.md) |
| LED2 | Red | A → Net-(LED2-PadA), C → DOUT | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_activity/example/example_0905/README.md) |
| LED3 | Green | A → Net-(LED3-PadA), C → DIN | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0904/README.md) |
| LED4 | Green | A → Net-(LED4-PadA), C → GND | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0519/README.md) |
| LED5 | Green | A → Net-(LED5-PadA), C → GND | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0520/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
