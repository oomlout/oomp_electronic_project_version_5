<!-- atlas-category:start -->
# Regulating element · Menta

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0535 · a8a860

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_menta_pcb_menta_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0022/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_menta_pcb_menta_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC2 | MCP1700INLINE | 1 → GND, 2 → +5V, 3 → +3V3 | Primary device in power supply/linear regulator/mcp1700 | [B6](../../../functional_block_power_supply_linear_regulator_mcp1700/example/example_0002/README.md) |
| IC3 | 7805T | 1 → +9V, 2 → GND, 3 → N$5 | Primary device in power supply/linear regulator/7805 | [B5](../../../functional_block_power_supply_linear_regulator_7805/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
