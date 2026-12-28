<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit PCM510x I2 S DAC

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0064 · 16b84b

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pcm510x_i2_s_dac_pcb_adafruit_pcm510x_i2_s_dac_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pcm510x_i2_s_dac_pcb_adafruit_pcm510x_i2_s_dac_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C12 | 10uF | 1 → 3.3V, 2 → AGND | Recorded association with U2 at OUT on 3.3V | [B3](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0001/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
