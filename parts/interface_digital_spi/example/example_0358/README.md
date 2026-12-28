<!-- atlas-category:start -->
# SPI · Spark Fun Teensy Adapter

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0358 · c7ef3d

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_teensy_arduino_shield_adapter_spark_fun_teensy_adapter_current/README.md) · [Board pattern](../../../board_pattern_passive_adapter_teensy/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_teensy_arduino_shield_adapter_spark_fun_teensy_adapter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 53.34 × 59.69 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP10 | ARDUINO_R3_SHIELDUNO_R3_SHIELD_HOLES | D11 → MOSI, D12 → MISO, D13 → SCK | Signal names on the same connector | [B10](../../../functional_block_connector_header_arduino/example/example_0029/README.md) |
| JP11 | TEENSY-3.1SILK | 11 → MOSI, 12 → MISO, 13 → SCK | Signal names on the same connector | [B12](../../../functional_block_connector_header_teensy/example/example_0003/README.md) |
| JP9 | AVR_SPI_PRG_6PTH | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B11](../../../functional_block_connector_header_isp/example/example_0011/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Spark Fun Teensy Adapter](summary.svg)](summary.svg)
<!-- atlas-category:end -->
