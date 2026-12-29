<!-- atlas-category:start -->
# LED current-limiting resistor · USB-C Power Delivery Adapter

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0839 · 34464a

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current/README.md) · [Board pattern](../../../board_pattern_power_converter_usb_pd/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R34 | R_1k2_0402 | 1 → Net-(D3-A), 2 → VBUS | Only D3 and R34 share Net-(D3-A) | [B10](../../../functional_block_indicator_status_power/example/example_0382/README.md) |
| R28 | R_2k2_0402 | 1 → Net-(D4-A), 2 → +12V | Only D4 and R28 share Net-(D4-A) | [B10](../../../functional_block_indicator_status_power/example/example_0382/README.md) |
| R25 | R_470R_0402 | 1 → Net-(D6-A), 2 → +5V | Only D6 and R25 share Net-(D6-A) | [B11](../../../functional_block_indicator_status/example/example_0431/README.md) |
| R26 | R_470_0402 | 1 → Net-(D7-A), 2 → +5V | Only D7 and R26 share Net-(D7-A) | [B11](../../../functional_block_indicator_status/example/example_0431/README.md) |
| R29 | R_470_0402 | 1 → Net-(D8-A), 2 → +5V | Only D8 and R29 share Net-(D8-A) | [B10](../../../functional_block_indicator_status_power/example/example_0382/README.md) |
| R30 | R_220R_0402 | 1 → Net-(D9-A), 2 → +3V3 | Only D9 and R30 share Net-(D9-A) | [B10](../../../functional_block_indicator_status_power/example/example_0382/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
