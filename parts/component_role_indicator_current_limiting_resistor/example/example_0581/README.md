<!-- atlas-category:start -->
# LED current-limiting resistor · makey makey

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0581 · b245f0

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_ma_key_ma_key_makey_makey_current/README.md) · [Board pattern](../../../board_pattern_input_touch/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ma_key_ma_key_makey_makey_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R19 | 1k | 1 → Net-(LED10-PadA), 2 → VCC | Only LED10 and R19 share Net-(LED10-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0804/README.md) |
| R16 | 1k | 1 → Net-(LED11-PadA), 2 → VCC | Only LED11 and R16 share Net-(LED11-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0805/README.md) |
| R23 | 1k | 1 → GND, 2 → Net-(LED7-PadC) | Only LED7 and R23 share Net-(LED7-PadC) | [B6](../../../functional_block_indicator_status_power/example/example_0305/README.md) |
| R18 | 330 | 1 → Net-(LED8-PadA), 2 → VCC | Only LED8 and R18 share Net-(LED8-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0802/README.md) |
| R17 | 330 | 1 → Net-(LED9-PadA), 2 → VCC | Only LED9 and R17 share Net-(LED9-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0803/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
