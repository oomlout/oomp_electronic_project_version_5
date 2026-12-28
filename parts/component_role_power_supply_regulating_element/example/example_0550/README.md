<!-- atlas-category:start -->
# Regulating element · Adafruit Feather M4 Express CAN

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0550 · abf90f

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_m4_can_pcb_adafruit_feather_m4_express_can_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0017/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_m4_can_pcb_adafruit_feather_m4_express_can_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC3 | AP3602 | 1 → 5.0V, 2 → GND, 3 → BOOST_EN, 4 → Net-(IC3-C-), 5 → VHI, 6 → Net-(IC3-C+) | Primary device in power supply/charge pump | [B40](../../../functional_block_power_supply_charge_pump/example/example_0014/README.md) |
| U2 | AP2112-3.3 | 1 → VHI, 2 → GND, 3 → EN, 5 → +3V3 | Primary device in power supply/linear regulator/ap2112 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0033/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
