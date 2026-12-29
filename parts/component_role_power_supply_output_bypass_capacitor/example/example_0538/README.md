<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit QT 5 3 V Shifter

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0538 · de6f60

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_qt_5_3_v_shifter_pcb_adafruit_qt_5_3_v_shifter_current/README.md) · [Board pattern](../../../board_pattern_interface_level_translation/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_qt_5_3_v_shifter_pcb_adafruit_qt_5_3_v_shifter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B6](../../../functional_block_power_supply_linear_regulator/example/example_0025/README.md) |
| C3 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B6](../../../functional_block_power_supply_linear_regulator/example/example_0025/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
