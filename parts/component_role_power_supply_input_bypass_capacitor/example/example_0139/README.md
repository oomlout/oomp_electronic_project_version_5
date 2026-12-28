<!-- atlas-category:start -->
# Input bypass capacitor · Metro THM+LDO

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0139 · 3a104c

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C12 | 0.1uF | 1 → VIN, 2 → GND | Recorded association with U1 at IN on VIN | [B6](../../../functional_block_power_supply_linear_regulator/example/example_0006/README.md) |
| C2 | 0.1uF | 1 → GND, 2 → +5V | Recorded association with U2 at IN on +5V | [B7](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0007/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
