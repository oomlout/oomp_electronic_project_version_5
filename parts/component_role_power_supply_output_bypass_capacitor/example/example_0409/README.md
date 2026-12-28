<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit Metro ESP32 S2

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0409 · aa550e

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_esp32_s2_pcb_adafruit_metro_esp32_s2_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_esp32_s2_pcb_adafruit_metro_esp32_s2_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | 1 → GND, 2 → +5V | Recorded association with U1 at OUT on +5V | [B8](../../../functional_block_power_supply_linear_regulator/example/example_0019/README.md) |
| C13 | 10µF | 1 → 3.3V, 2 → GND | Recorded association with U4 at OUT on 3.3V | [B9](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0032/README.md) |
| C4 | 10µF | 1 → 3.3V, 2 → GND | Recorded association with U4 at OUT on 3.3V | [B9](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0032/README.md) |
| C5 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at OUT on 3.3V | [B9](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0032/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
