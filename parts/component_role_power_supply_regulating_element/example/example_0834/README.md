<!-- atlas-category:start -->
# Regulating element · USB-C Power Delivery Adapter

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0834 · 34464a

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current/README.md) · [Board pattern](../../../board_pattern_power_converter_usb_pd/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | SIC477ED-T1-GE3 | 1 → Net-(U2-V_{CIN}), 2 → Net-(U2-P_{GOOD}), 3 → Net-(U2-EN), 4 → Net-(U2-BOOT), 5 → Net-(R14-Pad2), 6 → Net-(R14-Pad2), 7 → Net-(U2-V_{CIN}), 8 → Net-(U2-V_{CIN}), 9 → GND, 10 → GND, 11 → GND, 12 → Net-(L1-Pad1), 13 → Net-(L1-Pad1), 14 → Net-(L1-Pad1), 16 → /DC-DC Converters/VDRV_12V_DCDC, 17 → GND, 19 → /DC-DC Converters/12V_SS, 20 → Net-(U2-V_{SNS}), 21 → Net-(R16-Pad1), 22 → Net-(U2-V_{FB}), 23 → GND, 24 → /DC-DC Converters/12V_FSW, 25 → /DC-DC Converters/12V_ILIM, 26 → /DC-DC Converters/VDD_12V_DCDC, 27 → /DC-DC Converters/12V_MODE, 28 → GND | Primary device in power supply/switching converter/buck | [B5](../../../functional_block_power_supply_switching_converter_buck/example/example_0003/README.md) |
| U3 | AP62301Z6-7 | 1 → +12V, 2 → Net-(U3-SW), 3 → GND, 4 → Net-(U3-BST), 5 → Net-(U3-EN), 6 → Net-(U3-FB) | Primary device in power supply/switching converter/buck | [B6](../../../functional_block_power_supply_switching_converter_buck/example/example_0004/README.md) |
| U4 | AP62301Z6-7 | 1 → +12V, 2 → Net-(U4-SW), 3 → GND, 4 → Net-(U4-BST), 5 → Net-(U4-EN), 6 → Net-(U4-FB) | Primary device in power supply/switching converter/buck | [B7](../../../functional_block_power_supply_switching_converter_buck/example/example_0005/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
