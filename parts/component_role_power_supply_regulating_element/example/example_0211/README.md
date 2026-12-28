<!-- atlas-category:start -->
# Regulating element · Adafruit 96x64 RGB OLED Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0211 · 41b8e9

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_96x64_rgb_oled_breakout_pcb_adafruit_96x64_rgb_oled_breakout_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0015/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_96x64_rgb_oled_breakout_pcb_adafruit_96x64_rgb_oled_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | MIC5225-3.3 | 1 → V+, 2 → GND, 3 → V+, 5 → 3.3V | Primary device in power supply/linear regulator/mic5225 | [B3](../../../functional_block_power_supply_linear_regulator_mic5225/example/example_0010/README.md) |
| U1 | FAN5331SX | 1 → Net-(L1-2), 2 → GND, 3 → Net-(C2-P$2), 4 → V+, 5 → V+ | Primary device in power supply/switching converter/boost | [B2](../../../functional_block_power_supply_switching_converter_boost/example/example_0002/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
