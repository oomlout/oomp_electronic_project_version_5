<!-- atlas-category:start -->
# I²C · SMT Datalogger Shield Rev C

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0475 · 74b4f3

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_c_current/README.md) · [Board pattern](../../../board_pattern_data_logger_rtc/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | PCF8523T | 5 → SDA, 6 → SCL | Signal names on the same device | [B1](../../../functional_block_clock_realtime_pcf8523/example/example_0005/README.md) |
| JP1 | HEADER-1X1070MIL | 9 → SDA, 10 → SCL | Signal names on the same connector | [B20](../../../functional_block_connector_header/example/example_0572/README.md) |
| M1 | ARDUINO_R3_ICSP_NODIM | SCL → SCL, SDA → SDA | Signal names on the same connector | [B17](../../../functional_block_connector_arduino/example/example_0013/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on SMT Datalogger Shield Rev C](summary.svg)](summary.svg)
<!-- atlas-category:end -->
