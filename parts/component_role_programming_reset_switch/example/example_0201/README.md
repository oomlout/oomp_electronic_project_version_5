<!-- atlas-category:start -->
# Reset switch · Adafruit Feather ESP32 S2rse TFT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0201 · a2d62c

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_esp32_s2_reverse_tft_feather_pcb_adafruit_feather_esp32_s2rse_tft_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0016/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_esp32_s2_reverse_tft_feather_pcb_adafruit_feather_esp32_s2rse_tft_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SW2 | KMR2 | A → GND, B → RESET, A' → GND, B' → RESET | Switch connects reset to GND | [B30](../../../functional_block_input_switch/example/example_0259/README.md) |
| SW4 | KMR2 | A → GND, B → RESET, A' → GND, B' → RESET | Switch connects reset to GND | [B32](../../../functional_block_input_switch/example/example_0261/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
