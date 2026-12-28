<!-- atlas-category:start -->
# Regulating element · Adafruit CAN Pal Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0228 · 468122

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_can_pal_pcb_adafruit_can_pal_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_can_pal_pcb_adafruit_can_pal_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC3 | AP3602 | 1 → 5.0V, 2 → GND, 3 → VCC, 4 → Net-(IC3-C-), 5 → VCC, 6 → Net-(IC3-C+) | Primary device in power supply/charge pump | [B2](../../../functional_block_power_supply_charge_pump/example/example_0005/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
