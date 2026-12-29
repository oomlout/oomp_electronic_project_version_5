<!-- atlas-category:start -->
# SPI · KitTen

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0449 · 18e808

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_freetronics_kit_ten_kit_ten_current/README.md) · [Board pattern](../../../board_pattern_mcu_avr/example/example_0063/README.md) · [Source pins and placement](../../../oomp_project_github_freetronics_kit_ten_kit_ten_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| H4 | M100.1 | 4 → D11_MOSI, 5 → D12_MISO, 6 → D13_SCK | Signal names on the same connector | [B2](../../../functional_block_connector_arduino_shield/example/example_0015/README.md) |
| H5 | ICSP | 1 → D12_MISO, 3 → D13_SCK, 4 → D11_MOSI | Signal names on the same device | [B3](../../../functional_block_programming_avr/example/example_0004/README.md) |
| IC1 | ATMEGA328P | 17 → D11_MOSI, 18 → D12_MISO, 19 → D13_SCK | Signal names on the same device | [B1](../../../functional_block_controller_avr/example/example_0009/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on KitTen](summary.svg)](summary.svg)
<!-- atlas-category:end -->
