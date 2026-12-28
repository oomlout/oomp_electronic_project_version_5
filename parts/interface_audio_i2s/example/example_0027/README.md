<!-- atlas-category:start -->
# I²S · Micro Mod STM32 Processor

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Audio](../../../interface_audio/README.md) / [I²S](../../README.md)

interface_audio_i2s · example_0027 · d861a8

Bit clock and word select frame digital audio. Check the data pin and clock source.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_stm32_processor_micro_mod_stm32_processor_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_stm32_processor_micro_mod_stm32_processor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD-2222 | 50 → AUD_BCLK, 52 → AUD_LRCLK | Signal names on the same connector | [B18](../../../functional_block_connector_card_edge/example/example_0007/README.md) |
| U1 | STM32F405RGT6 | 20 → AUD_LRCLK, 55 → AUD_BCLK | Signal names on the same device | [B2](../../../functional_block_controller_microcontroller_stm32f405rgt6/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²S on Micro Mod STM32 Processor](summary.svg)](summary.svg)
<!-- atlas-category:end -->
