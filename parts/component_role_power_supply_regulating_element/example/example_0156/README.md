<!-- atlas-category:start -->
# Regulating element · Monochron Ratt

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0156 · 31474c

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_monochron_monochron_ratt_current/README.md) · [Board pattern](../../../board_pattern_display_parallel/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_monochron_monochron_ratt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC2 | 78L05Z | 1 → VCC, 2 → GND, 3 → +9V | Primary device in power supply/linear regulator/lm78l05 | [B8](../../../functional_block_power_supply_linear_regulator_lm78l05/example/example_0001/README.md) |
| IC2'0 | 7805T | 1 → +9V, 2 → GND, 3 → VCC | Primary device in power supply/linear regulator/lm7805 | [B7](../../../functional_block_power_supply_linear_regulator_lm7805/example/example_0002/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
