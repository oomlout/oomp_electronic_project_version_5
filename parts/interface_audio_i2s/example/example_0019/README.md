<!-- atlas-category:start -->
# I²S · Spark Fun Tsunami Qwiic

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Audio](../../../interface_audio/README.md) / [I²S](../../README.md)

interface_audio_i2s · example_0019 · 85914d

Bit clock and word select frame digital audio. Check the data pin and clock source.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_tsunami_super_wav_trigger_qwiic_spark_fun_tsunami_qwiic_current/README.md) · [Board pattern](../../../board_pattern_audio_player/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_tsunami_super_wav_trigger_qwiic_spark_fun_tsunami_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 74.93 × 73.66 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J13 | CONN_05X2NO_SILK | 5 → LRCK, 6 → BCLK | Signal names on the same connector | [B133](../../../functional_block_connector_header/example/example_2216/README.md) |
| U3 | ATSAMS70NXXA-AN | 11 → BCLK, 12 → LRCK | Signal names on the same device | [B1](../../../functional_block_controller_microcontroller_atsams70nxxaan/example/example_0001/README.md) |
| U7 | ADAU1328 | 17 → BCLK, 18 → LRCK, 21 → BCLK, 22 → LRCK | Signal names on the same device | [B126](../../../functional_block_audio_codec_adau1328/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²S on Spark Fun Tsunami Qwiic](summary.svg)](summary.svg)
<!-- atlas-category:end -->
