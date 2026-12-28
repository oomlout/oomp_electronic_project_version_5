<!-- atlas-category:start -->
# Regulating element · Adafruit PCM510x I2 S DAC

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0080 · 16b84b

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pcm510x_i2_s_dac_pcb_adafruit_pcm510x_i2_s_dac_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pcm510x_i2_s_dac_pcb_adafruit_pcm510x_i2_s_dac_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | AP2127K-3.3 | 1 → VIN, 2 → AGND, 3 → VIN, 5 → 3.3V | Primary device in power supply/linear regulator/ap2127 | [B3](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
