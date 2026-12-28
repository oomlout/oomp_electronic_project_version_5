<!-- atlas-category:start -->
# SPI · RG Medium Matrix

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0419 · f1478a

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_led_matrix_serial_interface_red_green_rg_medium_matrix_current/README.md) · [Board pattern](../../../board_pattern_display_driver_led_matrix/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_led_matrix_serial_interface_red_green_rg_medium_matrix_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 45.72 × 48.26 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC3 | AVR-MEGA8-AI | 15 → MOSI, 16 → MISO, 17 → SCK, 23 → SR_SCK | Signal names on the same device | [B1](../../../functional_block_controller_microcontroller_atmega8/example/example_0003/README.md) |
| JP3 | M06SMD | 3 → SCK, 5 → MISO | Signal names on the same connector | [B5](../../../functional_block_connector_header/example/example_2904/README.md) |
| JP4 | M06SIP | 2 → MOSI, 4 → SCK | Signal names on the same connector | [B4](../../../functional_block_connector_header/example/example_2903/README.md) |
| U2 | AVR_SPI_PRG_6PTH | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same device | [B17](../../../functional_block_programming_isp/example/example_0030/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on RG Medium Matrix](summary.svg)](summary.svg)
<!-- atlas-category:end -->
