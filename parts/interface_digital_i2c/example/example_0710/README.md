<!-- atlas-category:start -->
# I²C · Adafruit Pi Cowbell DVI Output for Pico

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0710 · b078c7

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_dvi_output_adafruit_pi_cowbell_dvi_output_for_pico_current/README.md) · [Board pattern](../../../board_pattern_host_shield_dvi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_dvi_output_adafruit_pi_cowbell_dvi_output_for_pico_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 52.07 × 20.32 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CB1 | PICOWBELL_THM | 6 → SDA, 7 → SCL | Signal names on the same connector | [B10](../../../functional_block_connector_pico/example/example_0004/README.md) |
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0142/README.md) |
| JP4 | HEADER-1X17 | 6 → SDA, 7 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0142/README.md) |
| Q2 | BSS138 | 1 → SCL, 3 → SDA_5V, 4 → SDA, 6 → SCL_5V | Signal names on the same device | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0041/README.md) |
| R1 | 10K Pack | 3 → SDA, 4 → SCL, 7 → SDA_5V, 8 → SCL_5V | Signal names on the same device | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0041/README.md) |
| X2 | 47151-0001 | 15 → SCL_5V, 16 → SDA_5V | Signal names on the same connector | [B7](../../../functional_block_connector_hdmi/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Pi Cowbell DVI Output for Pico](summary.svg)](summary.svg)
<!-- atlas-category:end -->
