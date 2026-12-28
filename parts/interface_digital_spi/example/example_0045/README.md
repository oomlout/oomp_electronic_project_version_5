<!-- atlas-category:start -->
# SPI · ATmega128 RFA1 Dev Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0045 · 1832cb

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_atmega128_rfa1_dev_atmega128_rfa1_dev_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_atmega128_rfa1_dev_atmega128_rfa1_dev_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 57.15 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | ISP | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B21](../../../functional_block_connector_header/example/example_1494/README.md) |
| J2 | ARDUINO_UNO_R3 | D11 → MOSI, D12 → MISO, D13 → SCK | Signal names on the same connector | [B19](../../../functional_block_connector_arduino/example/example_0032/README.md) |
| U1 | ATMEGA128RFA1 | 37 → SCK, 38 → MOSI, 39 → MISO | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atmega128rfa1/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on ATmega128 RFA1 Dev Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
