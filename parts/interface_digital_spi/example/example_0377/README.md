<!-- atlas-category:start -->
# SPI · Adafruit Pi TFT+ 3.2in

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0377 · d9150f

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_tft_plus_3_2_pcb_adafruit_pi_tft_3_2in_current/README.md) · [Board pattern](../../../board_pattern_display_spi/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_tft_plus_3_2_pcb_adafruit_pi_tft_3_2in_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 56.515 × 97.536 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-2X13-SMT | 19 → MOSI, 21 → MISO, 23 → SCLK | Signal names on the same connector | [B17](../../../functional_block_connector_header/example/example_1100/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_SMT | 19 → MOSI, 21 → MISO, 23 → SCLK | Signal names on the same connector | [B18](../../../functional_block_connector_host_raspberry_pi/example/example_0018/README.md) |
| U2 | STMPE610 | 3 → MISO, 4 → SCLK, 7 → MOSI | Signal names on the same device | [B23](../../../functional_block_input_touch_stmpe610/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Pi TFT+ 3.2in](summary.svg)](summary.svg)
<!-- atlas-category:end -->
