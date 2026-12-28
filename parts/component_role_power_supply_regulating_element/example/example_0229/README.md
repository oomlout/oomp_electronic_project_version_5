<!-- atlas-category:start -->
# Regulating element · Metro THM+LDO CP2104

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0229 · 472399

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_cp2104_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_cp2104_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | NCP1117ST50T3G | 1 → GND, 2 → +5V, 3 → VIN, 4 → +5V | Primary device in power supply/linear regulator | [B6](../../../functional_block_power_supply_linear_regulator/example/example_0006/README.md) |
| U4 | AP2112-3.3 | 1 → +5V, 2 → GND, 3 → +5V, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0016/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
