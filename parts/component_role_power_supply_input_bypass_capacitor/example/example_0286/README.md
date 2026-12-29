<!-- atlas-category:start -->
# Input bypass capacitor · Adafruit 2.7in Sharp Memory Display

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0286 · 7b6d64

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_adafruit_sharp_memory_display_pcbs_adafruit_2_7in_sharp_memory_display_current/README.md) · [Board pattern](../../../board_pattern_display_memory_lcd/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_sharp_memory_display_pcbs_adafruit_2_7in_sharp_memory_display_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C7 | 10uF | 1 → VIN, 2 → GND | Recorded association with IC2 at VIN on VIN | [B2](../../../functional_block_power_supply_charge_pump/example/example_0009/README.md) |
| C4 | 10µF | 1 → VIN, 2 → GND | Recorded association with U2 at IN on VIN | [B4](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0034/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
