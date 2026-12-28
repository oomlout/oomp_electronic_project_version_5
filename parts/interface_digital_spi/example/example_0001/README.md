<!-- atlas-category:start -->
# SPI · Adafruit Metro RP2350

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0001 · 001761

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_rp2350_pcb_adafruit_metro_rp2350_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_rp2350_pcb_adafruit_metro_rp2350_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| ICSP0 | 3x2 M | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B38](../../../functional_block_connector_header/example/example_1049/README.md) |
| X1 | MICROSD | 3 → MOSI/SDIO_CMD, 5 → SCK/SDIO_CLK, 7 → MISO/SDIO_DAT0 | Signal names on the same connector | [B49](../../../functional_block_memory_removable/example/example_0001/README.md) |
| X4 | RP2350B | 36 → MISO, 38 → SCK, 39 → MOSI, 43 → SCK/SDIO_CLK, 44 → MOSI/SDIO_CMD, 45 → MISO/SDIO_DAT0, 71 → QSPI_SCK | Signal names on the same connector | [B6](../../../functional_block_controller_microcontroller_rp2350/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Metro RP2350](summary.svg)](summary.svg)
<!-- atlas-category:end -->
