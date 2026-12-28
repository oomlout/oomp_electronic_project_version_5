<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit TLV320 DAC3100 I2 S DAC

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0522 · d9dc20

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_tlv320_dac3100_i2_s_dac_pcb_adafruit_tlv320_dac3100_i2_s_dac_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0043/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_tlv320_dac3100_i2_s_dac_pcb_adafruit_tlv320_dac3100_i2_s_dac_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C15 | 0.1uF | 1 → 1.8V, 2 → AGND | Recorded association with U3 at OUT on 1.8V | [B4](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0023/README.md) |
| C4 | 10uF | 1 → 1.8V, 2 → AGND | Recorded association with U3 at OUT on 1.8V | [B4](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0023/README.md) |
| C12 | 10uF | 1 → 3.3V, 2 → AGND | Recorded association with U2 at OUT on 3.3V | [B5](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0001/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
