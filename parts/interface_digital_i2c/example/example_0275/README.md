<!-- atlas-category:start -->
# I²C · Adafruit PCM5122 I2 S DAC

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0275 · 416d50

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pcm5122_i2_s_dac_pcb_adafruit_pcm5122_i2_s_dac_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0015/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pcm5122_i2_s_dac_pcb_adafruit_pcm5122_i2_s_dac_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 35.56 × 22.9235 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | HEADER-1X1070MIL | 6 → SDA/MOSI, 7 → SCL/SCK | Signal names on the same connector | [B9](../../../functional_block_connector_header/example/example_0372/README.md) |
| R3 | 10K | 7 → SCL/SCK, 8 → SDA/MOSI | Signal names on the same device | [B5](../../../functional_block_configuration_resistor_network/example/example_0082/README.md) |
| U1 | PCM5122 | 11 → SDA/MOSI, 12 → SCL/SCK | Signal names on the same device | [B1](../../../functional_block_audio_dac/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit PCM5122 I2 S DAC](summary.svg)](summary.svg)
<!-- atlas-category:end -->
