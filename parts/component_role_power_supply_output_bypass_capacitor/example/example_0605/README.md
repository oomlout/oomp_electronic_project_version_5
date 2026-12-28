<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit Grand Central M4 Express

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0605 · f63960

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_grand_central_pcb_adafruit_grand_central_m4_express_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0019/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_grand_central_pcb_adafruit_grand_central_m4_express_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C11 | .1u | 1 → GND, 2 → 3.3V | Recorded association with U2 at OUT on 3.3V | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0068/README.md) |
| C13 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0068/README.md) |
| C3 | 10uF | 1 → GND, 2 → 3.3V | Recorded association with U2 at OUT on 3.3V | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0068/README.md) |
| C6 | .1u | 1 → GND, 2 → 3.3V | Recorded association with U2 at OUT on 3.3V | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0068/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
