<!-- atlas-category:start -->
# SPI · Datalogger Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0258 · 92bf95

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/README.md) · [Board pattern](../../../board_pattern_data_logger_rtc/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 69.1388 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC3 | 74125N-LARDO | 2 → SCK, 5 → MOSI | Signal names on the same device | [B17](../../../functional_block_logic_buffer/example/example_0015/README.md) |
| ICSP0 | ICSP | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B21](../../../functional_block_programming_debug_port/example/example_0008/README.md) |
| JP1 | sd pins | 1 → MISO, 2 → MOSI, 4 → SCK | Signal names on the same connector | [B16](../../../functional_block_connector_header/example/example_0724/README.md) |
| JP2 | d8-aref | 3 → SCK, 4 → MISO, 5 → MOSI | Signal names on the same connector | [B13](../../../functional_block_connector_header/example/example_0721/README.md) |
| U$1 | ARDUINODUEMILANOVE-NOHOLES | D11 → MOSI, D12 → MISO, D13 → SCK | Signal names on the same connector | [B8](../../../functional_block_connector_arduino/example/example_0016/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Datalogger Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
