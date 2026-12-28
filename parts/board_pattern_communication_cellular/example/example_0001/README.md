<!-- pattern-examples:start -->
# Adafruit SIM808 Breakout · example_0001

[board_pattern_communication_cellular](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_fona_808_breakout_pcb_adafruit_sim808_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ed476)

[<img src="../../../oomp_project_github_adafruit_adafruit_fona_808_breakout_pcb_adafruit_sim808_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="2ed476 modules">](../../../oomp_project_github_adafruit_adafruit_fona_808_breakout_pcb_adafruit_sim808_breakout_current/README.md#inside-the-board)

Source · adafruit · 2ed476 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_fona_808_breakout_pcb_adafruit_sim808_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U2 · MCP73831T-2ACI/OT<br>Local bypass C1 | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0006/README.md) |
| [Charge status](../../../../navigation/functional_block/indicator/status/charge/README.md) | CHRG0 · ORANGE | [B2](../../../functional_block_indicator_status_charge/example/example_0004/README.md) |
| [Low side transistor](../../../../navigation/functional_block/drive/low_side_transistor/README.md) | Q1 · DTC143ZUAT106 | [B3](../../../functional_block_drive_low_side_transistor/example/example_0003/README.md) |
| [Filter](../../../../navigation/functional_block/audio/filter/README.md) | 2 × 33pF | [B4](../../../functional_block_audio_filter/example/example_0002/README.md), [B5](../../../functional_block_audio_filter/example/example_0003/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · RED | [B6](../../../functional_block_indicator_activity/example/example_0064/README.md), [B7](../../../functional_block_indicator_activity/example/example_0065/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R6 · 10K | [B8](../../../functional_block_analog_rail_bias/example/example_0135/README.md) |
| [Backup](../../../../navigation/functional_block/battery/backup/README.md) | C9 · 10uF | [B9](../../../functional_block_battery_backup/example/example_0001/README.md) |
| [Charge program](../../../../navigation/functional_block/battery/charge_program/README.md) | R3 · 2K | [B10](../../../functional_block_battery_charge_program/example/example_0005/README.md) |
| [Buffer](../../../../navigation/functional_block/communication/buffer/README.md) | IC1 · 74VHCT125PW | [B11](../../../functional_block_communication_buffer/example/example_0002/README.md) |
| [Cellular](../../../../navigation/functional_block/communication/cellular/sim808/README.md) | U3 · SIM808<br>Local bypass C7 (inferred) | [B12](../../../functional_block_communication_cellular_sim808/example/example_0001/README.md), [B28](../../../functional_block_power_supply_bypass/example/example_0245/README.md) |
| [Audio](../../../../navigation/functional_block/connector/audio/README.md) | X4 · 4UCONN_18510 | [B13](../../../functional_block_connector_audio/example/example_0004/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | CN2 · 2 pads · 2 mm | [B14](../../../functional_block_connector_battery/example/example_0007/README.md) |
| [Coaxial](../../../../navigation/functional_block/connector/coaxial/README.md) | 2 × uFL | [B15](../../../functional_block_connector_coaxial/example/example_0001/README.md), [B16](../../../functional_block_connector_coaxial/example/example_0002/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | JP3 · 2 pads · 2.54 mm | [B17](../../../functional_block_connector_header/example/example_0243/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP10 · 16 pads · 2.54 mm | [B18](../../../functional_block_connector_header/example/example_0244/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | 2 × 1 pads | [B19](../../../functional_block_connector_header/example/example_0245/README.md), [B20](../../../functional_block_connector_header/example/example_0246/README.md) |
| [Sim](../../../../navigation/functional_block/connector/sim/README.md) | X6 · SIM_LOCKAMPHENOL | [B21](../../../functional_block_connector_sim/example/example_0002/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X2 · MicroB | [B22](../../../functional_block_connector_usb/example/example_0027/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW1 · KMR2 | [B23](../../../functional_block_input_switch/example/example_0091/README.md) |
| [Diode](../../../../navigation/functional_block/level_translation/diode/README.md) | 4 × 1N4148 | [B24](../../../functional_block_level_translation_diode/example/example_0005/README.md), [B25](../../../functional_block_level_translation_diode/example/example_0006/README.md), [B26](../../../functional_block_level_translation_diode/example/example_0007/README.md), [B27](../../../functional_block_level_translation_diode/example/example_0008/README.md) |
| [VBAT rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 10pF · 33pF | [B29](../../../functional_block_power_supply_bypass/example/example_0246/README.md), [B30](../../../functional_block_power_supply_bypass/example/example_0247/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | D2 · SMF05C | [B31](../../../functional_block_protection_transient_suppression/example/example_0002/README.md) |
| [Zener](../../../../navigation/functional_block/protection/zener/README.md) | D1 · MMSZ5231BT1G | [B32](../../../functional_block_protection_zener/example/example_0001/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TPTP11R | [B33](../../../functional_block_test_contact/example/example_0073/README.md) |
<!-- pattern-examples:end -->
