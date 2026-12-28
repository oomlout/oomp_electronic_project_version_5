<!-- atlas-category:start -->
# SPI · Adafruit CAP1188

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0303 · ac2a45

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_cap1188_pcb_adafruit_cap1188_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_touch/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_cap1188_pcb_adafruit_cap1188_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 17.78 × 41.91 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP4 | HEADER-1X13 | 1 → SDA/MISO, 2 → SCK | Signal names on the same connector | [B9](../../../functional_block_connector_header/example/example_0877/README.md) |
| U1 | CAP1188 | 2 → WAKE/MOSI, 3 → SDA/MISO, 4 → SCK | Signal names on the same device | [B18](../../../functional_block_input_touch_cap1188/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit CAP1188](summary.svg)](summary.svg)
<!-- atlas-category:end -->
