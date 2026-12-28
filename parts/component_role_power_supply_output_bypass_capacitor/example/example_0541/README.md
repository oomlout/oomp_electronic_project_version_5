<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit 1.69in 280x240 Round Rectangle TFT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0541 · e01f0b

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_69in_280x240_round_rectangle_tft_pcb_adafruit_1_69in_280x240_round_rectangle_tft_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0031/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_69in_280x240_round_rectangle_tft_pcb_adafruit_1_69in_280x240_round_rectangle_tft_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 10uF | 1 → +3V3, 2 → GND | Recorded association with IC2 at VOUT on +3V3 | [B4](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0043/README.md) |
| C5 | 0.1uF | 1 → +3V3, 2 → GND | Recorded association with IC2 at VOUT on +3V3 | [B4](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0043/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
