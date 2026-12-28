<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit 1.9in 320x170 Color IPS TFT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0481 · c5c867

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_9in_320x170_color_ips_tft_pcb_adafruit_1_9in_320x170_color_ips_tft_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0030/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_9in_320x170_color_ips_tft_pcb_adafruit_1_9in_320x170_color_ips_tft_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → +3V3, 2 → GND | Recorded association with IC2 at VOUT on +3V3 | [B4](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0040/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
