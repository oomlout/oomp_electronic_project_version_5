<!-- atlas-category:start -->
# I²C bus pull-up resistor · HDMI-Display_v11

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0485 · dce910

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/README.md) · [Board pattern](../../../board_pattern_display_hdmi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R20 | 4k7 | 1 → LV_SCL, 2 → VCCIO | Direct pull-up to VCCIO | [B9](../../../functional_block_interface_level_translation/example/example_0004/README.md) |
| R21 | 4k7 | 1 → LV_SDA, 2 → VCCIO | Direct pull-up to VCCIO | [B9](../../../functional_block_interface_level_translation/example/example_0004/README.md) |
| R3 | 10k | 1 → +5V, 2 → DDC_SDA | Direct pull-up to +5V | [B3](../../../functional_block_memory_eeprom/example/example_0031/README.md) |
| R4 | 10k | 1 → +5V, 2 → DDC_SCL | Direct pull-up to +5V | [B3](../../../functional_block_memory_eeprom/example/example_0031/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
