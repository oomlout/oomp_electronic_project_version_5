<!-- atlas-category:start -->
# Regulating element · Sat Uplink

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0260 · 501c71

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_run_spot_run_sat_uplink_current/README.md) · [Board pattern](../../../board_pattern_host_shield_arduino_satellite/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_run_spot_run_sat_uplink_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | MIC5219-3.3 | 1 → 5V, 2 → GND, 3 → PWRCTL, 4 → Net-(U1-BP), 5 → 3.3V | Primary device in power supply/linear regulator/mic521933 | [B7](../../../functional_block_power_supply_linear_regulator_mic521933/example/example_0001/README.md) |
| U2 | AP7311-1.8 | 1 → 3.3V, 2 → GND, 3 → 3.3V, 5 → 1.8V-GPS | Primary device in power supply/linear regulator/ap7311 | [B3](../../../functional_block_power_supply_linear_regulator_ap7311/example/example_0001/README.md) |
| U6 | MIC5219-3.0 | 1 → 5V, 2 → GND, 3 → PWRCTL, 4 → Net-(U6-BP), 5 → 3V-GPS | Primary device in power supply/linear regulator/mic521930 | [B1](../../../functional_block_power_supply_linear_regulator_mic521930/example/example_0001/README.md) |
| U7 | MIC5219-3.0 | 1 → 5V, 2 → GND, 3 → PWRCTL, 4 → Net-(U7-BP), 5 → 3V-PIC | Primary device in power supply/linear regulator/mic521930 | [B2](../../../functional_block_power_supply_linear_regulator_mic521930/example/example_0002/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
