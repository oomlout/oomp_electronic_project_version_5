<!-- atlas-category:start -->
# I²C · Qwiic MP3 Trigger

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0935 · ea41bb

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_mp3_trigger_qwiic_mp3_trigger_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0045/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_mp3_trigger_qwiic_mp3_trigger_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 50.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | QWIIC_CONNECTORJS-1MM | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0139/README.md) |
| J3 | PTH | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0139/README.md) |
| J4 | QWIIC_CONNECTORJS-1MM | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0139/README.md) |
| J7 | ISP | 3 → SCL, 4 → SDA | Signal names on the same connector | [B28](../../../functional_block_programming_debug_port/example/example_0056/README.md) |
| JP9 | JUMPER-SMT_3_2-NC_TRACE_SILK | 1 → SCL_PU1, 3 → SDA_PU1 | Signal names on the same device | [B4](../../../functional_block_communication_i2c_pullups/example/example_0217/README.md) |
| U4 | ATTINY84-ARDUINO | 7 → SDA, 9 → SCL | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_attiny84/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Qwiic MP3 Trigger](summary.svg)](summary.svg)
<!-- atlas-category:end -->
