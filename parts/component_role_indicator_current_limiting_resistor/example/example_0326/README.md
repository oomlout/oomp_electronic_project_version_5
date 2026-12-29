<!-- atlas-category:start -->
# LED current-limiting resistor · AVR Pocket Programmer

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0326 · 65e460

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_pocket_avr_programmer_avr_pocket_programmer_current/README.md) · [Board pattern](../../../board_pattern_programming_avr/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pocket_avr_programmer_avr_pocket_programmer_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 1K | 1 → GND, 2 → Net-(D1-PadC) | Only D1 and R4 share Net-(D1-PadC) | [B3](../../../functional_block_indicator_activity/example/example_0586/README.md) |
| R5 | 1K | 1 → GND, 2 → Net-(D2-PadC) | Only D2 and R5 share Net-(D2-PadC) | [B5](../../../functional_block_indicator_activity/example/example_0587/README.md) |
| R9 | 1K | 1 → GND, 2 → Net-(D3-PadC) | Only D3 and R9 share Net-(D3-PadC) | [B4](../../../functional_block_indicator_status_power/example/example_0241/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
