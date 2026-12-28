<!-- atlas-category:start -->
# I²C · Adafruit MAX9744

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0721 · b32588

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_max9744_amplifier_pcb_adafruit_max9744_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0035/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_max9744_amplifier_pcb_adafruit_max9744_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 53.34 × 40.64 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | HEADER-1X14 | 4 → SDA_5V0, 5 → SCL_5V0 | Signal names on the same connector | [B26](../../../functional_block_connector_header/example/example_0913/README.md) |
| U1 | MAX9744 | 8 → SDA_3V3, 9 → SCL_3V3 | Signal names on the same device | [B1](../../../functional_block_audio_amplifier_max9744/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit MAX9744](summary.svg)](summary.svg)
<!-- atlas-category:end -->
