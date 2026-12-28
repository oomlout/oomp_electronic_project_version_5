<!-- atlas-category:start -->
# Indicator LED · XBee Regulated

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0083 · 15f983

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_xbee_explorer_regulated_xbee_regulated_current/README.md) · [Board pattern](../../../board_pattern_radio_xbee/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_xbee_explorer_regulated_xbee_regulated_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | Red | A → Net-(LED1-PadA), C → GND | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_status_power/example/example_0172/README.md) |
| LED2 | Red | A → Net-(LED2-PadA), C → OUT | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_activity/example/example_0392/README.md) |
| LED3 | Green | A → Net-(LED3-PadA), C → IN | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0390/README.md) |
| LED4 | Green | A → Net-(LED4-PadA), C → GND | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0391/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
