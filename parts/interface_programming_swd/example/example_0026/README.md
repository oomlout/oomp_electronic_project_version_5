<!-- atlas-category:start -->
# SWD · Adafruit RP2040 Tester Brains

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [SWD](../../README.md)

interface_programming_swd · example_0026 · 2b4cf7

A debug clock and bidirectional data line connect to the target.

[Board overview](../../../oomp_project_github_adafruit_rp2040_based_tester_brains_pcb_adafruit_rp2040_tester_brains_current/README.md) · [Board pattern](../../../board_pattern_programming_test_fixture/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_rp2040_based_tester_brains_pcb_adafruit_rp2040_tester_brains_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 104.013 × 69.85 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CB1 | PICOWBELL_DUALSMT | S7 → SWDIO, S8 → SWDIO, S9 → SWCLK, S10 → SWCLK | Signal names on the same connector | [B12](../../../functional_block_connector_pico/example/example_0001/README.md) |
| JP8 | HEADER-1X12OVAL | 7 → SWDIO, 8 → SWCLK | Signal names on the same connector | [B6](../../../functional_block_connector_i2c_stemma_qt/example/example_0039/README.md) |
| X3 | TESTER_PROGCABLE_FLIP | 9 → SWDIO, 10 → SWCLK | Signal names on the same connector | [B24](../../../functional_block_programming_debug_port/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SWD on Adafruit RP2040 Tester Brains](summary.svg)](summary.svg)
<!-- atlas-category:end -->
