<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit bq25185 with 5 V Boost Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0246 · 6839c7

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bq25185_with_5_v_boost_pcb_adafruit_bq25185_with_5_v_boost_breakout_current/README.md) · [Board pattern](../../../board_pattern_power_battery_charger/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bq25185_with_5_v_boost_pcb_adafruit_bq25185_with_5_v_boost_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 22uF | 1 → +5V, 2 → GND | Recorded association with IC1 at VOUT on +5V | [B2](../../../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0002/README.md) |
| C2 | 22uF | 1 → +5V, 2 → GND | Recorded association with IC1 at VOUT on +5V | [B2](../../../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0002/README.md) |
| C3 | 22uF | 1 → +5V, 2 → GND | Recorded association with IC1 at VOUT on +5V | [B2](../../../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0002/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
