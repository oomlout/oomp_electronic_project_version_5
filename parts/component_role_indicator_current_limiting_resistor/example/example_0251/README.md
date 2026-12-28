<!-- atlas-category:start -->
# LED current-limiting resistor · Sat Uplink

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0251 · 501c71

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_run_spot_run_sat_uplink_current/README.md) · [Board pattern](../../../board_pattern_host_shield_arduino_satellite/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_run_spot_run_sat_uplink_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 330 | 1 → Net-(LED1-PadA), 2 → 3.3V | Only LED1 and R1 share Net-(LED1-PadA) | [B6](../../../functional_block_indicator_status_power/example/example_0218/README.md) |
| R3 | 330 | 1 → Net-(LED2-PadA), 2 → Net-(R3-Pad2) | Only LED2 and R3 share Net-(LED2-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0533/README.md) |
| R4 | 330 | 1 → Net-(LED3-PadA), 2 → Net-(R4-Pad2) | Only LED3 and R4 share Net-(LED3-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0534/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
