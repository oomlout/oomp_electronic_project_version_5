<!-- atlas-category:start -->
# Reset bias resistor · Adafruit 3.5 inch 480x320 Capacitive Touch Display

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0054 · 295755

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_3_5inch_tft_breakout_pcb_adafruit_3_5_inch_480x320_capacitive_touch_display_current/README.md) · [Board pattern](../../../board_pattern_display_parallel/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_3_5inch_tft_breakout_pcb_adafruit_3_5_inch_480x320_capacitive_touch_display_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 10K | 1 → LCD_RST_5V, 2 → VCC | Reset connected to VCC | [B11](../../../functional_block_analog_rail_bias/example/example_0124/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
