<!-- pattern-examples:start -->
# Adafruit LED Arcade Button 1x4 · example_0001

[board_pattern_input_arcade](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_led_arcade_button_1x4_pcb_adafruit_led_arcade_button_1x4_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0f0c32)

[<img src="../../../oomp_project_github_adafruit_adafruit_led_arcade_button_1x4_pcb_adafruit_led_arcade_button_1x4_current/oomp_normalized/presentation/module_square.svg" width="540" alt="0f0c32 modules">](../../../oomp_project_github_adafruit_adafruit_led_arcade_button_1x4_pcb_adafruit_led_arcade_button_1x4_current/README.md#inside-the-board)

Source · adafruit · 0f0c32 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_led_arcade_button_1x4_pcb_adafruit_led_arcade_button_1x4_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charge pump](../../../../navigation/functional_block/power_supply/charge_pump/README.md) | IC1 · AP3602<br>Input bypass C9 | [B1](../../../functional_block_power_supply_charge_pump/example/example_0002/README.md) |
| [Low side transistor](../../../../navigation/functional_block/drive/low_side_transistor/README.md) | 2 × BSS138 | [B2](../../../functional_block_drive_low_side_transistor/example/example_0001/README.md), [B3](../../../functional_block_drive_low_side_transistor/example/example_0002/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | R9 · 10K | [B4](../../../functional_block_configuration_address/example/example_0008/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B5](../../../functional_block_connector_i2c_stemma_qt/example/example_0016/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D2 · GREEN | [B6](../../../functional_block_indicator_status_power/example/example_0121/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R3 · 10K | [B7](../../../functional_block_communication_i2c_pullups/example/example_0044/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/attiny8/README.md) | IC2 · ATTINY8X7-MU<br>Local bypass C2 · Local bypass C4 | [B8](../../../functional_block_controller_microcontroller_attiny8/example/example_0001/README.md) |
| [Data only · JST XH](../../../../navigation/functional_block/connector/data/jst/xh/2_5_mm/README.md) | 4 × 2 pads · 2.5 mm | [B9](../../../functional_block_connector_contact/example/example_0003/README.md), [B10](../../../functional_block_connector_contact/example/example_0004/README.md), [B11](../../../functional_block_connector_contact/example/example_0005/README.md), [B12](../../../functional_block_connector_contact/example/example_0006/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C3 · 10uF | [B13](../../../functional_block_power_supply_bypass/example/example_0680/README.md) |
| [Updi bias](../../../../navigation/functional_block/programming/updi_bias/README.md) | R7 · 10K | [B14](../../../functional_block_programming_updi_bias/example/example_0001/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 9 × TESTPOINTROUND1.5MM | [B15](../../../functional_block_test_contact/example/example_0012/README.md), [B16](../../../functional_block_test_contact/example/example_0013/README.md), [B17](../../../functional_block_test_contact/example/example_0014/README.md), [B18](../../../functional_block_test_contact/example/example_0015/README.md), [B19](../../../functional_block_test_contact/example/example_0016/README.md), [B20](../../../functional_block_test_contact/example/example_0017/README.md), [B21](../../../functional_block_test_contact/example/example_0018/README.md), [B22](../../../functional_block_test_contact/example/example_0019/README.md), [B23](../../../functional_block_test_contact/example/example_0020/README.md) |
<!-- pattern-examples:end -->
