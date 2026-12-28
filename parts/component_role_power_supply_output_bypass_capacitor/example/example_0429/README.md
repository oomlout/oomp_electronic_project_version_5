<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit 1.3 128x64 OLED Original

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0429 · af6edc

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_3inch_128x64_mono_oled_pcb_adafruit_1_3_128x64_oled_original_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi_i2c/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_3inch_128x64_mono_oled_pcb_adafruit_1_3_128x64_oled_original_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B5](../../../functional_block_power_supply_linear_regulator/example/example_0020/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
