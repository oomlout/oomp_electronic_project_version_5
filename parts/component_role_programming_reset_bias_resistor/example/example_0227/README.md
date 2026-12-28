<!-- atlas-category:start -->
# Reset bias resistor · Adafruit Feather ESP32 S2rse TFT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0227 · a2d62c

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_esp32_s2_reverse_tft_feather_pcb_adafruit_feather_esp32_s2rse_tft_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0016/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_esp32_s2_reverse_tft_feather_pcb_adafruit_feather_esp32_s2rse_tft_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → RESET, 2 → 3.3V | Reset connected to 3.3V | [B38](../../../functional_block_programming_reset_bias/example/example_0047/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
