<!-- atlas-category:start -->
# Indicator LED · Adafruit EZ Link Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0776 · d68dc2

Shows power, activity or state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bluefruit_classic_pcbs_adafruit_ez_link_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_bluetooth/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bluefruit_classic_pcbs_adafruit_ez_link_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | RED | A → Net-(LED1-PadA), C → GND | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0299/README.md) |
| LED3 | Blue | A → Net-(LED3-PadA), C → TXD | Two-terminal LED in an indicator circuit | [B1](../../../functional_block_indicator_activity/example/example_0297/README.md) |
| LED4 | Blue | A → Net-(LED4-PadA), C → RXD | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0298/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
