<!-- atlas-category:start -->
# Input bypass capacitor · Adafruit High Voltage UPDI Friend

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0410 · b4da2b

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_adafruit_high_voltage_updi_friend_pcb_adafruit_high_voltage_updi_friend_current/README.md) · [Board pattern](../../../board_pattern_programming_updi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_high_voltage_updi_friend_pcb_adafruit_high_voltage_updi_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 10uF | 1 → VBUS, 2 → GND | Recorded association with U3 at VIN on VBUS | [B1](../../../functional_block_power_supply_switching_converter_boost_mt3608/example/example_0001/README.md) |
| C4 | 0.1uF | 1 → VBUS, 2 → GND | Recorded association with U2 at IN on VBUS | [B6](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0049/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
