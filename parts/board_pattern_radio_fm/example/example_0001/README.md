<!-- pattern-examples:start -->
# Qwiic FM Transceiver Si4721 · example_0001

[board_pattern_radio_fm](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_qwiic_fm_transceiver_si4721_qwiic_fm_transceiver_si4721_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=01fa45)

[<img src="../../../oomp_project_github_sparkfun_qwiic_fm_transceiver_si4721_qwiic_fm_transceiver_si4721_current/oomp_normalized/presentation/module_square.svg" width="540" alt="01fa45 modules">](../../../oomp_project_github_sparkfun_qwiic_fm_transceiver_si4721_qwiic_fm_transceiver_si4721_current/README.md#inside-the-board)

Source · sparkfun · 01fa45 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_qwiic_fm_transceiver_si4721_qwiic_fm_transceiver_si4721_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal network](../../../../navigation/functional_block/clock/crystal_network/README.md) | Y1 · 32.768kHz | [B1](../../../functional_block_clock_crystal_network/example/example_0014/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R2 · 2.2k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0098/README.md) |
| [Amplifier](../../../../navigation/functional_block/audio/amplifier/README.md) | U3 · TPA6111A2DR<br>Local bypass C6 (inferred) | [B3](../../../functional_block_audio_amplifier/example/example_0037/README.md), [B20](../../../functional_block_power_supply_bypass/example/example_1051/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B4](../../../functional_block_indicator_status_power/example/example_0300/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.47uF · 1nF + 1 more | [B5](../../../functional_block_analog_capacitor/example/example_0746/README.md), [B6](../../../functional_block_analog_capacitor/example/example_0747/README.md), [B7](../../../functional_block_analog_capacitor/example/example_0748/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0749/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | R10 · 100k | [B9](../../../functional_block_configuration_address_bias/example/example_0035/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R1 · 10k | [B10](../../../functional_block_analog_rail_bias/example/example_0799/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/inductor/README.md) | 120nH · 270nH | [B11](../../../functional_block_communication_radio_inductor/example/example_0002/README.md), [B12](../../../functional_block_communication_radio_inductor/example/example_0003/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/si4721/README.md) | U1 · SI4721 | [B13](../../../functional_block_communication_radio_si4721/example/example_0001/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | JP2 · JUMPER-SMT_2_NC_TRACE_SILK | [B14](../../../functional_block_configuration_address/example/example_0195/README.md) |
| [Audio](../../../../navigation/functional_block/connector/audio/README.md) | 2 × AUDIO_JACK_3.5MM_SMD | [B15](../../../functional_block_connector_audio/example/example_0025/README.md), [B16](../../../functional_block_connector_audio/example/example_0026/README.md) |
| [Header](../../../../navigation/functional_block/connector/header/README.md) | J3 · CONN_02SMALL_POKEHOME | [B17](../../../functional_block_connector_header/example/example_1324/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | 2 × 4 pads · 1 mm | [B18](../../../functional_block_connector_i2c_qwiic/example/example_0005/README.md), [B19](../../../functional_block_connector_i2c_qwiic/example/example_0005/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C12 · 22nF | [B21](../../../functional_block_power_supply_bypass/example/example_0929/README.md) |
<!-- pattern-examples:end -->
