<!-- atlas-category:start -->
# Input bypass capacitor · Adafruit Metro M4 Express

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0253 · 6e5c66

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_m4_express_pcb_adafruit_metro_m4_express_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_m4_express_pcb_adafruit_metro_m4_express_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 0.1uF | 1 → GND, 2 → +5V | Recorded association with U2 at IN on +5V | [B5](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0032/README.md) |
| C12 | 0.1uF | 1 → VIN, 2 → GND | Inferred association with U1 at IN on VIN | [B4](../../../functional_block_power_supply_linear_regulator/example/example_0024/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
