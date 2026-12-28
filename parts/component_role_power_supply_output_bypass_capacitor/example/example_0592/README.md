<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit Mag Tag 2.9in

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0592 · f32d71

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_mag_tag_pcbs_adafruit_mag_tag_2_9in_current/README.md) · [Board pattern](../../../board_pattern_display_e_paper/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_mag_tag_pcbs_adafruit_mag_tag_2_9in_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C13 | 10µF | 1 → 3.3V, 2 → GND | Recorded association with U4 at OUT on 3.3V | [B11](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0065/README.md) |
| C4 | 10µF | 1 → 3.3V, 2 → GND | Recorded association with U4 at OUT on 3.3V | [B11](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0065/README.md) |
| C5 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at OUT on 3.3V | [B11](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0065/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
