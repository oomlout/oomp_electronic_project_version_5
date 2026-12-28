<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit 1.54in 240x240 TFT EYESPI

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0034 · 0b79b4

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_54_inch_240x240_tft_pcb_adafruit_1_54in_240x240_tft_eyespi_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_54_inch_240x240_tft_pcb_adafruit_1_54in_240x240_tft_eyespi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → +3V3, 2 → GND | Inferred association with U1 at VCC on +3V3 | [B9](../../../functional_block_level_translation_integrated_74hc4050/example/example_0024/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
