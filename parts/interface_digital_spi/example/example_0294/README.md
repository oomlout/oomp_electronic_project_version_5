<!-- atlas-category:start -->
# SPI · Menta

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0294 · a8a860

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_menta_pcb_menta_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0022/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_menta_pcb_menta_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 91.44 × 56.896 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | ATMEGA168P | 17 → MOSI, 18 → MISO, 19 → SCK | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atmega168/example/example_0004/README.md) |
| JP3 | PINHD-2X3 | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same device | [B22](../../../functional_block_programming_isp/example/example_0003/README.md) |
| JP4 | PINHD-1X8CLEANBIG | 3 → SCK, 4 → MISO, 5 → MOSI | Signal names on the same connector | [B12](../../../functional_block_connector_header/example/example_0833/README.md) |
| U$2 | ARDUINO-NOHOLE | D11 → MOSI, D12 → MISO, D13 → SCK | Signal names on the same connector | [B9](../../../functional_block_connector_arduino/example/example_0020/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Menta](summary.svg)](summary.svg)
<!-- atlas-category:end -->
