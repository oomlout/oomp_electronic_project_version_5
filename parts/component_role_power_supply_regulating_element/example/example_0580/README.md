<!-- atlas-category:start -->
# Regulating element · Adafruit HUZZAH ESP8266 Basic Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0580 · b5d738

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_huzzah_esp8266_basic_breakout_pcb_adafruit_huzzah_esp8266_basic_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp8266/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_huzzah_esp8266_basic_breakout_pcb_adafruit_huzzah_esp8266_basic_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | SPX3819 | 1 → Net-(U1-IN), 2 → GND, 3 → LDO_EN, 5 → 3.3V | Primary device in power supply/linear regulator/spx3819 | [B5](../../../functional_block_power_supply_linear_regulator_spx3819/example/example_0003/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
