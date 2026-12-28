<!-- atlas-category:start -->
# Reset bias resistor · Spark Fun STUSB4500 USB PD

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0258 · b2418a

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_power_delivery_board_usb_c_spark_fun_stusb4500_usb_pd_current/README.md) · [Board pattern](../../../board_pattern_power_converter_usb_pd/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_power_delivery_board_usb_c_spark_fun_stusb4500_usb_pd_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R8 | 100k | 1 → GND, 2 → RESET | Reset connected to GND | [B5](../../../functional_block_programming_reset/example/example_0187/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
