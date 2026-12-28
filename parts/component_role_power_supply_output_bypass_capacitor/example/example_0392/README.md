<!-- atlas-category:start -->
# Output bypass capacitor · buspirate5_hardware

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0392 · a452a8

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_dangerousprototypes_buspirate5_hardware_5_rev10a/README.md) · [Board pattern](../../../board_pattern_interface_bus_analyzer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_dangerousprototypes_buspirate5_hardware_5_rev10a/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C402 | 4.7uF | 1 → +3V3, 2 → GND | Recorded association with U401 at VOUT on +3V3 | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0029/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
