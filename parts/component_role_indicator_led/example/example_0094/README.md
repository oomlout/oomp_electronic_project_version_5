<!-- atlas-category:start -->
# Indicator LED · ATmega128 RFA1 Dev Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0094 · 1832cb

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_atmega128_rfa1_dev_atmega128_rfa1_dev_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_atmega128_rfa1_dev_atmega128_rfa1_dev_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | RED | A → Net-(LED1-PadA), C → GND | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_status_power/example/example_0174/README.md) |
| LED2 | GREEN | A → Net-(LED2-PadA), C → GND | Two-terminal LED in an indicator circuit | [B1](../../../functional_block_indicator_activity/example/example_0402/README.md) |
| LED3 | GREEN | A → Net-(LED3-PadA), C → GND | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0403/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
