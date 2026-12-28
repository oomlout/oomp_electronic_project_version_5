<!-- atlas-category:start -->
# Regulating element · Adafruit GP8403 Breakout Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0398 · 7f8f78

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_gp8403_breakout_board_pcb_adafruit_gp8403_breakout_board_current/README.md) · [Board pattern](../../../board_pattern_analog_converter_dac_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_gp8403_breakout_board_pcb_adafruit_gp8403_breakout_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | TPS61040 | 1 → Net-(L1-2), 2 → GND, 3 → Net-(U3-FB), 4 → VCC, 5 → VCC | Primary device in power supply/switching converter/boost/tps61040 | [B2](../../../functional_block_power_supply_switching_converter_boost_tps61040/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
