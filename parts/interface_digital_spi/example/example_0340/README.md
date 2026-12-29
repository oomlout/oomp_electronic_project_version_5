<!-- atlas-category:start -->
# SPI · Adafruit Bluefruit LE SPI Friend

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0340 · c0379f

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_spi_friend_pcb_adafruit_bluefruit_le_spi_friend_current/README.md) · [Board pattern](../../../board_pattern_radio_bluetooth/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_spi_friend_pcb_adafruit_bluefruit_le_spi_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | 74LVC2G34DBVR | 1 → SCK_5V, 3 → MOSI_5V, 4 → MOSI_3V, 6 → SCK_3V | Signal names on the same device | [B10](../../../functional_block_level_translation_integrated_74lvc2g34/example/example_0002/README.md) |
| JP2 | HEADER-1X970MIL | 1 → SCK_5V, 2 → MISO_3V, 3 → MOSI_5V | Signal names on the same connector | [B9](../../../functional_block_connector_header/example/example_0991/README.md) |
| U1 | 32KB NRF51822 | 4 → SCK_3V, 5 → MISO_3V, 6 → MOSI_3V | Signal names on the same device | [B8](../../../functional_block_communication_radio_nrf51822/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Bluefruit LE SPI Friend](summary.svg)](summary.svg)
<!-- atlas-category:end -->
