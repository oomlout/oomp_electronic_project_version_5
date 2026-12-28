<!-- atlas-category:start -->
# SPI · Adafruit Metro RP2040

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0246 · 89d7b0

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_rp2040_pcb_adafruit_metro_rp2040_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_rp2040_pcb_adafruit_metro_rp2040_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC2 | RP2040_QFN56 | 29 → SCK/SDIO_CLK, 30 → MOSI/SDIO_CMD, 31 → MISO/SDIO_DAT0, 52 → QSPI_SCK | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_rp2040/example/example_0013/README.md) |
| ICSP0 | 3x2 M | 1 → MISO/SDIO_DAT0, 3 → SCK/SDIO_CLK, 4 → MOSI/SDIO_CMD | Signal names on the same connector | [B28](../../../functional_block_connector_header/example/example_0688/README.md) |
| X1 | MICROSD | 3 → MOSI/SDIO_CMD, 5 → SCK/SDIO_CLK, 7 → MISO/SDIO_DAT0 | Signal names on the same connector | [B37](../../../functional_block_memory_removable/example/example_0031/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Metro RP2040](summary.svg)](summary.svg)
<!-- atlas-category:end -->
