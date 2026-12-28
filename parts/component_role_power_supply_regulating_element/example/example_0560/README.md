<!-- atlas-category:start -->
# Regulating element · Adafruit 1.3 128x64 OLED Original

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0560 · af6edc

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_3inch_128x64_mono_oled_pcb_adafruit_1_3_128x64_oled_original_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi_i2c/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_3inch_128x64_mono_oled_pcb_adafruit_1_3_128x64_oled_original_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | VREG_SOT23-5 | 1 → VIN, 2 → GND, 3 → VIN, 5 → 3.3V | Primary device in power supply/linear regulator | [B5](../../../functional_block_power_supply_linear_regulator/example/example_0020/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
