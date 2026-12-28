<!-- atlas-category:start -->
# Indicator LED · AVR ISP Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0295 · 52b35e

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_avr_isp_shield_avr_isp_shield_current/README.md) · [Board pattern](../../../board_pattern_programming_isp/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_avr_isp_shield_avr_isp_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | GREEN | A → Net-(LED1-PadA), C → GND | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_status_power/example/example_0220/README.md) |
| LED2 | GREEN | A → Net-(LED2-PadA), C → GND | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0547/README.md) |
| LED3 | RED | A → Net-(LED3-PadA), C → GND | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0548/README.md) |
| LED4 | BLUE | A → Net-(LED4-PadA), C → GND | Two-terminal LED in an indicator circuit | [B1](../../../functional_block_indicator_activity/example/example_0546/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
