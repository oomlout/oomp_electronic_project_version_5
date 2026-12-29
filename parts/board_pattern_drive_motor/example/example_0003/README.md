<!-- pattern-examples:start -->
# Adafruit Motor Shield · example_0003

[board_pattern_drive_motor](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_motor_shield_v2_pcb_adafruit_motor_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1af156)

[<img src="../../../oomp_project_github_adafruit_adafruit_motor_shield_v2_pcb_adafruit_motor_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="1af156 modules">](../../../oomp_project_github_adafruit_adafruit_motor_shield_v2_pcb_adafruit_motor_shield_current/README.md#inside-the-board)

Source · adafruit · 1af156 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_motor_shield_v2_pcb_adafruit_motor_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED1 · Green | [B1](../../../functional_block_indicator_status_power/example/example_0013/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R7 · 10K | [B2](../../../functional_block_communication_i2c_pullups/example/example_0007/README.md) |
| [Pwm](../../../../navigation/functional_block/controller/pwm/pca9685/README.md) | U2 · PCA9685 | [B3](../../../functional_block_controller_pwm_pca9685/example/example_0002/README.md) |
| [Motor](../../../../navigation/functional_block/drive/motor/tb6612/README.md) | 2 × TB6612FNG<br>Local bypass C6 · Local bypass C3 | [B4](../../../functional_block_drive_motor_tb6612/example/example_0001/README.md), [B5](../../../functional_block_drive_motor_tb6612/example/example_0002/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 5 × 10k | [B6](../../../functional_block_analog_rail_bias/example/example_0077/README.md), [B7](../../../functional_block_analog_rail_bias/example/example_0079/README.md), [B8](../../../functional_block_analog_rail_bias/example/example_0080/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_0081/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_0078/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · AOD417 | [B11](../../../functional_block_analog_transistor/example/example_0010/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | 2 × SOLDERJUMPERREFLOW_NOPASTE | [B12](../../../functional_block_configuration_address/example/example_0113/README.md), [B13](../../../functional_block_configuration_address/example/example_0114/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 3 × SOLDERJUMPERREFLOW_NOPASTE · SOLDERJUMPER_2WAY | [B14](../../../functional_block_configuration_strap/example/example_0345/README.md), [B15](../../../functional_block_configuration_strap/example/example_0346/README.md), [B16](../../../functional_block_configuration_strap/example/example_0347/README.md), [B17](../../../functional_block_configuration_strap/example/example_0041/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | 2 × 4 pads · 2.54 mm | [B18](../../../functional_block_connector_header/example/example_0143/README.md), [B21](../../../functional_block_connector_header/example/example_0146/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 10 pads · 2.54 mm · 8 pads · 2.54 mm | [B19](../../../functional_block_connector_header/example/example_0144/README.md), [B27](../../../functional_block_connector_header_io/example/example_0002/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP4 · 2 pads · 2.54 mm | [B20](../../../functional_block_connector_header/example/example_0145/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | 2 × 3 pads · 2.54 mm · 8 pads · 2.54 mm | [B22](../../../functional_block_connector_header/example/example_0147/README.md), [B23](../../../functional_block_connector_header/example/example_0148/README.md), [B24](../../../functional_block_connector_header/example/example_0149/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U$1 · 38 pads · 2.54 mm | [B25](../../../functional_block_connector_header_arduino/example/example_0002/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | PWR0 · 2 pads · 2.54 mm | [B26](../../../functional_block_connector_header_io/example/example_0001/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | 2 × 1X2-3.5MM · 2 × 1X5 | [B28](../../../functional_block_connector_terminal/example/example_0008/README.md), [B29](../../../functional_block_connector_terminal/example/example_0009/README.md), [B30](../../../functional_block_connector_terminal/example/example_0010/README.md), [B31](../../../functional_block_connector_terminal/example/example_0011/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW1 · SPST_TACT-EVQQ2 | [B32](../../../functional_block_input_switch/example/example_0067/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF · 10uF | [B33](../../../functional_block_power_supply_bypass/example/example_0154/README.md), [B34](../../../functional_block_power_supply_bypass/example/example_0154/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_0680/README.md) |
| [+5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C9 · 10\0uF 6.3V | [B35](../../../functional_block_power_supply_bypass/example/example_0113/README.md) |
| [+12V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 47uF+/16v · 47uF/16v | [B37](../../../functional_block_power_supply_bypass/example/example_0715/README.md), [B38](../../../functional_block_power_supply_bypass/example/example_0716/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 5 × TESTPOINTROUND2MM | [B39](../../../functional_block_test_contact/example/example_0132/README.md), [B40](../../../functional_block_test_contact/example/example_0131/README.md), [B41](../../../functional_block_test_contact/example/example_0130/README.md), [B42](../../../functional_block_test_contact/example/example_0129/README.md), [B43](../../../functional_block_test_contact/example/example_0128/README.md) |
<!-- pattern-examples:end -->
