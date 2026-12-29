<!-- pattern-examples:start -->
# Adafruit Pi Cowbell Camera Breakout · example_0002

[board_pattern_imaging](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_camera_breakout_pcb_adafruit_pi_cowbell_camera_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54)

[<img src="../../../oomp_project_github_adafruit_adafruit_pi_cowbell_camera_breakout_pcb_adafruit_pi_cowbell_camera_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="db9d54 modules">](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_camera_breakout_pcb_adafruit_pi_cowbell_camera_breakout_current/README.md#inside-the-board)

Source · adafruit · db9d54 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_camera_breakout_pcb_adafruit_pi_cowbell_camera_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Source select](../../../../navigation/functional_block/clock/source_select/README.md) | OSC1 · 16MHz 3.3V Oscillator | [B1](../../../functional_block_clock_source_select/example/example_0001/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R5 · 10K | [B2](../../../functional_block_programming_reset_bias/example/example_0070/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0179/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R2 · 10K | [B4](../../../functional_block_communication_i2c_pullups/example/example_0075/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/vregsot23/README.md) | U1 · TLV74315<br>Input bypass C1 · Input bypass C2 · Output bypass C13 · Output bypass C14 · Output bypass C8 · Output bypass C9 | [B5](../../../functional_block_power_supply_linear_regulator_vregsot23/example/example_0007/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/vregsot23/README.md) | U2 · TLV74328<br>Input bypass C12 · Input bypass C4 · Output bypass C10 · Output bypass C3 · Output bypass C6 | [B6](../../../functional_block_power_supply_linear_regulator_vregsot23/example/example_0008/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C7 · 22pF | [B7](../../../functional_block_analog_capacitor/example/example_0484/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K | [B8](../../../functional_block_analog_rail_bias/example/example_0608/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_0609/README.md) |
| [Signal link](../../../../navigation/functional_block/configuration/signal_link/README.md) | SJ3 · SOLDERJUMPERCLOSED | [B10](../../../functional_block_configuration_signal_link/example/example_0021/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · SOLDERJUMPER | [B11](../../../functional_block_configuration_strap/example/example_0352/README.md) |
| [Camera](../../../../navigation/functional_block/connector/camera/README.md) | X2 · CAMERA_OV2640_SLIM | [B12](../../../functional_block_connector_camera/example/example_0003/README.md) |
| [Pico](../../../../navigation/functional_block/connector/pico/README.md) | CB1 · PICOWBELL_THM | [B13](../../../functional_block_connector_pico/example/example_0005/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SPST_RA · tact | [B14](../../../functional_block_input_switch/example/example_0363/README.md), [B15](../../../functional_block_input_switch/example/example_0364/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | X1 · MICROSD | [B16](../../../functional_block_memory_removable/example/example_0047/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C11 · 10uF | [B17](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB1 · ferrite | [B18](../../../functional_block_power_supply_ferrite/example/example_0096/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TESTPOINTROUND1.5MM | [B19](../../../functional_block_test_contact/example/example_0357/README.md) |
<!-- pattern-examples:end -->
