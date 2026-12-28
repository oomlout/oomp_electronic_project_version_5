<!-- atlas-category:start -->
# SPI · ESP32 Lo Ra 1 Channel Gateway

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0221 · 7c83a9

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_esp32_lo_ra_1_ch_gateway_esp32_lo_ra_1_channel_gateway_current/README.md) · [Board pattern](../../../board_pattern_radio_gateway_lora/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_lo_ra_1_ch_gateway_esp32_lo_ra_1_channel_gateway_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 45.72 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J4 | CONN_08NO_SILK_FEMALE_PTH | 1 → MOSI, 2 → MISO, 3 → SCK | Signal names on the same connector | [B14](../../../functional_block_connector_header/example/example_2172/README.md) |
| U2 | ESP-WROOM-32NARROW | 13 → SCK, 14 → MISO, 16 → MOSI | Signal names on the same device | [B6](../../../functional_block_controller_module_esp32/example/example_0003/README.md) |
| U4 | RFM95W | SCK → SCK, MISO → MISO, MOSI → MOSI | Signal names on the same device | [B9](../../../functional_block_communication_radio_rfm95w/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on ESP32 Lo Ra 1 Channel Gateway](summary.svg)](summary.svg)
<!-- atlas-category:end -->
