<!-- atlas-category:start -->
# SPI · Adafruit Py Portal Pynt

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0271 · 9c8c5a

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_pynt_current/README.md) · [Board pattern](../../../board_pattern_display_controller/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_pynt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 66.802 × 53.213 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U$2 | ATSAMD51J20 | 23 → QSPI_SCK, 29 → MOSI, 30 → SCK, 31 → MISO | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_atsamd51j20/example/example_0002/README.md) |
| U3 | NINA-W102 | 1 → ESP_MISO, 29 → SCK, 31 → MOSI | Signal names on the same device | [B28](../../../functional_block_communication_radio/example/example_0003/README.md) |
| X1 | microSD | 3 → MOSI, 5 → SCK, 7 → MISO | Signal names on the same connector | [B41](../../../functional_block_memory_removable/example/example_0037/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Py Portal Pynt](summary.svg)](summary.svg)
<!-- atlas-category:end -->
