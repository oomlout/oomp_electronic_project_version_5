<!-- atlas-category:start -->
# Regulating element · Pioneer Kit Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0036 · 0cf8dd

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_pioneer_io_t_kit_shield_pioneer_kit_shield_current/README.md) · [Board pattern](../../../board_pattern_shield/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pioneer_io_t_kit_shield_pioneer_kit_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U5 | TPS62065 | 1 → GND, 2 → Net-(L1-1), 3 → GND, 4 → Net-(U5-FB), 5 → Net-(U5-AVIN), 6 → GND, 7 → Net-(U5-AVIN), 8 → Net-(U5-AVIN), PAD → GND | Primary device in power supply/switching converter/buck/tps62065 | [B2](../../../functional_block_power_supply_switching_converter_buck_tps62065/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
