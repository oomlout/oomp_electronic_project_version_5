<!-- atlas-category:start -->
# LED current-limiting resistor · CH552 type C Power Delivery

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0259 · 52a5d4

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_ch55xduino_ch552_type_c_power_delivery_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_usb_c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_ch55xduino_ch552_type_c_power_delivery_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 20K | 1 → +5V, 2 → N$3 | Only LED1 and R2 share N$3 | [B6](../../../functional_block_indicator_status_power/example/example_0108/README.md) |
| R3 | 20K | 1 → P3.3, 2 → N$2 | Only LED2 and R3 share N$2 | [B5](../../../functional_block_indicator_activity/example/example_0034/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
