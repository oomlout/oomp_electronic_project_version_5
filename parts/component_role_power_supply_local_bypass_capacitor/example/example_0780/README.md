<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit TLV320 DAC3100 I2 S DAC

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0780 · d9dc20

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_tlv320_dac3100_i2_s_dac_pcb_adafruit_tlv320_dac3100_i2_s_dac_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0043/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_tlv320_dac3100_i2_s_dac_pcb_adafruit_tlv320_dac3100_i2_s_dac_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C16 | 0.1uF | 1 → 1.8V, 2 → AGND | Inferred association with U1 at DVDD on 1.8V | [B1](../../../functional_block_audio_dac/example/example_0005/README.md) |
| C22 | 10uF | 1 → 3.3V, 2 → AGND | Inferred association with U1 at AVDD on 3.3V | [B1](../../../functional_block_audio_dac/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
