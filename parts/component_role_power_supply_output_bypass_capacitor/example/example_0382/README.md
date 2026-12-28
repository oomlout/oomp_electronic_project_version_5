<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit ESP32 Huzzah Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0382 · 9f97d4

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_esp32_huzzah_breakout_pcb_adafruit_esp32_huzzah_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_esp32_huzzah_breakout_pcb_adafruit_esp32_huzzah_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at OUT on 3.3V | [B5](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0031/README.md) |
| C3 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at OUT on 3.3V | [B5](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0031/README.md) |
| C4 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at OUT on 3.3V | [B5](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0031/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
