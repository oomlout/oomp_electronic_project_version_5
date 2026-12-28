<!-- atlas-category:start -->
# I²C · Adafruit MPR121 Capacitive Touch Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0907 · e347ff

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_mpr121_capacitive_touch_shield_pcb_adafruit_mpr121_capacitive_touch_shield_current/README.md) · [Board pattern](../../../board_pattern_touch_shield_i2c/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_mpr121_capacitive_touch_shield_pcb_adafruit_mpr121_capacitive_touch_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 53.34 × 68.58 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP6 | HEADER-1X1070MIL | 1 → SCL, 2 → SDA | Signal names on the same connector | [B24](../../../functional_block_connector_header/example/example_0865/README.md) |
| U$41 | ARDUINO_R3_ICSP_NODIM | SCL → SCL, SDA → SDA | Signal names on the same connector | [B11](../../../functional_block_connector_arduino/example/example_0024/README.md) |
| U2 | MPR121 | 2 → SCL_3V, 3 → SDA_3V | Signal names on the same device | [B43](../../../functional_block_input_touch_mpr121/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit MPR121 Capacitive Touch Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
