<!-- atlas-category:start -->
# Regulating element · Adafruit PA1010 D Mini GPS

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0119 · 252cb3

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pa1010_d_mini_gps_pcb_adafruit_pa1010_d_mini_gps_current/README.md) · [Board pattern](../../../board_pattern_gnss_i2c_uart/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pa1010_d_mini_gps_pcb_adafruit_pa1010_d_mini_gps_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | AP2112K-3.3 | 1 → VCC, 2 → GND, 3 → VCC, 5 → Net-(FB1-P$1) | Primary device in power supply/linear regulator/ap2112k | [B4](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0009/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
