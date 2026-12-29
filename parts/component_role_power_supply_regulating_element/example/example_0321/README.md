<!-- atlas-category:start -->
# Regulating element · Adafruit bq25185 with 5 V Boost Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0321 · 6839c7

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bq25185_with_5_v_boost_pcb_adafruit_bq25185_with_5_v_boost_breakout_current/README.md) · [Board pattern](../../../board_pattern_power_battery_charger/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bq25185_with_5_v_boost_pcb_adafruit_bq25185_with_5_v_boost_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | TPS61023 | 1 → FB, 2 → EN, 3 → V+, 4 → GND, 5 → SW, 6 → +5V | Primary device in power supply/switching converter/boost/tps61023 | [B2](../../../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0002/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
