<!-- atlas-category:start -->
# Input bypass capacitor · Adafruit Ultimate GPS USB Micro B

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0111 · 300ec9

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_micro_b_current/README.md) · [Board pattern](../../../board_pattern_gnss_usb/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_micro_b_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | 1 → VBUS, 2 → GND | Recorded association with U2 at IN on VBUS | [B5](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0019/README.md) |
| C7 | 0.1uF | 1 → VBUS, 2 → GND | Recorded association with U2 at IN on VBUS | [B5](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0019/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
