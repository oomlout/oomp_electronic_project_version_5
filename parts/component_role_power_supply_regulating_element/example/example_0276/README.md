<!-- atlas-category:start -->
# Regulating element · UBW32 MX460

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0276 · 5877c0

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_ubw32_hardware_ubw32_mx460_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_pic32/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ubw32_hardware_ubw32_mx460_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | 3.3V | 1 → Net-(U2-ADJ), 2 → 3.3V, 3 → 5V | Primary device in power supply/linear regulator | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0069/README.md) |
| U3 | 5V | 1 → Net-(U3-ADJ), 2 → 5V_ALT, 3 → VIN_RAW | Primary device in power supply/linear regulator | [B10](../../../functional_block_power_supply_linear_regulator/example/example_0070/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
