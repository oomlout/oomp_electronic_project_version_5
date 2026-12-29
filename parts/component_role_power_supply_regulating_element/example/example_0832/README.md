<!-- atlas-category:start -->
# Regulating element · PoE to USB-C PD adapter

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0832 · 2579e6

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/README.md) · [Board pattern](../../../board_pattern_power_converter_usb_pd/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | LV14540DDAR | 1 → Net-(U2-BOOT), 2 → +28V, 3 → +28V, 4 → Net-(U2-RT), 5 → Net-(U2-FB), 6 → Net-(U2-SS), 7 → GND, 8 → Net-(D4-C), 9 → GND | Primary device in power supply/switching converter/buck | [B4](../../../functional_block_power_supply_switching_converter_buck/example/example_0008/README.md) |
| U7 | LV14540DDAR | 1 → Net-(U7-BOOT), 2 → +28V, 3 → +28V, 4 → Net-(U7-RT), 5 → Net-(U7-FB), 6 → Net-(U7-SS), 7 → GND, 8 → Net-(D5-C), 9 → GND | Primary device in power supply/switching converter/buck | [B5](../../../functional_block_power_supply_switching_converter_buck/example/example_0009/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
