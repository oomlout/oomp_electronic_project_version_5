<!-- atlas-category:start -->
# I²C · Adafruit Grand Central M4 Express

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0983 · f63960

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_grand_central_pcb_adafruit_grand_central_m4_express_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0019/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_grand_central_pcb_adafruit_grand_central_m4_express_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 101.6 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IOH0 | 20611 | 1 → SCL, 2 → SDA | Signal names on the same connector | [B23](../../../functional_block_connector_header/example/example_1047/README.md) |
| JP2 | PINHD-2X18_THICKWAV | 5 → SCL_1, 6 → SDA_1 | Signal names on the same connector | [B26](../../../functional_block_connector_header/example/example_1236/README.md) |
| U$1 | SAMD51PXXA | 70 → SDA_1, 71 → SCL_1, 86 → SDA, 87 → SCL | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_samd51/example/example_0001/README.md) |
| UART0 | 20610 | 7 → SDA, 8 → SCL | Signal names on the same connector | [B22](../../../functional_block_connector_header/example/example_1235/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Grand Central M4 Express](summary.svg)](summary.svg)
<!-- atlas-category:end -->
