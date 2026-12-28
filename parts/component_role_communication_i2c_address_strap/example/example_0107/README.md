<!-- atlas-category:start -->
# Address strap · Spark Fun STUSB4500 USB PD

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0107 · b2418a

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_sparkfun_power_delivery_board_usb_c_spark_fun_stusb4500_usb_pd_current/README.md) · [Board pattern](../../../board_pattern_power_converter_usb_pd/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_power_delivery_board_usb_c_spark_fun_stusb4500_usb_pd_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | JUMPER-SMT_2_NC_TRACE_NO-SILK | 1 → GND, 2 → ADDR0 | Address selector candidate. Verify input function and jumper state | [B3](../../../functional_block_configuration_address_bias/example/example_0080/README.md) |
| JP3 | JUMPER-SMT_2_NC_TRACE_NO-SILK | 1 → GND, 2 → ADDR1 | Address selector candidate. Verify input function and jumper state | [B4](../../../functional_block_configuration_address_bias/example/example_0081/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
