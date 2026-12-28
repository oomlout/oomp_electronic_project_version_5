<!-- atlas-category:start -->
# Indicator LED · SparkFun Arduino Pro Mini 328

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0314 · 59779d

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_arduino_pro_mini_328_arduino_pro_mini_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_spi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_arduino_pro_mini_328_arduino_pro_mini_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D3 | Green | A → Net-(D3-PadA), C → GND | Two-terminal LED in an indicator circuit | [B10](../../../functional_block_indicator_activity_sck/example/example_0001/README.md) |
| LED1 | Red | A → Net-(U2-OUT), C → Net-(LED1-PadC) | Two-terminal LED in an indicator circuit | [B9](../../../functional_block_indicator_status_power/example/example_0225/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
