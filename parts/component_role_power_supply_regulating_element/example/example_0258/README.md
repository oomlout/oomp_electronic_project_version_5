<!-- atlas-category:start -->
# Regulating element · Adafruit TFP401 to 40pin TFT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0258 · 4f78bc

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_tfp401_hdmi_to_40_pin_tft_pcb_adafruit_tfp401_to_40pin_tft_current/README.md) · [Board pattern](../../../board_pattern_display_hdmi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_tfp401_hdmi_to_40_pin_tft_pcb_adafruit_tfp401_to_40pin_tft_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | LT1117(3V3) | 1 → GND, 2 → VDD, 3 → VIN, 4 → VDD | Primary device in power supply/linear regulator/lt1117 | [B9](../../../functional_block_power_supply_linear_regulator_lt1117/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
