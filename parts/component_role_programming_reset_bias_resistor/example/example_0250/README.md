<!-- atlas-category:start -->
# Reset bias resistor · Adafruit 1.3 128x64 OLED Original

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0250 · af6edc

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_3inch_128x64_mono_oled_pcb_adafruit_1_3_128x64_oled_original_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi_i2c/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_3inch_128x64_mono_oled_pcb_adafruit_1_3_128x64_oled_original_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 10K | 1 → RST_3.3V, 2 → 3.3V | Reset connected to 3.3V | [B7](../../../functional_block_analog_rail_bias/example/example_0166/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
