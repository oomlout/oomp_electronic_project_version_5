<!-- atlas-category:start -->
# I²S · Micro Mod RP2040 Processor Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Audio](../../../interface_audio/README.md) / [I²S](../../README.md)

interface_audio_i2s · example_0018 · 73492a

Bit clock and word select frame digital audio. Check the data pin and clock source.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_processor_rp2040_micro_mod_rp2040_processor_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_processor_rp2040_micro_mod_rp2040_processor_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD-2222 | 13 → RTS1/AUD_BCLK, 15 → CTS1/AUD_LRCLK, 50 → RTS1/AUD_BCLK, 52 → CTS1/AUD_LRCLK | Signal names on the same connector | [B15](../../../functional_block_connector_card_edge/example/example_0003/README.md) |
| U3 | RP2040 | 4 → CTS1/AUD_LRCLK, 5 → RTS1/AUD_BCLK | Signal names on the same device | [B2](../../../functional_block_controller_microcontroller_rp2040/example/example_0022/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²S on Micro Mod RP2040 Processor Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
