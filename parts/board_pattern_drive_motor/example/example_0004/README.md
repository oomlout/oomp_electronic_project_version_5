<!-- pattern-examples:start -->
# Adafruit Motor Bonnet · example_0004

[board_pattern_drive_motor](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_dc_stepper_motor_hat_pcb_adafruit_motor_bonnet_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d5247)

[<img src="../../../oomp_project_github_adafruit_adafruit_dc_stepper_motor_hat_pcb_adafruit_motor_bonnet_current/oomp_normalized/presentation/module_square.svg" width="540" alt="1d5247 modules">](../../../oomp_project_github_adafruit_adafruit_dc_stepper_motor_hat_pcb_adafruit_motor_bonnet_current/README.md#inside-the-board)

Source · adafruit · 1d5247 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_dc_stepper_motor_hat_pcb_adafruit_motor_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN2 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0030/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R1 · 10K Pack | [B2](../../../functional_block_configuration_resistor_network/example/example_0044/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED1 · Green | [B3](../../../functional_block_indicator_status_power/example/example_0014/README.md) |
| [Motor](../../../../navigation/functional_block/drive/motor/tb6612/README.md) | 2 × TB6612FNG<br>Local bypass C10 · Local bypass C6 | [B4](../../../functional_block_drive_motor_tb6612/example/example_0003/README.md), [B5](../../../functional_block_drive_motor_tb6612/example/example_0004/README.md) |
| [Pwm](../../../../navigation/functional_block/drive/pwm/pca9685/README.md) | U2 · PCA9685<br>Local bypass C3 | [B6](../../../functional_block_drive_pwm_pca9685/example/example_0001/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R2 · 10K | [B7](../../../functional_block_analog_rail_bias/example/example_0085/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | 2 × SOLDERJUMPERREFLOW_NOPASTE | [B8](../../../functional_block_configuration_address/example/example_0011/README.md), [B9](../../../functional_block_configuration_address/example/example_0012/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 3 × SOLDERJUMPERREFLOW_NOPASTE | [B10](../../../functional_block_configuration_strap/example/example_0044/README.md), [B11](../../../functional_block_configuration_strap/example/example_0045/README.md), [B12](../../../functional_block_configuration_strap/example/example_0046/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP1 · 4 pads · 2.54 mm | [B13](../../../functional_block_connector_header/example/example_0161/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | RPI1 · 82 pads | [B14](../../../functional_block_connector_host_raspberry_pi/example/example_0005/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | 3 × 1x2 3.5mm · 2 × 1x3 3.5mm | [B15](../../../functional_block_connector_terminal/example/example_0013/README.md), [B16](../../../functional_block_connector_terminal/example/example_0014/README.md), [B17](../../../functional_block_connector_terminal/example/example_0015/README.md), [B18](../../../functional_block_connector_terminal/example/example_0016/README.md), [B19](../../../functional_block_connector_terminal/example/example_0017/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 0.1uF | [B20](../../../functional_block_power_supply_bypass/example/example_0624/README.md) |
| [+12V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 47uF/16v | [B21](../../../functional_block_power_supply_bypass/example/example_0716/README.md) |
| [MOSFET](../../../../navigation/functional_block/power_supply/mosfet/README.md) | Q1 · AOD417 | [B22](../../../functional_block_power_supply_mosfet/example/example_0002/README.md) |
<!-- pattern-examples:end -->
