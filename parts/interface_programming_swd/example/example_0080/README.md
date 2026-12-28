<!-- atlas-category:start -->
# SWD · Adafruit Metro RP2040

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [SWD](../../README.md)

interface_programming_swd · example_0080 · 89d7b0

A debug clock and bidirectional data line connect to the target.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_rp2040_pcb_adafruit_metro_rp2040_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_rp2040_pcb_adafruit_metro_rp2040_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| DEBUG0 | JST_SH3 | 1 → SWCLK, 3 → SWDIO | Signal names on the same device | [B55](../../../functional_block_programming_debug_port/example/example_0006/README.md) |
| IC2 | RP2040_QFN56 | 24 → SWCLK, 25 → SWDIO | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_rp2040/example/example_0013/README.md) |
| SWD0 | 2x5_0.5IN | 2 → SWDIO, 4 → SWCLK | Signal names on the same connector | [B27](../../../functional_block_connector_header/example/example_0687/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SWD on Adafruit Metro RP2040](summary.svg)](summary.svg)
<!-- atlas-category:end -->
