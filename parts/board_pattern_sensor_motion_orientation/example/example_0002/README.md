<!-- pattern-examples:start -->
# Adafruit BNO055 · example_0002

[board_pattern_sensor_motion_orientation](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_bno055_breakout_pcb_adafruit_bno055_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6dc38a)

[<img src="../../../oomp_project_github_adafruit_adafruit_bno055_breakout_pcb_adafruit_bno055_current/oomp_normalized/presentation/module_square.svg" width="540" alt="6dc38a modules">](../../../oomp_project_github_adafruit_adafruit_bno055_breakout_pcb_adafruit_bno055_current/README.md#inside-the-board)

Source · adafruit · 6dc38a · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_bno055_breakout_pcb_adafruit_bno055_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0028/README.md), [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0029/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) | U1 · MIC5225-3.3<br>Input bypass C5 · Output bypass C6 | [B3](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0012/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/bno055/README.md) | U$2 · BNO055 | [B4](../../../functional_block_sensor_motion_bno055/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 22pF · 0.1uF | [B5](../../../functional_block_analog_capacitor/example/example_0218/README.md), [B6](../../../functional_block_analog_capacitor/example/example_0219/README.md), [B7](../../../functional_block_analog_capacitor/example/example_0220/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · 1n4148 | [B8](../../../functional_block_analog_diode/example/example_0127/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K | [B9](../../../functional_block_analog_rail_bias/example/example_0310/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_0311/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | R5 · 10K | [B11](../../../functional_block_configuration_address_bias/example/example_0012/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 32.768kHz | [B12](../../../functional_block_clock_crystal/example/example_0030/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP2 · 4 pads · 2.54 mm | [B13](../../../functional_block_connector_header/example/example_0540/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 6 pads · 2.54 mm | [B14](../../../functional_block_connector_header/example/example_0541/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 0.1uF | [B15](../../../functional_block_power_supply_bypass/example/example_0448/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R10 · 10K | [B16](../../../functional_block_programming_reset_bias/example/example_0033/README.md) |
<!-- pattern-examples:end -->
