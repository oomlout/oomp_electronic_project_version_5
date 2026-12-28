<!-- atlas-category:start -->
# I²S · Adafruit Fruit Jam

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Audio](../../../interface_audio/README.md) / [I²S](../../README.md)

interface_audio_i2s · example_0004 · 1eab69

Bit clock and word select frame digital audio. Check the data pin and clock source.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/README.md) · [Board pattern](../../../board_pattern_controller_computer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 85.725 × 53.975 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U4 | TLV320DAC3100 | 6 → I2S_LRCLK, 7 → I2S_BCLK | Signal names on the same device | [B47](../../../functional_block_audio_dac/example/example_0002/README.md) |
| X4 | RP2350B | 27 → I2S_BCLK, 28 → I2S_LRCLK | Signal names on the same connector | [B11](../../../functional_block_controller_microcontroller_rp2350/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²S on Adafruit Fruit Jam](summary.svg)](summary.svg)
<!-- atlas-category:end -->
