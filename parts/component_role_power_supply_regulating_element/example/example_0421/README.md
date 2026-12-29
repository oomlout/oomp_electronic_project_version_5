<!-- atlas-category:start -->
# Regulating element · Adafruit RFM+Lo Ra Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0421 · 8702d6

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_rfm_lo_ra_radio_breakout_pcb_adafruit_rfm_lo_ra_breakout_current/README.md) · [Board pattern](../../../board_pattern_radio_lora/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_rfm_lo_ra_radio_breakout_pcb_adafruit_rfm_lo_ra_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | AP2112K-3.3 | 1 → VIN, 2 → GND, 3 → EN, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112k | [B1](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0035/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
