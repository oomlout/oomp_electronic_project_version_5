<!-- atlas-category:start -->
# Input bypass capacitor · Adafruit GP8403 Breakout Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0292 · 7f8f78

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_adafruit_gp8403_breakout_board_pcb_adafruit_gp8403_breakout_board_current/README.md) · [Board pattern](../../../board_pattern_analog_converter_dac_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_gp8403_breakout_board_pcb_adafruit_gp8403_breakout_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U3 at VIN on VCC | [B2](../../../functional_block_power_supply_switching_converter_boost_tps61040/example/example_0001/README.md) |
| C2 | 10uF | 1 → VCC, 2 → GND | Recorded association with U3 at VIN on VCC | [B2](../../../functional_block_power_supply_switching_converter_boost_tps61040/example/example_0001/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
