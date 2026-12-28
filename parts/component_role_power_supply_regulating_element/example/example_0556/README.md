<!-- atlas-category:start -->
# Regulating element · Adafruit 1.5 128x128 RGB OLED

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0556 · aea37d

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_5inch_color_oled_pcb_adafruit_1_5_128x128_rgb_oled_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0027/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_5inch_color_oled_pcb_adafruit_1_5_128x128_rgb_oled_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | MIC5225-3.3v | 1 → VIN, 2 → GND, 3 → VIN, 5 → 3.3V | Primary device in power supply/linear regulator/mic5225 | [B4](../../../functional_block_power_supply_linear_regulator_mic5225/example/example_0022/README.md) |
| U3 | FAN5331SX | 1 → N$5, 2 → GND, 3 → N$8, 4 → 3.3V, 5 → 3.3V | Primary device in power supply/switching converter/boost | [B3](../../../functional_block_power_supply_switching_converter_boost/example/example_0006/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
