<!-- atlas-category:start -->
# Indicator LED · makey makey

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0648 · b245f0

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_ma_key_ma_key_makey_makey_current/README.md) · [Board pattern](../../../board_pattern_input_touch/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ma_key_ma_key_makey_makey_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | GREEN | A → Net-(LED1-PadA), C → Net-(LED1-PadC) | Two-terminal LED in an indicator circuit | [B54](../../../functional_block_indicator_status/example/example_0411/README.md) |
| LED10 | RED | A → Net-(LED10-PadA), C → D17 | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0804/README.md) |
| LED11 | RED | A → Net-(LED11-PadA), C → PD5 | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0805/README.md) |
| LED2 | GREEN | A → Net-(LED1-PadC), C → Net-(LED1-PadA) | Two-terminal LED in an indicator circuit | [B55](../../../functional_block_indicator_status/example/example_0412/README.md) |
| LED3 | GREEN | A → Net-(LED1-PadA), C → Net-(LED3-PadC) | Two-terminal LED in an indicator circuit | [B56](../../../functional_block_indicator_status/example/example_0413/README.md) |
| LED4 | GREEN | A → Net-(LED3-PadC), C → Net-(LED1-PadA) | Two-terminal LED in an indicator circuit | [B57](../../../functional_block_indicator_status/example/example_0414/README.md) |
| LED5 | GREEN | A → Net-(LED1-PadC), C → Net-(LED3-PadC) | Two-terminal LED in an indicator circuit | [B58](../../../functional_block_indicator_status/example/example_0415/README.md) |
| LED6 | GREEN | A → Net-(LED3-PadC), C → Net-(LED1-PadC) | Two-terminal LED in an indicator circuit | [B59](../../../functional_block_indicator_status/example/example_0416/README.md) |
| LED7 | RED | A → VCC, C → Net-(LED7-PadC) | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_status_power/example/example_0305/README.md) |
| LED8 | GREEN | A → Net-(LED8-PadA), C → D17 | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0802/README.md) |
| LED9 | GREEN | A → Net-(LED9-PadA), C → PD5 | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0803/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
