<!-- atlas-category:start -->
# Input bypass capacitor · Adafruit TS3 USB30 USB 1 to 2 Switch

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0288 · 7c4382

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ts3_usb30_pcb_adafruit_ts3_usb30_usb_1_to_2_switch_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_switch/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ts3_usb30_pcb_adafruit_ts3_usb30_usb_1_to_2_switch_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | 1 → VBUS, 2 → GND | Recorded association with U2 at IN on VBUS | [B2](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0015/README.md) |
| C4 | 10uF | 1 → VBUS, 2 → GND | Recorded association with U2 at IN on VBUS | [B2](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0015/README.md) |
| C7 | 0.1uF | 1 → VBUS, 2 → GND | Recorded association with U2 at IN on VBUS | [B2](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0015/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
