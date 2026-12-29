<!-- atlas-category:start -->
# Indicator LED · Adafruit Power Boost Shield

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0600 · a69ce1

Shows power, activity or state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_power_boost_500_shield_pcb_adafruit_power_boost_shield_current/README.md) · [Board pattern](../../../board_pattern_power_converter_boost/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_power_boost_500_shield_pcb_adafruit_power_boost_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | YELLOW | A → VBUS, C → Net-(LED1-PadC) | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_activity/example/example_0234/README.md) |
| LED2 | GREEN | A → Net-(LED2-PadA), C → GND | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0232/README.md) |
| LED3 | BLUE | A → Net-(D1-PadA), C → Net-(LED3-PadC) | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0231/README.md) |
| LED4 | RED | A → Net-(LED4-PadA), C → GND | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0233/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
