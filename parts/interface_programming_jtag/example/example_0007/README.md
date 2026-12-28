<!-- atlas-category:start -->
# JTAG · Spark Fun Tsunami Qwiic

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [JTAG](../../README.md)

interface_programming_jtag · example_0007 · 85914d

Test clock and mode select control the serial test chain. Check the data paths as well.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_tsunami_super_wav_trigger_qwiic_spark_fun_tsunami_qwiic_current/README.md) · [Board pattern](../../../board_pattern_audio_player/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_tsunami_super_wav_trigger_qwiic_spark_fun_tsunami_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 74.93 × 73.66 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J9 | CORTEX_JTAG_DEBUG_PTH_NS | 2 → SWDIO/TMS, 4 → SWCLK/TCK, 6 → TDO, 8 → TDI | Signal names on the same connector | [B142](../../../functional_block_connector_header_swd/example/example_0026/README.md) |
| U3 | ATSAMS70NXXA-AN | 57 → SWDIO/TMS, 63 → SWCLK/TCK, 74 → TDI, 77 → TDO | Signal names on the same device | [B1](../../../functional_block_controller_microcontroller_atsams70nxxaan/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![JTAG on Spark Fun Tsunami Qwiic](summary.svg)](summary.svg)
<!-- atlas-category:end -->
