<!-- atlas-category:start -->
# SPI · SMT Datalogger Shield Rev C

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0209 · 74b4f3

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_c_current/README.md) · [Board pattern](../../../board_pattern_data_logger_rtc/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| M1 | ARDUINO_R3_ICSP_NODIM | SCK → SCK, MISO → MISO, MOSI → MOSI | Signal names on the same connector | [B17](../../../functional_block_connector_arduino/example/example_0013/README.md) |
| U2 | 4050 | 3 → MOSI, 7 → SCK | Signal names on the same device | [B25](../../../functional_block_level_translation_integrated_74hc4050/example/example_0032/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on SMT Datalogger Shield Rev C](summary.svg)](summary.svg)
<!-- atlas-category:end -->
