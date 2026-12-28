<!-- atlas-category:start -->
# SPI · Adafruit RP2040 Tester Brains

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0069 · 2b4cf7

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_rp2040_based_tester_brains_pcb_adafruit_rp2040_tester_brains_current/README.md) · [Board pattern](../../../board_pattern_programmer_test_fixture/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_rp2040_based_tester_brains_pcb_adafruit_rp2040_tester_brains_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 104.013 × 69.85 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CB1 | PICOWBELL_DUALSMT | S41 → MISO, S42 → MISO, S47 → SCK, S48 → SCK, S49 → MOSI, S50 → MOSI | Signal names on the same connector | [B12](../../../functional_block_connector_pico/example/example_0001/README.md) |
| X2 | MicroSD | 3 → MOSI, 5 → SCK, 7 → MISO | Signal names on the same connector | [B15](../../../functional_block_memory_removable/example/example_0010/README.md) |
| X3 | TESTER_PROGCABLE_FLIP | 4 → SCK, 5 → MOSI, 6 → MISO | Signal names on the same connector | [B24](../../../functional_block_programming_debug_port/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit RP2040 Tester Brains](summary.svg)](summary.svg)
<!-- atlas-category:end -->
