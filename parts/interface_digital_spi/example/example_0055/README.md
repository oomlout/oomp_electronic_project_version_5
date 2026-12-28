<!-- atlas-category:start -->
# SPI · Adafruit Fruit Jam

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0055 · 1eab69

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/README.md) · [Board pattern](../../../board_pattern_controller_computer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 85.725 × 53.975 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP3 | 2x16 SOCKET | 18 → MOSI, 20 → MISO, 22 → SCK | Signal names on the same connector | [B59](../../../functional_block_connector_header_expansion/example/example_0001/README.md) |
| U9 | ESP32-C6-MINI_MINI | 15 → ESP_MISO, 27 → MOSI, 28 → SCK | Signal names on the same device | [B10](../../../functional_block_controller_microcontroller_esp32/example/example_0004/README.md) |
| X1 | MICROSD | 3 → MOSI/SDIO_CMD, 5 → SCK/SDIO_CLK, 7 → MISO/SDIO_DAT0 | Signal names on the same connector | [B81](../../../functional_block_memory_removable/example/example_0008/README.md) |
| X4 | RP2350B | 36 → MISO, 38 → SCK, 39 → MOSI, 43 → SCK/SDIO_CLK, 44 → MOSI/SDIO_CMD, 45 → MISO/SDIO_DAT0, 71 → QSPI_SCK | Signal names on the same connector | [B11](../../../functional_block_controller_microcontroller_rp2350/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Fruit Jam](summary.svg)](summary.svg)
<!-- atlas-category:end -->
