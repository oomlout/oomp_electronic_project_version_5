<!-- atlas-category:start -->
# In-system programming · Micro ATX

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [In-system programming](../../README.md)

interface_programming_isp · example_0034 · db9253

A programming header exposes the processor programming signals without removing the device.

[Board overview](../../../oomp_project_github_sparkfun_stupid_arduinos_micro_atx_current/README.md) · [Board pattern](../../../board_pattern_unclassified_pcb_only/example/example_0031/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_stupid_arduinos_micro_atx_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 243.84 × 243.84 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | CONN_02X03 | 1 → /MISO, 2 → 5V, 3 → /SCK, 4 → /MOSI, 5 → /RESET, 6 → GND | SPI and reset share a six-position header | [B17](../../../functional_block_connector_header/example/example_2785/README.md) |
| J6 | CONN_02X03 | 1 → /MISO, 2 → 5V, 3 → /SCK, 4 → /MOSI, 5 → /RESET, 6 → GND | SPI and reset share a six-position header | [B18](../../../functional_block_connector_header/example/example_2786/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![In-system programming on Micro ATX](summary.svg)](summary.svg)
<!-- atlas-category:end -->
