<!-- pattern-examples:start -->
# Adafruit DC+Stepper Wing · example_0022

[board_pattern_drive_motor](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_dc_stepper_motor_feather_wing_pcb_adafruit_dc_stepper_wing_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a)

[<img src="../../../oomp_project_github_adafruit_adafruit_dc_stepper_motor_feather_wing_pcb_adafruit_dc_stepper_wing_current/oomp_normalized/presentation/module_square.svg" width="540" alt="d6f34a modules">](../../../oomp_project_github_adafruit_adafruit_dc_stepper_motor_feather_wing_pcb_adafruit_dc_stepper_wing_current/README.md#inside-the-board)

Source · adafruit · d6f34a · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_dc_stepper_motor_feather_wing_pcb_adafruit_dc_stepper_wing_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 2 × 10K | [B1](../../../functional_block_configuration_resistor_network/example/example_0265/README.md), [B2](../../../functional_block_configuration_resistor_network/example/example_0266/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED1 · Green | [B3](../../../functional_block_indicator_status_power/example/example_0120/README.md) |
| [Motor](../../../../navigation/functional_block/drive/motor/tb6612/README.md) | 2 × TB6612FNG<br>Local bypass C6 · Local bypass C10 (inferred) | [B4](../../../functional_block_drive_motor_tb6612/example/example_0008/README.md), [B5](../../../functional_block_drive_motor_tb6612/example/example_0009/README.md), [B22](../../../functional_block_power_supply_bypass/example/example_0680/README.md) |
| [Pwm](../../../../navigation/functional_block/drive/pwm/pca9685/README.md) | U2 · PCA9685 | [B6](../../../functional_block_drive_pwm_pca9685/example/example_0005/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | 2 × SOLDERJUMPERREFLOW_NOPASTE | [B7](../../../functional_block_configuration_address/example/example_0113/README.md), [B8](../../../functional_block_configuration_address/example/example_0114/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 3 × SOLDERJUMPERREFLOW_NOPASTE | [B9](../../../functional_block_configuration_strap/example/example_0345/README.md), [B10](../../../functional_block_configuration_strap/example/example_0346/README.md), [B11](../../../functional_block_configuration_strap/example/example_0347/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | MS1 · 30 pads | [B12](../../../functional_block_connector_feather/example/example_0028/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 12 pads · 2.54 mm · 16 pads · 2.54 mm | [B13](../../../functional_block_connector_header/example/example_1095/README.md), [B14](../../../functional_block_connector_header/example/example_1096/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | 4 × TERMBLOCK_1X2 · 1X2-3.5MM | [B15](../../../functional_block_connector_terminal/example/example_0131/README.md), [B16](../../../functional_block_connector_terminal/example/example_0132/README.md), [B17](../../../functional_block_connector_terminal/example/example_0133/README.md), [B18](../../../functional_block_connector_terminal/example/example_0134/README.md), [B19](../../../functional_block_connector_terminal/example/example_0135/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW1 · SWITCH_TACT_SMT4.6X2.8 | [B20](../../../functional_block_input_switch/example/example_0358/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C2 · 0.1uF | [B21](../../../functional_block_power_supply_bypass/example/example_0154/README.md) |
| [+12V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 47uF+/16v · 47uF/16v | [B23](../../../functional_block_power_supply_bypass/example/example_0715/README.md), [B24](../../../functional_block_power_supply_bypass/example/example_0716/README.md) |
| [MOSFET](../../../../navigation/functional_block/power_supply/mosfet/README.md) | Q1 · AON7401 | [B25](../../../functional_block_power_supply_mosfet/example/example_0006/README.md) |
<!-- pattern-examples:end -->
