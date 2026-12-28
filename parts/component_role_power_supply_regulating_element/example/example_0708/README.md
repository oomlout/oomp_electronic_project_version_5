<!-- atlas-category:start -->
# Regulating element · Adafruit STEMMA QT Booster Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0708 · df79ad

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_qt_3_v_to_5_v_level_booster_pcb_adafruit_stemma_qt_booster_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c/example/example_0018/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_qt_3_v_to_5_v_level_booster_pcb_adafruit_stemma_qt_booster_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | AP3602/RT9361 | 1 → 5.0V, 2 → GND, 3 → VCC, 4 → Net-(IC1-C-), 5 → VCC, 6 → Net-(IC1-C+) | Primary device in power supply/charge pump | [B1](../../../functional_block_power_supply_charge_pump/example/example_0017/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
