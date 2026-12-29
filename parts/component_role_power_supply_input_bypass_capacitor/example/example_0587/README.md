<!-- atlas-category:start -->
# Input bypass capacitor · PoE to USB-C PD adapter

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0587 · 2579e6

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/README.md) · [Board pattern](../../../board_pattern_power_converter_usb_pd/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | C_4u7_1210_100V | 1 → GND, 2 → +28V | Recorded association with U2 at VIN on +28V | [B4](../../../functional_block_power_supply_switching_converter_buck/example/example_0008/README.md) |
| C4 | C_4u7_1210_100V | 1 → GND, 2 → +28V | Recorded association with U2 at VIN on +28V | [B4](../../../functional_block_power_supply_switching_converter_buck/example/example_0008/README.md) |
| C5 | C_4u7_1210_100V | 1 → GND, 2 → +28V | Recorded association with U2 at VIN on +28V | [B4](../../../functional_block_power_supply_switching_converter_buck/example/example_0008/README.md) |
| C6 | C_100n_0402 | 1 → GND, 2 → +28V | Recorded association with U2 at VIN on +28V | [B4](../../../functional_block_power_supply_switching_converter_buck/example/example_0008/README.md) |
| C17 | C_4u7_1210_100V | 1 → GND, 2 → +28V | Recorded association with U7 at VIN on +28V | [B5](../../../functional_block_power_supply_switching_converter_buck/example/example_0009/README.md) |
| C18 | C_4u7_1210_100V | 1 → GND, 2 → +28V | Recorded association with U7 at VIN on +28V | [B5](../../../functional_block_power_supply_switching_converter_buck/example/example_0009/README.md) |
| C19 | C_4u7_1210_100V | 1 → GND, 2 → +28V | Recorded association with U7 at VIN on +28V | [B5](../../../functional_block_power_supply_switching_converter_buck/example/example_0009/README.md) |
| C20 | C_100n_0402 | 1 → GND, 2 → +28V | Recorded association with U7 at VIN on +28V | [B5](../../../functional_block_power_supply_switching_converter_buck/example/example_0009/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
