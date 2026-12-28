<!-- atlas-category:start -->
# Output bypass capacitor · Bluetooth Mate

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0167 · 426b34

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_bluetooth_mate_bluetooth_mate_current/README.md) · [Board pattern](../../../board_pattern_radio_bluetooth_uart/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_bluetooth_mate_bluetooth_mate_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | A → 3.3V, C → GND | Recorded association with U3 at OUT on 3.3V | [B5](../../../functional_block_power_supply_linear_regulator/example/example_0060/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
