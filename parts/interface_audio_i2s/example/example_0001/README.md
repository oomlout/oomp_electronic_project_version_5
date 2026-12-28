<!-- atlas-category:start -->
# I²S · Adafruit E Ink Bonnet for Raspberry Pi

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Audio](../../../interface_audio/README.md) / [I²S](../../README.md)

interface_audio_i2s · example_0001 · 0b993b

Bit clock and word select frame digital audio. Check the data pin and clock source.

[Board overview](../../../oomp_project_github_adafruit_adafruit_e_ink_bonnet_for_raspberry_pi_pcb_adafruit_e_ink_bonnet_for_raspberry_pi_current/README.md) · [Board pattern](../../../board_pattern_display_shield_spi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_e_ink_bonnet_for_raspberry_pi_pcb_adafruit_e_ink_bonnet_for_raspberry_pi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 30.734 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | HEADER-1X25 | 7 → BCLK, 23 → LRCLK | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_stemma_qt/example/example_0013/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | 12 → BCLK, 35 → LRCLK, S12 → BCLK, S35 → LRCLK | Signal names on the same connector | [B13](../../../functional_block_connector_host_raspberry_pi/example/example_0002/README.md) |
| U1 | MAX98357A | 14 → LRCLK, 16 → BCLK | Signal names on the same device | [B3](../../../functional_block_audio_amplifier/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²S on Adafruit E Ink Bonnet for Raspberry Pi](summary.svg)](summary.svg)
<!-- atlas-category:end -->
