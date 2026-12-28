<!-- atlas-category:start -->
# I²C · Adafruit Circuit Playground Bluefruit

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0568 · 8d11ce

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_circuit_playground_bluefruit_pcb_adafruit_circuit_playground_bluefruit_current/README.md) · [Board pattern](../../../board_pattern_controller_wearable/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_circuit_playground_bluefruit_pcb_adafruit_circuit_playground_bluefruit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8205 × 50.5793 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC4 | LIS3DH | 4 → LIS_SCL, 6 → LIS_SDA | Signal names on the same device | [B11](../../../functional_block_sensor_motion_lis3dh/example/example_0007/README.md) |
| U4 | NRF52840 | P$J1 → A4/SCL, P$K2 → A5/SDA, P$A20 → LIS_SDA, P$B17 → LIS_SCL | Signal names on the same device | [B9](../../../functional_block_controller_microcontroller_nrf52840/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Circuit Playground Bluefruit](summary.svg)](summary.svg)
<!-- atlas-category:end -->
