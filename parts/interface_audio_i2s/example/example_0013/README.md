<!-- atlas-category:start -->
# I²S · Adafruit Crickit HAT

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Audio](../../../interface_audio/README.md) / [I²S](../../README.md)

interface_audio_i2s · example_0013 · 5fda2a

Bit clock and word select frame digital audio. Check the data pin and clock source.

[Board overview](../../../oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_hat_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 56.5 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| RPI1 | RASPBERRYPI_BPLUS_HAT_SMTTHM_SLOTS | 12 → I2S_BCLK, 35 → I2S_LRCLK, S12 → I2S_BCLK, S35 → I2S_LRCLK | Signal names on the same connector | [B40](../../../functional_block_connector_header_raspberry_pi/example/example_0007/README.md) |
| U3 | MAX98357A | 14 → I2S_LRCLK, 16 → I2S_BCLK | Signal names on the same device | [B31](../../../functional_block_audio_amplifier/example/example_0013/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²S on Adafruit Crickit HAT](summary.svg)](summary.svg)
<!-- atlas-category:end -->
