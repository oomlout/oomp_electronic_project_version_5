<!-- atlas-category:start -->
# SPI · Adafruit KB2040

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0130 · 4b4266

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_kb2040_pcb_adafruit_kb2040_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2040/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_kb2040_pcb_adafruit_kb2040_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 33.02 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC2 | RP2040_QFN56 | 29 → SCLK, 30 → MOSI, 31 → MISO, 52 → QSPI_SCK | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_rp2040/example/example_0009/README.md) |
| JP1 | HEADER-1X13_CASTEL | 2 → MOSI, 3 → MISO, 4 → SCLK, 2C → MOSI, 3C → MISO, 4C → SCLK | Signal names on the same connector | [B11](../../../functional_block_connector_castellated/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit KB2040](summary.svg)](summary.svg)
<!-- atlas-category:end -->
