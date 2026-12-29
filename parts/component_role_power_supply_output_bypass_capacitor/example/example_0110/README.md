<!-- atlas-category:start -->
# Output bypass capacitor · CCS811

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0110 · 2b98c6

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ccs811_breakout_pcb_ccs811_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_air_quality/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ccs811_breakout_pcb_ccs811_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at OUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0005/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
