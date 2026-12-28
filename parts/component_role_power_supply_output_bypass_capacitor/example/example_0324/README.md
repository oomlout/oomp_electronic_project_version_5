<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit MEMENTO Camera Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0324 · 85c8a3

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_memento_pcb_adafruit_memento_camera_board_current/README.md) · [Board pattern](../../../board_pattern_camera_digital/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_memento_pcb_adafruit_memento_camera_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C33 | 10uF | 1 → 1.5V, 2 → GND | Recorded association with U5 at OUT on 1.5V | [B11](../../../functional_block_power_supply_linear_regulator/example/example_0010/README.md) |
| C29 | 10uF | 1 → 2.8V, 2 → GND | Recorded association with U1 at OUT on 2.8V | [B12](../../../functional_block_power_supply_linear_regulator/example/example_0011/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
