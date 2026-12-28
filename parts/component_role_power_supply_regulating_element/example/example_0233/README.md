<!-- atlas-category:start -->
# Regulating element · Adafruit Grayscale 1.5 inch 128x128 OLED

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0233 · 480c7c

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_grayscale_1_5_inch_128x128_oled_pcb_adafruit_grayscale_1_5_inch_128x128_oled_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi_i2c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_grayscale_1_5_inch_128x128_oled_pcb_adafruit_grayscale_1_5_inch_128x128_oled_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | AP2112K-3.3 | 1 → VCC, 2 → GND, 3 → VCC, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112k | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0027/README.md) |
| U3 | FAN5331SX | 1 → Net-(L1-2), 2 → GND, 3 → Net-(U3-FB), 4 → VCC, 5 → VCC | Primary device in power supply/switching converter/boost | [B2](../../../functional_block_power_supply_switching_converter_boost/example/example_0003/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
