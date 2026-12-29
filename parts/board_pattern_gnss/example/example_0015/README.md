<!-- pattern-examples:start -->
# Spark Fun GPS Evaluation Board GP 2106 · example_0015

[board_pattern_gnss](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_gps_evaluation_board_gp_2106_spark_fun_gps_evaluation_board_gp_2106_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=55b93e)

[<img src="../../../oomp_project_github_sparkfun_gps_evaluation_board_gp_2106_spark_fun_gps_evaluation_board_gp_2106_current/oomp_normalized/presentation/module_square.svg" width="540" alt="55b93e modules">](../../../oomp_project_github_sparkfun_gps_evaluation_board_gp_2106_spark_fun_gps_evaluation_board_gp_2106_current/README.md#inside-the-board)

Source · sparkfun · 55b93e · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_gps_evaluation_board_gp_2106_spark_fun_gps_evaluation_board_gp_2106_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · uart

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Gnss](../../../../navigation/functional_block/level_translation/mosfet/gnss/README.md) | 4 × MOSFET-NCHANNELSMD | [B1](../../../functional_block_level_translation_mosfet_gnss/example/example_0001/README.md), [B2](../../../functional_block_level_translation_mosfet_gnss/example/example_0002/README.md), [B3](../../../functional_block_level_translation_mosfet_gnss/example/example_0003/README.md), [B4](../../../functional_block_level_translation_mosfet_gnss/example/example_0004/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | LED1 · red | [B5](../../../functional_block_indicator_activity/example/example_0554/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U2 · V_REG_LDOSMD2<br>Input bypass C3 · Input bypass C4 · Output bypass C1 · Output bypass C2 | [B6](../../../functional_block_power_supply_linear_regulator/example/example_0068/README.md) |
| [Gnss](../../../../navigation/functional_block/communication/gnss/gp2106/README.md) | U1 · GP-2106 | [B7](../../../functional_block_communication_gnss_gp2106/example/example_0001/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | 2 × 1 pads | [B8](../../../functional_block_connector_header/example/example_1864/README.md), [B9](../../../functional_block_connector_header/example/example_1865/README.md) |
| [Uart](../../../../navigation/functional_block/connector/uart/README.md) | JP6 · FTDI_BASICPTH | [B10](../../../functional_block_connector_uart/example/example_0017/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S1 · SWITCH-MOMENTARY-2SMD | [B11](../../../functional_block_input_switch/example/example_0522/README.md) |
<!-- pattern-examples:end -->
