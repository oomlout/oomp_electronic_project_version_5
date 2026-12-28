<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit ATtiny1616 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0617 · f98347

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_attinyx16_breakouts_pcb_adafruit_attiny1616_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0032/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_attinyx16_breakouts_pcb_adafruit_attiny1616_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at OUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0026/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
