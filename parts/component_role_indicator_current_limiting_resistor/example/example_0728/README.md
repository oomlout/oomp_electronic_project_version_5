<!-- atlas-category:start -->
# LED current-limiting resistor · simple CH552 shell

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0728 · dd6d01

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_ch55xduino_simple_ch552_shell_current/README.md) · [Board pattern](../../../board_pattern_controller_usb/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_ch55xduino_simple_ch552_shell_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 20K | 1 → +5V, 2 → Net-(LED1-PadA) | Only LED1 and R2 share Net-(LED1-PadA) | [B3](../../../functional_block_indicator_status_power/example/example_0069/README.md) |
| R3 | 20K | 1 → P3.3, 2 → Net-(LED2-PadA) | Only LED2 and R3 share Net-(LED2-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0209/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
