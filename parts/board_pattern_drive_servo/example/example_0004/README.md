<!-- pattern-examples:start -->
# Adafruit PWM Servo Shield · example_0004

[board_pattern_drive_servo](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_shield_adafruit_pwm_servo_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46993b)

[<img src="../../../oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_shield_adafruit_pwm_servo_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="46993b modules">](../../../oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_shield_adafruit_pwm_servo_shield_current/README.md#inside-the-board)

Source · adafruit · 46993b · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_shield_adafruit_pwm_servo_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 4 × 220 · 2 × 10K | [B1](../../../functional_block_configuration_resistor_network/example/example_0086/README.md), [B2](../../../functional_block_configuration_resistor_network/example/example_0087/README.md), [B3](../../../functional_block_configuration_resistor_network/example/example_0088/README.md), [B4](../../../functional_block_configuration_resistor_network/example/example_0089/README.md), [B5](../../../functional_block_configuration_resistor_network/example/example_0090/README.md), [B6](../../../functional_block_configuration_resistor_network/example/example_0091/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | GREEN · RED | [B7](../../../functional_block_indicator_status_power/example/example_0037/README.md), [B8](../../../functional_block_indicator_status_power/example/example_0038/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R3 · 10K | [B9](../../../functional_block_communication_i2c_pullups/example/example_0005/README.md) |
| [Pwm](../../../../navigation/functional_block/drive/pwm/pca9685/README.md) | U1 · PCA9685<br>Local bypass C1 | [B10](../../../functional_block_drive_pwm_pca9685/example/example_0002/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R7 · 10K | [B11](../../../functional_block_analog_rail_bias/example/example_0227/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | 2 × SOLDERJUMPERREFLOW_NOPASTE | [B12](../../../functional_block_configuration_address/example/example_0113/README.md), [B13](../../../functional_block_configuration_address/example/example_0114/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 4 × SOLDERJUMPERREFLOW_NOPASTE · SOLDERJUMPER_2WAY | [B14](../../../functional_block_configuration_strap/example/example_0345/README.md), [B15](../../../functional_block_configuration_strap/example/example_0105/README.md), [B16](../../../functional_block_configuration_strap/example/example_0106/README.md), [B17](../../../functional_block_configuration_strap/example/example_0107/README.md), [B18](../../../functional_block_configuration_strap/example/example_0108/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U$44 · 38 pads · 2.54 mm | [B19](../../../functional_block_connector_arduino/example/example_0008/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | 10 pads · 2.54 mm · 6 pads · 2.54 mm | [B20](../../../functional_block_connector_header/example/example_0395/README.md), [B25](../../../functional_block_connector_header/example/example_0400/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/triple_row/README.md) | 4 × 3 × 4 · 2.54 mm | [B21](../../../functional_block_connector_header/example/example_0396/README.md), [B22](../../../functional_block_connector_header/example/example_0397/README.md), [B23](../../../functional_block_connector_header/example/example_0398/README.md), [B24](../../../functional_block_connector_header/example/example_0399/README.md) |
| [Power and control header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | JP3 · 8 pads · 2.54 mm | [B26](../../../functional_block_connector_header/example/example_0401/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP4 · 8 pads · 2.54 mm | [B27](../../../functional_block_connector_header/example/example_0402/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | J1 · TERMBLOCK_1X2-3.5MM | [B28](../../../functional_block_connector_terminal/example/example_0067/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW1 · SPST_TACT-EVQQ2 | [B29](../../../functional_block_input_switch/example/example_0137/README.md) |
| [5.0V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C2 · 1000uF+ 6.3V | [B30](../../../functional_block_power_supply_bypass/example/example_0350/README.md) |
| [MOSFET](../../../../navigation/functional_block/power_supply/mosfet/README.md) | Q1 · IRLML6401 | [B31](../../../functional_block_power_supply_mosfet/example/example_0003/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 6 × TESTPOINTROUND2MM | [B32](../../../functional_block_test_contact/example/example_0128/README.md), [B33](../../../functional_block_test_contact/example/example_0129/README.md), [B34](../../../functional_block_test_contact/example/example_0130/README.md), [B35](../../../functional_block_test_contact/example/example_0131/README.md), [B36](../../../functional_block_test_contact/example/example_0132/README.md), [B37](../../../functional_block_test_contact/example/example_0133/README.md) |
<!-- pattern-examples:end -->
