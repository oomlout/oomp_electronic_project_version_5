<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit CP2104 Friend

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0549 · aa615d

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_cp2104_friend_pcb_adafruit_cp2104_friend_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0019/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_cp2104_friend_pcb_adafruit_cp2104_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 1K | 1 → Net-(D1-PadA), 2 → 3.3V | Only D1 and R1 share Net-(D1-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0245/README.md) |
| R2 | 1K | 1 → Net-(D2-PadA), 2 → 3.3V | Only D2 and R2 share Net-(D2-PadA) | [B1](../../../functional_block_indicator_activity/example/example_0244/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
