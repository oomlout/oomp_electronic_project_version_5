<!-- atlas-category:start -->
# SPI · Bare Bones Arduino

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0210 · 753580

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_eagle_class_tools_bare_bones_arduino_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0014/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_eagle_class_tools_bare_bones_arduino_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 41.91 × 50.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | AVR_SPI_PRG_6PTH | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B9](../../../functional_block_programming_debug_port/example/example_0031/README.md) |
| U1 | ATMEGA328P_PDIP | 17 → MOSI, 18 → MISO, 19 → SCK | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0028/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Bare Bones Arduino](summary.svg)](summary.svg)
<!-- atlas-category:end -->
