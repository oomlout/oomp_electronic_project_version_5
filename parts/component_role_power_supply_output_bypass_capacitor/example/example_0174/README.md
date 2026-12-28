<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit Metro M7 i MX RT1011 with Air Lift

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0174 · 44a5cf

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_m7_with_air_lift_pcb_adafruit_metro_m7_i_mx_rt1011_with_air_lift_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_m7_with_air_lift_pcb_adafruit_metro_m7_i_mx_rt1011_with_air_lift_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | 1 → GND, 2 → 3.3V | Recorded association with U2 at OUT on 3.3V | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0020/README.md) |
| C44 | 1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0020/README.md) |
| C53 | 0.22uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0020/README.md) |
| C54 | 1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0020/README.md) |
| C6 | 0.1uF | 1 → GND, 2 → 3.3V | Recorded association with U2 at OUT on 3.3V | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0020/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
