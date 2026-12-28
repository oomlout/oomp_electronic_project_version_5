<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit Si5351 A

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0584 · ef6f1a

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_si5351_a_clock_generator_breakout_pcb_adafruit_si5351_a_current/README.md) · [Board pattern](../../../board_pattern_clock_generator_i2c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_si5351_a_clock_generator_breakout_pcb_adafruit_si5351_a_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10µF | 1 → VDD, 2 → GND | Recorded association with U2 at OUT on VDD | [B3](../../../functional_block_power_supply_linear_regulator_rt9193/example/example_0008/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
