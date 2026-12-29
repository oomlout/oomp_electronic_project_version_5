<!-- pattern-examples:start -->
# Adafruit CC3000 shield · example_0011

[board_pattern_radio](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_cc3000_shield_pcb_adafruit_cc3000_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594)

[<img src="../../../oomp_project_github_adafruit_adafruit_cc3000_shield_pcb_adafruit_cc3000_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="855594 modules">](../../../oomp_project_github_adafruit_adafruit_cc3000_shield_pcb_adafruit_cc3000_shield_current/README.md#inside-the-board)

Source · adafruit · 855594 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_cc3000_shield_pcb_adafruit_cc3000_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Radio](../../../../navigation/functional_block/communication/radio/matching/README.md) | C1 · 2.2pF | [B1](../../../functional_block_communication_radio_matching/example/example_0004/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED1 · green | [B2](../../../functional_block_indicator_status_power/example/example_0063/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/lt1117/README.md) | U2 · LT1117-3v<br>Output bypass C8 | [B3](../../../functional_block_power_supply_linear_regulator_lt1117/example/example_0003/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C6 · 10µF | [B4](../../../functional_block_analog_capacitor/example/example_0273/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K | [B5](../../../functional_block_analog_rail_bias/example/example_0321/README.md), [B6](../../../functional_block_analog_rail_bias/example/example_0360/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/cc3000/README.md) | U1 · CC3000MOD | [B7](../../../functional_block_communication_radio_cc3000/example/example_0001/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | MISOHW · MOSIHW + 2 more | [B8](../../../functional_block_configuration_strap/example/example_0186/README.md), [B9](../../../functional_block_configuration_strap/example/example_0189/README.md), [B10](../../../functional_block_configuration_strap/example/example_0187/README.md), [B11](../../../functional_block_configuration_strap/example/example_0188/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U$36 · 38 pads · 2.54 mm | [B12](../../../functional_block_connector_arduino/example/example_0015/README.md) |
| [Contact](../../../../navigation/functional_block/connector/contact/README.md) | X1 · 2450AT18B100 | [B13](../../../functional_block_connector_contact/example/example_0049/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | 10 pads · 2.54 mm · 8 pads · 2.54 mm | [B14](../../../functional_block_connector_header/example/example_0659/README.md), [B17](../../../functional_block_connector_header/example/example_0662/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP2 · 3 pads · 2.54 mm | [B15](../../../functional_block_connector_header/example/example_0660/README.md) |
| [Host breakout header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | 6 pads · 2.54 mm · 8 pads · 2.54 mm | [B16](../../../functional_block_connector_header/example/example_0661/README.md), [B19](../../../functional_block_connector_header/example/example_0664/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP4 · 8 pads · 2.54 mm | [B18](../../../functional_block_connector_header/example/example_0663/README.md) |
| [U fl](../../../../navigation/functional_block/connector/rf/u_fl/README.md) | U$35 · U.FL | [B20](../../../functional_block_connector_rf_u_fl/example/example_0003/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW1 · SPST_TACT-EVQQ2 | [B21](../../../functional_block_input_switch/example/example_0217/README.md) |
| [74hc4050](../../../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) | U3 · 74HC4050D<br>Local bypass C7 (inferred) | [B22](../../../functional_block_level_translation_integrated_74hc4050/example/example_0021/README.md), [B25](../../../functional_block_power_supply_bypass/example/example_0726/README.md) |
| [Buffer](../../../../navigation/functional_block/logic/buffer/README.md) | IC1 · 74AHC1G125 | [B23](../../../functional_block_logic_buffer/example/example_0012/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | CN2 · microSD | [B24](../../../functional_block_memory_removable/example/example_0028/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 1µF | [B26](../../../functional_block_power_supply_bypass/example/example_0498/README.md), [B27](../../../functional_block_power_supply_bypass/example/example_0498/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB1 · Ferrite | [B28](../../../functional_block_power_supply_ferrite/example/example_0059/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | SCL · SDA | [B29](../../../functional_block_test_contact/example/example_0188/README.md), [B30](../../../functional_block_test_contact/example/example_0189/README.md) |
<!-- pattern-examples:end -->
