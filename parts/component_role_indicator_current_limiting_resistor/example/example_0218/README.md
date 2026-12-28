<!-- atlas-category:start -->
# LED current-limiting resistor · USB Bit Whacker 18 F2553

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0218 · 46bc39

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_usb_bit_whacker_18_f2553_usb_bit_whacker_18_f2553_current/README.md) · [Board pattern](../../../board_pattern_controller_usb/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_usb_bit_whacker_18_f2553_usb_bit_whacker_18_f2553_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 330 | 1 → Net-(LED1-PadA), 2 → VCC | Only LED1 and R1 share Net-(LED1-PadA) | [B3](../../../functional_block_indicator_status_power/example/example_0207/README.md) |
| R2 | 330 | 1 → Net-(LED2-PadA), 2 → SL1 | Only LED2 and R2 share Net-(LED2-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0513/README.md) |
| R3 | 330 | 1 → Net-(LED3-PadA), 2 → SL2 | Only LED3 and R3 share Net-(LED3-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0512/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
