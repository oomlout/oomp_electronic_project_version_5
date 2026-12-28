<!-- atlas-category:start -->
# I²C · Metro THM+LDO CP2104

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0291 · 472399

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_cp2104_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_cp2104_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| AD0 | 20609 | 5 → AD4/SDA, 6 → AD5/SCL | Signal names on the same connector | [B31](../../../functional_block_connector_header/example/example_0324/README.md) |
| IOH0 | 20611 | 1 → AD5/SCL, 2 → AD4/SDA | Signal names on the same connector | [B34](../../../functional_block_connector_header/example/example_0327/README.md) |
| ZU4 | ATMEGA328P-AU | 27 → AD4/SDA, 28 → AD5/SCL | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Metro THM+LDO CP2104](summary.svg)](summary.svg)
<!-- atlas-category:end -->
