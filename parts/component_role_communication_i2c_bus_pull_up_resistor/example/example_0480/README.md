<!-- atlas-category:start -->
# I²C bus pull-up resistor · USB-C Power Delivery Adapter

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0480 · 34464a

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current/README.md) · [Board pattern](../../../board_pattern_power_converter_usb_pd/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R31 | R_4k7_0402 | 1 → /USB PD/SCL, 2 → +3V3 | Direct pull-up to +3V3 | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0205/README.md) |
| R32 | R_4k7_0402 | 1 → /USB PD/SDA, 2 → +3V3 | Direct pull-up to +3V3 | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0205/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
