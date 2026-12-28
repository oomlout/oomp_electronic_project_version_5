<!-- atlas-category:start -->
# Regulating element · Adafruit ESP32 Huzzah Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0502 · 9f97d4

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_esp32_huzzah_breakout_pcb_adafruit_esp32_huzzah_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_esp32_huzzah_breakout_pcb_adafruit_esp32_huzzah_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | AP2112-3.3 | 1 → LDO_EN, 2 → GND, 3 → LDO_EN, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112 | [B5](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0031/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
