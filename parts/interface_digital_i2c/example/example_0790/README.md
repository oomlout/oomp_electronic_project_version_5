<!-- atlas-category:start -->
# I²C · Metro M4 Express Air Lift

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0790 · c2218f

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_m4_express_air_lift_pcb_metro_m4_express_air_lift_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0014/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_m4_express_air_lift_pcb_metro_m4_express_air_lift_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.6054 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| ECC1 | ATECC108 | 5 → SDA, 6 → SCL | Signal names on the same device | [B60](../../../functional_block_security_authentication/example/example_0004/README.md) |
| IOH0 | 20611 | 1 → SCL, 2 → SDA | Signal names on the same connector | [B26](../../../functional_block_connector_header/example/example_1047/README.md) |
| R10 | 10K | 5 → SCL, 6 → SDA | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0252/README.md) |
| U$1 | ATSAMD51J19 | 63 → SDA, 64 → SCL | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atsamd51j19/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Metro M4 Express Air Lift](summary.svg)](summary.svg)
<!-- atlas-category:end -->
