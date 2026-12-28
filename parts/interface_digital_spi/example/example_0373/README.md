<!-- atlas-category:start -->
# SPI · Adafruit Feather 32u4 RFMxx

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0373 · d2c3a7

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_32u4_rfm_lo_ra_pcb_adafruit_feather_32u4_rfmxx_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0028/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_32u4_rfm_lo_ra_pcb_adafruit_feather_32u4_rfmxx_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | ATMEGA32U4-MU | 9 → SCK, 10 → MOSI, 11 → MISO | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0008/README.md) |
| JP1 | HEADER-1X16ROUND | 4 → MISO, 5 → MOSI, 6 → SCK | Signal names on the same connector | [B17](../../../functional_block_connector_header/example/example_1073/README.md) |
| U4 | RFM69HCW_SMT | 10P → MISO, 11P → MOSI, 12P → SCK | Signal names on the same device | [B11](../../../functional_block_communication_radio/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Feather 32u4 RFMxx](summary.svg)](summary.svg)
<!-- atlas-category:end -->
