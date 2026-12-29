<!-- atlas-category:start -->
# Output bypass capacitor · SPI Flash

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0345 · 8fbeec

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_spi_flash_breakout_pcb_spi_flash_current/README.md) · [Board pattern](../../../board_pattern_storage_flash/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_spi_flash_breakout_pcb_spi_flash_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | 1 → GND, 2 → 3.3V | Recorded association with U4 at OUT on 3.3V | [B1](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0018/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
