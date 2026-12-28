<!-- atlas-category:start -->
# Output bypass capacitor · Metro Mini

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0411 · ab207e

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0023/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | 1 → GND, 2 → 3.3V | Recorded association with U4 at OUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0021/README.md) |
| C8 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at OUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0021/README.md) |
| C2 | 10uF | 1 → GND, 2 → +5V | Recorded association with U1 at OUT on +5V | [B5](../../../functional_block_power_supply_linear_regulator_mic522550/example/example_0003/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
