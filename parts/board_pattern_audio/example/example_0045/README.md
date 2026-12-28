<!-- pattern-examples:start -->
# Qwiic MP3 Trigger · example_0045

[board_pattern_audio](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_qwiic_mp3_trigger_qwiic_mp3_trigger_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb)

[<img src="../../../oomp_project_github_sparkfun_qwiic_mp3_trigger_qwiic_mp3_trigger_current/oomp_normalized/presentation/module_square.svg" width="540" alt="ea41bb modules">](../../../oomp_project_github_sparkfun_qwiic_mp3_trigger_qwiic_mp3_trigger_current/README.md#inside-the-board)

Source · sparkfun · ea41bb · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_qwiic_mp3_trigger_qwiic_mp3_trigger_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Decoder](../../../../navigation/functional_block/audio/decoder/wt2003s/README.md) | U2 · WT2003S<br>Local bypass C1 · Local bypass C9 | [B1](../../../functional_block_audio_decoder_wt2003s/example/example_0001/README.md) |
| [Amplifier](../../../../navigation/functional_block/audio/amplifier/tpa2005d1/README.md) | U1 · TPA2005D1 | [B2](../../../functional_block_audio_amplifier_tpa2005d1/example/example_0001/README.md) |
| [Qwiic · I²C](../../../../navigation/functional_block/connector/i2c/qwiic/README.md) | J2 · QWIIC_CONNECTORJS-1MM | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0139/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R2 · 2.2k | [B4](../../../functional_block_communication_i2c_pullups/example/example_0217/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B5](../../../functional_block_indicator_status_power/example/example_0300/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/attiny84/README.md) | U4 · ATTINY84-ARDUINO<br>Local bypass C2 (inferred) | [B6](../../../functional_block_controller_microcontroller_attiny84/example/example_0010/README.md), [B26](../../../functional_block_power_supply_bypass/example/example_1051/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U3 · AP2112-3.3V<br>Output bypass C16 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0053/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.22uF | [B8](../../../functional_block_analog_capacitor/example/example_1713/README.md), [B9](../../../functional_block_analog_capacitor/example/example_1714/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 5.1k · 4.7k | [B10](../../../functional_block_analog_rail_bias/example/example_0932/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_1999/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_2000/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R7 · 10k | [B13](../../../functional_block_analog_resistor/example/example_1297/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | JP7 · ADR | [B14](../../../functional_block_configuration_address/example/example_0200/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JP8 · INT | [B15](../../../functional_block_configuration_strap/example/example_1050/README.md) |
| [Audio](../../../../navigation/functional_block/connector/audio/README.md) | J8 · 3.5mm Audio | [B16](../../../functional_block_connector_audio/example/example_0051/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | 2 × 1 pads | [B17](../../../functional_block_connector_header/example/example_1803/README.md), [B18](../../../functional_block_connector_header/example/example_2484/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | J11 · 4 pads · 2.54 mm | [B19](../../../functional_block_connector_header/example/example_2851/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | J12 · 4 pads · 2.54 mm | [B20](../../../functional_block_connector_header/example/example_2852/README.md) |
| [Line outputs header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | 3 pads · 2.54 mm · 2 pads · 2.54 mm | [B21](../../../functional_block_connector_header/example/example_2853/README.md), [B22](../../../functional_block_connector_header/example/example_2854/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | J9 · Poke-Home | [B23](../../../functional_block_connector_terminal/example/example_0244/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J15 · USB_C16PIN | [B24](../../../functional_block_connector_usb/example/example_0373/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | J1 · MICRO-SD | [B25](../../../functional_block_memory_removable/example/example_0103/README.md) |
| [5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 1.0uF | [B27](../../../functional_block_power_supply_bypass/example/example_1390/README.md) |
| [Debug port](../../../../navigation/functional_block/programming/debug_port/README.md) | J7 · ISP | [B28](../../../functional_block_programming_debug_port/example/example_0056/README.md) |
<!-- pattern-examples:end -->
