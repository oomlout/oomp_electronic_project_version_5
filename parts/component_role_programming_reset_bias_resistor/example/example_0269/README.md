<!-- atlas-category:start -->
# Reset bias resistor · Adafruit 128x32 Pi OLED

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0269 · b5eb6b

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_oled_128x32_pcb_adafruit_128x32_pi_oled_current/README.md) · [Board pattern](../../../board_pattern_display_breakout/example/example_0021/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_oled_128x32_pcb_adafruit_128x32_pi_oled_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 10K | 1 → ~{OLED_RST}, 2 → 3.3V | Reset connected to 3.3V | [B2](../../../functional_block_control_reset/example/example_0003/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
