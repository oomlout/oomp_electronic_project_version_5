<!-- atlas-category:start -->
# SPI · Adafruit QT Py

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0043 · 181d79

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_qt_py_pcb_adafruit_qt_py_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_samd/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_qt_py_pcb_adafruit_qt_py_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 17.78 × 20.701 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC3 | ATSAMD21E | 12 → MISO, 13 → MOSI, 14 → SCK, 20 → MISO2, 21 → MOSI2, 22 → SCK2 | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atsamd21e/example/example_0001/README.md) |
| JP3 | HEADER-1X7_CASTEL | 2 → SCK, 3 → MISO, 4 → MOSI, 2C → SCK, 3C → MISO, 4C → MOSI | Signal names on the same connector | [B8](../../../functional_block_connector_castellated/example/example_0004/README.md) |
| U2 | SPIFLASH_8PIN | 2 → MISO2, 5 → MOSI2, 6 → SCK2 | Signal names on the same device | [B2](../../../functional_block_memory_flash/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit QT Py](summary.svg)](summary.svg)
<!-- atlas-category:end -->
