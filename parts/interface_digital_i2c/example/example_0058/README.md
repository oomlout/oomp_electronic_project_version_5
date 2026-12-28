<!-- atlas-category:start -->
# I²C · picodvi

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0058 · 0d6455

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_pico_dvi_picodvi_current/README.md) · [Board pattern](../../../board_pattern_unclassified_pcb_only/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_pico_dvi_picodvi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50 × 30 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | NOT_HDMI_A | 15 → /uC_DVI_SCL, 16 → /uC_DVI_SDA | Signal names on the same connector | [B14](../../../functional_block_connector_contact/example/example_0002/README.md) |
| U1 | RP2040 | 29 → /uC_DVI_SDA, 30 → /uC_DVI_SCL | Signal names on the same device | [B37](../../../functional_block_controller_microcontroller/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on picodvi](summary.svg)](summary.svg)
<!-- atlas-category:end -->
