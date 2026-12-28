<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun STUSB4500 USB PD

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0580 · b2418a

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_power_delivery_board_usb_c_spark_fun_stusb4500_usb_pd_current/README.md) · [Board pattern](../../../board_pattern_power_converter_usb_pd/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_power_delivery_board_usb_c_spark_fun_stusb4500_usb_pd_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R13 | 1k | 1 → Net-(D1-PadA), 2 → VDD | Only D1 and R13 share Net-(D1-PadA) | [B8](../../../functional_block_indicator_activity/example/example_0799/README.md) |
| R11 | 1k | 1 → Net-(D2-PadA), 2 → VDD | Only D2 and R11 share Net-(D2-PadA) | [B10](../../../functional_block_indicator_activity/example/example_0800/README.md) |
| R12 | 1k | 1 → Net-(D3-PadA), 2 → VDD | Only D3 and R12 share Net-(D3-PadA) | [B9](../../../functional_block_indicator_activity/example/example_0801/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
