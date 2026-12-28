<!-- atlas-category:start -->
# SPI · SMT Datalogger Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0395 · e3337b

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_current/README.md) · [Board pattern](../../../board_pattern_data_logger_rtc/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | d8-aref | 3 → SCK, 4 → MISO, 5 → MOSI | Signal names on the same connector | [B15](../../../functional_block_connector_header/example/example_1137/README.md) |
| U1 | ARDUINOR3-DIMENSION | D11 → MOSI, D12 → MISO, D13 → SCK | Signal names on the same connector | [B9](../../../functional_block_connector_arduino/example/example_0023/README.md) |
| U2 | 4050 | 3 → MOSI, 7 → SCK | Signal names on the same device | [B17](../../../functional_block_level_translation_integrated_74hc4050/example/example_0032/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on SMT Datalogger Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
