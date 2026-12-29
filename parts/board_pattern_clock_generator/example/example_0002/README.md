<!-- pattern-examples:start -->
# Adafruit Si5351 A · example_0002

[board_pattern_clock_generator](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_si5351_a_clock_generator_breakout_pcb_adafruit_si5351_a_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef6f1a)

[<img src="../../../oomp_project_github_adafruit_adafruit_si5351_a_clock_generator_breakout_pcb_adafruit_si5351_a_current/oomp_normalized/presentation/module_square.svg" width="540" alt="ef6f1a modules">](../../../oomp_project_github_adafruit_adafruit_si5351_a_clock_generator_breakout_pcb_adafruit_si5351_a_current/README.md#inside-the-board)

Source · adafruit · ef6f1a · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_si5351_a_clock_generator_breakout_pcb_adafruit_si5351_a_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0049/README.md), [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0068/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9193/README.md) | U2 · RT9193<br>Input bypass C5 · Output bypass C3 | [B3](../../../functional_block_power_supply_linear_regulator_rt9193/example/example_0008/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 25MHz | [B4](../../../functional_block_clock_crystal/example/example_0060/README.md) |
| [Generator](../../../../navigation/functional_block/clock/generator/si5351/README.md) | U1 · Si5351A-B-GT<br>Local bypass C1 (inferred) | [B5](../../../functional_block_clock_generator_si5351/example/example_0001/README.md), [B10](../../../functional_block_power_supply_bypass/example/example_0757/README.md) |
| [Coaxial](../../../../navigation/functional_block/connector/coaxial/README.md) | 3 × SMACONNECTOR_EDGE | [B6](../../../functional_block_connector_coaxial/example/example_0004/README.md), [B7](../../../functional_block_connector_coaxial/example/example_0005/README.md), [B8](../../../functional_block_connector_coaxial/example/example_0006/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 7 pads · 2.54 mm | [B9](../../../functional_block_connector_header/example/example_1188/README.md) |
| [VDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C2 · 0.47uF | [B11](../../../functional_block_power_supply_bypass/example/example_0757/README.md) |
<!-- pattern-examples:end -->
