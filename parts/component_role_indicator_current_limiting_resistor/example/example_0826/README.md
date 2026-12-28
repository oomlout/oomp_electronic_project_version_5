<!-- atlas-category:start -->
# LED current-limiting resistor · sparkfun photon redboard

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0826 · fe0019

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_photon_red_board_sparkfun_photon_redboard_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wifi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_photon_red_board_sparkfun_photon_redboard_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 1K | 1 → Net-(LED1-PadA), 2 → 3.3V | Only LED1 and R3 share Net-(LED1-PadA) | [B5](../../../functional_block_indicator_status_power/example/example_0370/README.md) |
| R5 | 300 | 1 → D7(JTAG_TMS), 2 → Net-(LED2-PadA) | Only LED2 and R5 share Net-(LED2-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0989/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
