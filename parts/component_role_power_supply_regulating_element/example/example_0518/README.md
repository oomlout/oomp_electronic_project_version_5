<!-- atlas-category:start -->
# Regulating element · buspirate5_hardware

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0518 · a452a8

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_dangerousprototypes_buspirate5_hardware_5_rev10a/README.md) · [Board pattern](../../../board_pattern_interface_bus_analyzer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_dangerousprototypes_buspirate5_hardware_5_rev10a/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U401 | ME6211A33PG-N | 1 → GND, 2 → +VUSB, 3 → +3V3 | Primary device in power supply/linear regulator | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0029/README.md) |
| U403 | AP2127 | 1 → VREG_VIN, 2 → GND, 3 → VREG_EN, 4 → Net-(U403-ADJ), 5 → VREG_OUT | Primary device in power supply/linear regulator | [B1](../../../functional_block_power_supply_linear_regulator/example/example_0028/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
