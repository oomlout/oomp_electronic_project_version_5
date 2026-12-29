<!-- atlas-category:start -->
# SPI · Red Bot

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0193 · 6b5ee6

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_red_bot_with_optical_encoder_red_bot_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_bot_with_optical_encoder_red_bot_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 93.98 × 49.53 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP5 | AVR_SPI_PRG_6PTH | 1 → MISO, 3 → SCK, 4 → SERVO_4/MOSI | Signal names on the same connector | [B38](../../../functional_block_connector_header_isp/example/example_0009/README.md) |
| U1 | ATMEGA328P | 15 → SERVO_4/MOSI, 16 → MISO, 17 → SCK | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0027/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Red Bot](summary.svg)](summary.svg)
<!-- atlas-category:end -->
