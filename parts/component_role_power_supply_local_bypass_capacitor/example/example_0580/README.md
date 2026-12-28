<!-- atlas-category:start -->
# Local bypass capacitor · I2C SPI LCD STEMMA Backpack

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0580 · 9ffbca

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_i2_c_spi_lcd_backpack_pcb_i2c_spi_lcd_stemma_backpack_current/README.md) · [Board pattern](../../../board_pattern_display_adapter_spi_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_i2_c_spi_lcd_backpack_pcb_i2c_spi_lcd_stemma_backpack_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → 5.0V, 2 → GND | Inferred association with IC2 at VCC on 5.0V | [B17](../../../functional_block_logic_shift_register_74hc595/example/example_0003/README.md) |
| C2 | 0.1uF | 1 → 5.0V, 2 → GND | Inferred association with IC1 at VCC on 5.0V | [B9](../../../functional_block_communication_i2c_io_expander/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
