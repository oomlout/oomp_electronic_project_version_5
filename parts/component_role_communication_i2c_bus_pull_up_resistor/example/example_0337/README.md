<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun STUSB4500 USB PD

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0337 · b2418a

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_power_delivery_board_usb_c_spark_fun_stusb4500_usb_pd_current/README.md) · [Board pattern](../../../board_pattern_power_converter_usb_pd/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_power_delivery_board_usb_c_spark_fun_stusb4500_usb_pd_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 2.2k | 1 → SDA, 2 → Net-(JP1-Pad1) | Optional via JP1 to VDD. Jumper state unknown | [B7](../../../functional_block_communication_i2c_pullups/example/example_0272/README.md) |
| R9 | 2.2k | 1 → SCL, 2 → Net-(JP1-Pad3) | Optional via JP1 to VDD. Jumper state unknown | [B7](../../../functional_block_communication_i2c_pullups/example/example_0272/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
