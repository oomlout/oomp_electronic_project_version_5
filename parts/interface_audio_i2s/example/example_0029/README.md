<!-- atlas-category:start -->
# I²S · Adafruit Feather RP2040 Prop Maker

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Audio](../../../interface_audio/README.md) / [I²S](../../README.md)

interface_audio_i2s · example_0029 · ef9673

Bit clock and word select frame digital audio. Check the data pin and clock source.

[Board overview](../../../oomp_project_github_adafruit_adafruit_rp2040_prop_maker_feather_pcb_adafruit_feather_rp2040_prop_maker_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_rp2040_prop_maker_feather_pcb_adafruit_feather_rp2040_prop_maker_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | RP2040_QFN56 | 28 → I2S_BCLK, 29 → I2S_LRCLK | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_rp2040/example/example_0016/README.md) |
| U4 | MAX98357A | 14 → I2S_LRCLK, 16 → I2S_BCLK | Signal names on the same device | [B32](../../../functional_block_audio_amplifier/example/example_0034/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²S on Adafruit Feather RP2040 Prop Maker](summary.svg)](summary.svg)
<!-- atlas-category:end -->
