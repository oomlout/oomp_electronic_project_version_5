<!-- pattern-examples:start -->
# Simultaneous RFID Tag Reader · example_0003

[board_pattern_radio_rfid_reader](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_simultaneous_rfid_tag_reader_simultaneous_rfid_tag_reader_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2)

[<img src="../../../oomp_project_github_sparkfun_simultaneous_rfid_tag_reader_simultaneous_rfid_tag_reader_current/oomp_normalized/presentation/module_square.svg" width="540" alt="c0e8d2 modules">](../../../oomp_project_github_sparkfun_simultaneous_rfid_tag_reader_simultaneous_rfid_tag_reader_current/README.md#inside-the-board)

Source · sparkfun · c0e8d2 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_simultaneous_rfid_tag_reader_simultaneous_rfid_tag_reader_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · uart

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Radio](../../../../navigation/functional_block/communication/radio/antenna/README.md) | E1 · Trace Antenna | [B1](../../../functional_block_communication_radio_antenna/example/example_0015/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/feed/README.md) | SJ2 · JUMPER-SMT_2_NO_NO-SILK | [B2](../../../functional_block_communication_radio_feed/example/example_0001/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B3](../../../functional_block_indicator_status_power/example/example_0300/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · B340A | [B4](../../../functional_block_analog_diode/example/example_0534/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R3 · 1k | [B5](../../../functional_block_analog_rail_bias/example/example_1809/README.md) |
| [Buzzer](../../../../navigation/functional_block/audio/buzzer/README.md) | SG1 · Buzzer | [B6](../../../functional_block_audio_buzzer/example/example_0021/README.md) |
| [Rfid](../../../../navigation/functional_block/communication/rfid/nano/README.md) | U4 · Nano | [B7](../../../functional_block_communication_rfid_nano/example/example_0001/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JP1 · JUMPER-SMT_2_NC_TRACE_SILK | [B8](../../../functional_block_configuration_strap/example/example_0931/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | B1 · 32 pads · 2.54 mm | [B9](../../../functional_block_connector_arduino/example/example_0055/README.md) |
| [Coaxial](../../../../navigation/functional_block/connector/coaxial/README.md) | J4 · U.FL | [B10](../../../functional_block_connector_coaxial/example/example_0019/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 2 × 3 pads · 2.54 mm | [B11](../../../functional_block_connector_header/example/example_2615/README.md), [B13](../../../functional_block_connector_header/example/example_2617/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J2 · 6 pads · 2.54 mm | [B12](../../../functional_block_connector_header/example/example_2616/README.md) |
| [Header](../../../../navigation/functional_block/connector/unclassified/jst/2_mm/README.md) | J3 · 2 pads · 2 mm | [B14](../../../functional_block_connector_header/example/example_2618/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | J6 · Screw Terminal | [B15](../../../functional_block_connector_terminal/example/example_0229/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S1 · Serial Select | [B16](../../../functional_block_input_switch/example/example_0670/README.md) |
| [Txb0104](../../../../navigation/functional_block/level_translation/integrated/txb0104/README.md) | U2 · TXB0104<br>Local bypass C9 (inferred) | [B17](../../../functional_block_level_translation_integrated_txb0104/example/example_0008/README.md), [B19](../../../functional_block_power_supply_bypass/example/example_1051/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B18](../../../functional_block_power_supply_bypass/example/example_1213/README.md), [B20](../../../functional_block_power_supply_bypass/example/example_1300/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | U3 · ESD Diode | [B21](../../../functional_block_protection_transient_suppression/example/example_0090/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TEST-POINT3 | [B22](../../../functional_block_test_contact/example/example_1117/README.md) |
<!-- pattern-examples:end -->
