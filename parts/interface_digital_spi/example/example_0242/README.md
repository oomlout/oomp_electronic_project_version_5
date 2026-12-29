<!-- atlas-category:start -->
# SPI · Adafruit RFM+Lo Ra Breakout

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0242 · 8702d6

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_rfm_lo_ra_radio_breakout_pcb_adafruit_rfm_lo_ra_breakout_current/README.md) · [Board pattern](../../../board_pattern_radio_lora/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_rfm_lo_ra_radio_breakout_pcb_adafruit_rfm_lo_ra_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 29.21 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP3 | HEADER-1X970MIL | 5 → SCK_5V, 6 → MISO_3V, 7 → MOSI_5V | Signal names on the same connector | [B9](../../../functional_block_connector_header/example/example_0674/README.md) |
| U1 | RFM69HCW | 10P → MISO_3V, 11P → MOSI_3V, 12P → SCK_3V | Signal names on the same device | [B5](../../../functional_block_communication_radio_rfm69hcw/example/example_0001/README.md) |
| U2 | 74HC4050D | 2 → MOSI_3V, 3 → MOSI_5V, 4 → SCK_3V, 5 → SCK_5V | Signal names on the same device | [B10](../../../functional_block_level_translation_integrated_74hc4050/example/example_0022/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit RFM+Lo Ra Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
