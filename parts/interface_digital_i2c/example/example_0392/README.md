<!-- atlas-category:start -->
# I²C · Adafruit Capacitive Touch HAT

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0392 · 5f9cc6

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_capacitive_touch_hat_pcb_adafruit_capacitive_touch_hat_current/README.md) · [Board pattern](../../../board_pattern_touch_shield_i2c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_capacitive_touch_hat_pcb_adafruit_capacitive_touch_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 56.5 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | HEADER-1X25 | 1 → SDA, 2 → SCL | Signal names on the same connector | [B34](../../../functional_block_connector_header/example/example_1200/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_HATSLOTS | 3 → SDA, 5 → SCL | Signal names on the same connector | [B35](../../../functional_block_connector_host_raspberry_pi/example/example_0010/README.md) |
| U2 | MPR121 | 2 → SCL, 3 → SDA | Signal names on the same device | [B36](../../../functional_block_input_touch_mpr121/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Capacitive Touch HAT](summary.svg)](summary.svg)
<!-- atlas-category:end -->
