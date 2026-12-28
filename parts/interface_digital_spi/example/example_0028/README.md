<!-- atlas-category:start -->
# SPI · Lily Tiny

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0028 · 1330e4

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_lily_tiny_lily_twinkle_lily_tiny_current/README.md) · [Board pattern](../../../board_pattern_wearable_avr/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lily_tiny_lily_twinkle_lily_tiny_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 20 × 20 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | AVR_SPI_PRG_6TESTPOINTS | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B4](../../../functional_block_programming_debug_port/example/example_0018/README.md) |
| U1 | ATTINY85 | 5 → MOSI, 6 → MISO, 7 → SCK | Signal names on the same device | [B2](../../../functional_block_controller_microcontroller_attiny85/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Lily Tiny](summary.svg)](summary.svg)
<!-- atlas-category:end -->
