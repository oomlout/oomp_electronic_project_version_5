<!-- atlas-category:start -->
# I²C · Adafruit Circuit Playground Express

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0780 · c074e0

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_circuit_playground_express_pcb_adafruit_circuit_playground_express_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wearable/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_circuit_playground_express_pcb_adafruit_circuit_playground_express_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8205 × 50.5793 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC4 | LIS3DH | 4 → LIS_SCL, 6 → LIS_SDA | Signal names on the same device | [B9](../../../functional_block_sensor_motion_lis3dh/example/example_0009/README.md) |
| U$5 | ATSAMD21G18MU | 1 → LIS_SDA, 2 → LIS_SCL, 47 → D2_A5_SDA, 48 → D3_A4_SCL | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_atsamd21g18mu/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Circuit Playground Express](summary.svg)](summary.svg)
<!-- atlas-category:end -->
