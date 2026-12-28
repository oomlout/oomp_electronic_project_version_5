<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit Fruit Jam

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0079 · 1eab69

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/README.md) · [Board pattern](../../../board_pattern_controller_computer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C18 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B12](../../../functional_block_power_supply_linear_regulator/example/example_0005/README.md) |
| C2 | 1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B12](../../../functional_block_power_supply_linear_regulator/example/example_0005/README.md) |
| C23 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B12](../../../functional_block_power_supply_linear_regulator/example/example_0005/README.md) |
| C34 | 0.1uF | 1 → 1.8V, 2 → GND | Recorded association with U5 at OUT on 1.8V | [B13](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0003/README.md) |
| C37 | 0.1uF | 1 → 1.8V, 2 → GND | Recorded association with U5 at OUT on 1.8V | [B13](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0003/README.md) |
| C45 | 10uF | 1 → 1.8V, 2 → GND | Recorded association with U5 at OUT on 1.8V | [B13](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0003/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
