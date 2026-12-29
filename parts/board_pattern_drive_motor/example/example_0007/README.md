<!-- pattern-examples:start -->
# Adafruit Motor HAT · example_0007

[board_pattern_drive_motor](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_dc_stepper_motor_hat_pcb_adafruit_motor_hat_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2cb754)

[<img src="../../../oomp_project_github_adafruit_adafruit_dc_stepper_motor_hat_pcb_adafruit_motor_hat_current/oomp_normalized/presentation/module_square.svg" width="540" alt="2cb754 modules">](../../../oomp_project_github_adafruit_adafruit_dc_stepper_motor_hat_pcb_adafruit_motor_hat_current/README.md#inside-the-board)

Source · adafruit · 2cb754 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_dc_stepper_motor_hat_pcb_adafruit_motor_hat_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Eeprom](../../../../navigation/functional_block/memory/eeprom/cat24c32/README.md) | U1 · CAT24C32 | [B1](../../../functional_block_memory_eeprom_cat24c32/example/example_0001/README.md) |
| [Pwm](../../../../navigation/functional_block/controller/pwm/pca9685/README.md) | U2 · PCA9685<br>Local bypass C1 (inferred) | [B2](../../../functional_block_controller_pwm_pca9685/example/example_0003/README.md), [B12](../../../functional_block_power_supply_bypass/example/example_0503/README.md) |
| [Motor](../../../../navigation/functional_block/drive/motor/tb6612/README.md) | 2 × TB6612FNG<br>Local bypass C10 · Local bypass C6 | [B3](../../../functional_block_drive_motor_tb6612/example/example_0005/README.md), [B4](../../../functional_block_drive_motor_tb6612/example/example_0006/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED1 · Green | [B5](../../../functional_block_indicator_status_power/example/example_0120/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | CONN1 · 25 pads · 2.54 mm | [B6](../../../functional_block_connector_header/example/example_1200/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP1 · 4 pads · 2.54 mm | [B7](../../../functional_block_connector_header/example/example_0146/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | RPI1 · 2 × 20 · 2.54 mm | [B8](../../../functional_block_connector_host_raspberry_pi/example/example_0003/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | 2 × 1X5 · 1X2-3.5MM | [B9](../../../functional_block_connector_terminal/example/example_0026/README.md), [B10](../../../functional_block_connector_terminal/example/example_0027/README.md), [B11](../../../functional_block_connector_terminal/example/example_0028/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C3 · 0.1uF | [B13](../../../functional_block_power_supply_bypass/example/example_0503/README.md) |
| [Reverse polarity](../../../../navigation/functional_block/power_supply/reverse_polarity/README.md) | Q1 · AOD417 | [B14](../../../functional_block_power_supply_reverse_polarity/example/example_0002/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 5 × TESTPOINTROUND2MM | [B15](../../../functional_block_test_contact/example/example_0132/README.md), [B16](../../../functional_block_test_contact/example/example_0131/README.md), [B17](../../../functional_block_test_contact/example/example_0130/README.md), [B18](../../../functional_block_test_contact/example/example_0129/README.md), [B19](../../../functional_block_test_contact/example/example_0128/README.md) |
<!-- pattern-examples:end -->
