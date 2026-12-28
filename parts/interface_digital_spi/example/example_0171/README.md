<!-- atlas-category:start -->
# SPI · EL Sequencer

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0171 · 5cf2a6

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_el_sequencer_el_sequencer_current/README.md) · [Board pattern](../../../board_pattern_lighting/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_el_sequencer_el_sequencer_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 57.15 × 82.55 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP4 | nRF24L01 | 3 → MISO, 4 → MOSI, 5 → SCK | Signal names on the same connector | [B38](../../../functional_block_connector_header/example/example_1960/README.md) |
| JP5 | PROG | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B52](../../../functional_block_programming_debug_port/example/example_0030/README.md) |
| U3 | ATMEGA328P | 15 → MOSI, 16 → MISO, 17 → SCK | Signal names on the same device | [B12](../../../functional_block_controller_microcontroller_atmega328p/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on EL Sequencer](summary.svg)](summary.svg)
<!-- atlas-category:end -->
