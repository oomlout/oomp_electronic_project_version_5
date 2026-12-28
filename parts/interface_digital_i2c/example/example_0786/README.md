<!-- atlas-category:start -->
# I²C · Adafruit Air Lift Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0786 · c14ced

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_airlift_shield_pcb_adafruit_air_lift_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_wifi/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_airlift_shield_pcb_adafruit_air_lift_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| ECC1 | ATECC108 | 5 → SDA, 6 → SCL | Signal names on the same device | [B48](../../../functional_block_security_authentication/example/example_0004/README.md) |
| JP5 | HEADER-1X1070MIL | 1 → SCL, 2 → SDA | Signal names on the same connector | [B23](../../../functional_block_connector_header/example/example_0865/README.md) |
| M1 | ARDUINO_R3_ICSP_NODIM | SCL → SCL, SDA → SDA | Signal names on the same connector | [B37](../../../functional_block_connector_header_arduino/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Air Lift Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
