<!-- atlas-category:start -->
# Regulating element · I2C SPI LCD STEMMA Backpack

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0503 · 9ffbca

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_i2_c_spi_lcd_backpack_pcb_i2c_spi_lcd_stemma_backpack_current/README.md) · [Board pattern](../../../board_pattern_display_adapter_spi_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_i2_c_spi_lcd_backpack_pcb_i2c_spi_lcd_stemma_backpack_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC3 | AP3602/RT9361 | 1 → 5.0V, 2 → GND, 3 → VCC, 4 → Net-(IC3-C-), 5 → VCC, 6 → Net-(IC3-C+) | Primary device in power supply/charge pump | [B2](../../../functional_block_power_supply_charge_pump/example/example_0013/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
