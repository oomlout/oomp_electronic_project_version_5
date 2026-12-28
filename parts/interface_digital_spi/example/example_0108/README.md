<!-- atlas-category:start -->
# SPI · Adafruit proto pi plate

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0108 · 3e327c

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_prototyping_pi_plate_pcb_adafruit_proto_pi_plate_current/README.md) · [Board pattern](../../../board_pattern_passive_adapter_prototype/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_prototyping_pi_plate_pcb_adafruit_proto_pi_plate_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 56 × 85 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | 1X5 | 3 → SCLK, 4 → MISO, 5 → MOSI | Signal names on the same connector | [B14](../../../functional_block_connector_terminal/example/example_0045/README.md) |
| JP4 | PINHD-1X8BIG | 4 → MOSI, 5 → MISO, 6 → SCLK | Signal names on the same connector | [B4](../../../functional_block_connector_header/example/example_0360/README.md) |
| U$1 | RASPBERRYPI_BB | 19 → MOSI, 21 → MISO, 23 → SCLK | Signal names on the same connector | [B7](../../../functional_block_connector_header_raspberry_pi/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit proto pi plate](summary.svg)](summary.svg)
<!-- atlas-category:end -->
