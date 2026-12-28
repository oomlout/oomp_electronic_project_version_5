<!-- atlas-category:start -->
# I²C · Adafruit RP2350 HSTX to DVI Adapter

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0631 · 9df1fd

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_rp2350_hstx_to_dvi_adapter_pcb_adafruit_rp2350_hstx_to_dvi_adapter_current/README.md) · [Board pattern](../../../board_pattern_host_shield_dvi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_rp2350_hstx_to_dvi_adapter_pcb_adafruit_rp2350_hstx_to_dvi_adapter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CN1 | 22p BOTTOM 0.5mm FPC | 20 → SCL, 21 → SDA | Signal names on the same connector | [B8](../../../functional_block_connector_flex/example/example_0008/README.md) |
| Q2 | BSS138 | 1 → SCL, 3 → SDA_5V, 4 → SDA, 6 → SCL_5V | Signal names on the same device | [B6](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0037/README.md) |
| R1 | 10K | 1 → SCL_5V, 2 → SDA, 3 → SDA_5V, 4 → SCL | Signal names on the same device | [B5](../../../functional_block_configuration_resistor_network/example/example_0193/README.md) |
| X1 | 47151-0001 | 15 → SCL, 16 → SDA | Signal names on the same connector | [B9](../../../functional_block_connector_hdmi/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit RP2350 HSTX to DVI Adapter](summary.svg)](summary.svg)
<!-- atlas-category:end -->
