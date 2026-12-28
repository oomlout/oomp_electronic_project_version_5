<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit TLV320 DAC3100 I2 S DAC

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0411 · d9dc20

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_tlv320_dac3100_i2_s_dac_pcb_adafruit_tlv320_dac3100_i2_s_dac_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0043/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_tlv320_dac3100_i2_s_dac_pcb_adafruit_tlv320_dac3100_i2_s_dac_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R8 | 10k | 1 → SDA, 2 → 3.3V | Direct pull-up to 3.3V | [B3](../../../functional_block_communication_i2c_pullups/example/example_0074/README.md) |
| R9 | 10k | 1 → SCL, 2 → 3.3V | Direct pull-up to 3.3V | [B3](../../../functional_block_communication_i2c_pullups/example/example_0074/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
