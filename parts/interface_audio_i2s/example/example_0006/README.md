<!-- atlas-category:start -->
# I²S · Adafruit Arcade Bonnet

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Audio](../../../interface_audio/README.md) / [I²S](../../README.md)

interface_audio_i2s · example_0006 · 2ad0b3

Bit clock and word select frame digital audio. Check the data pin and clock source.

[Board overview](../../../oomp_project_github_adafruit_adafruit_arcade_bonnet_pcb_adafruit_arcade_bonnet_current/README.md) · [Board pattern](../../../board_pattern_input_shield_arcade/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_arcade_bonnet_pcb_adafruit_arcade_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 30 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | HEADER-1X25 | 7 → BCLK, 23 → LRCLK | Signal names on the same connector | [B14](../../../functional_block_connector_header/example/example_0767/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_PHAT | 12 → BCLK, 35 → LRCLK | Signal names on the same connector | [B19](../../../functional_block_connector_host_raspberry_pi/example/example_0007/README.md) |
| U1 | MAX98357A | 14 → LRCLK, 16 → BCLK | Signal names on the same device | [B4](../../../functional_block_audio_amplifier/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²S on Adafruit Arcade Bonnet](summary.svg)](summary.svg)
<!-- atlas-category:end -->
