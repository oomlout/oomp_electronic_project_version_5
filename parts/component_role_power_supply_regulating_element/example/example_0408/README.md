<!-- atlas-category:start -->
# Regulating element · Arduino Fio

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0408 · 82f4ff

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_fio_v3_arduino_fio_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0015/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_fio_v3_arduino_fio_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U6 | MIC5219-3.3 | 1 → RAW, 2 → GND, 3 → RAW, 5 → 3.3V | Primary device in power supply/linear regulator/mic521933 | [B12](../../../functional_block_power_supply_linear_regulator_mic521933/example/example_0003/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
