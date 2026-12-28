<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit Neo Trellis M4

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0275 · 726526

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_neo_trellis_m4_pcb_and_enclosure_adafruit_neo_trellis_m4_current/README.md) · [Board pattern](../../../board_pattern_controller_keypad/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_neo_trellis_m4_pcb_and_enclosure_adafruit_neo_trellis_m4_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at OUT on 3.3V | [B38](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0033/README.md) |
| C11 | 10µF | 1 → 3.3V, 2 → GND | Recorded association with U1 at OUT on 3.3V | [B38](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0033/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
