# Hardware/SparkFun_PWM_Shield

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **40 of 48 eligible references (83.3%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 57 other references. The PCB contains 57 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J9, JP0, JP1, JP2, JP3, JP4, JP5, JP6, JP7, JP8, JP10, JP11, JP12, JP13, JP14, JP15 | 16 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP21 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20, R21 | 17 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0402_240_ohm`](https://oom.lt/electronic_resistor_0402_240_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0402_715_ohm`](https://oom.lt/electronic_resistor_0402_715_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF | EIA3528 | Component family was inferred, but package size was not. |
| JP19 | SCREW | SCREWTERMINAL-3.5MM-2-NS | No supported OOMP component family could be inferred. |
| JP20 | JST | JST-2-PTH | No supported OOMP component family could be inferred. |
| R2 | R2 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| S1 | DPDT | AYZ0202 | No supported OOMP component family could be inferred. |
| U1 | ARDUINO_SHIELDNOLABELS | DUEMILANOVE_SHIELD_NOLABELS | No supported OOMP component family could be inferred. |
| U2 | V_REG_LD1085D2 | D2PACK_A | No supported OOMP component family could be inferred. |
| U3 | TLC5940-RHB | QFN-32 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/PWM_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_pwm_shield_spark_fun_pwm_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [driver_shield](../../navigation/board_pattern/driver_shield/README.md) / [pwm](../../navigation/board_pattern/driver_shield/pwm/README.md) / [sparkfun](../../navigation/board_pattern/driver_shield/pwm/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun PWM Shield modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Display](#display-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Supply adjustment](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0096](../functional_block_power_supply_linear_regulator/example/example_0096/README.md) | U2 V_REG_LD1085D2 (unmatched) · [R4 240](https://oom.lt/electronic_resistor_0402_240_ohm) · [R5 715](https://oom.lt/electronic_resistor_0402_715_ohm) |
| [B46 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1232](../functional_block_power_supply_bypass/example/example_1232/README.md) | C1 10uF (unmatched) |
| [B47 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1146](../functional_block_power_supply_bypass/example/example_1146/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · TLC5940-RHB](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [led_driver](../../navigation/functional_block/display/led_driver/README.md) / [tlc5940](../../navigation/functional_block/display/led_driver/tlc5940/README.md) / [example_0001](../functional_block_display_led_driver_tlc5940/example/example_0001/README.md) | U3 TLC5940-RHB (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1615](../functional_block_analog_rail_bias/example/example_1615/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B4 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1628](../functional_block_analog_rail_bias/example/example_1628/README.md) | [R10 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1629](../functional_block_analog_rail_bias/example/example_1629/README.md) | [R11 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1630](../functional_block_analog_rail_bias/example/example_1630/README.md) | [R12 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1631](../functional_block_analog_rail_bias/example/example_1631/README.md) | [R13 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1632](../functional_block_analog_rail_bias/example/example_1632/README.md) | [R14 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1633](../functional_block_analog_rail_bias/example/example_1633/README.md) | [R15 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1616](../functional_block_analog_rail_bias/example/example_1616/README.md) | [R16 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1617](../functional_block_analog_rail_bias/example/example_1617/README.md) | [R17 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1618](../functional_block_analog_rail_bias/example/example_1618/README.md) | [R18 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B13 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1619](../functional_block_analog_rail_bias/example/example_1619/README.md) | [R19 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B14 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1620](../functional_block_analog_rail_bias/example/example_1620/README.md) | [R20 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B15 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1621](../functional_block_analog_rail_bias/example/example_1621/README.md) | [R21 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B16 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1622](../functional_block_analog_rail_bias/example/example_1622/README.md) | [R3 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B17 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1623](../functional_block_analog_rail_bias/example/example_1623/README.md) | [R6 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B18 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1624](../functional_block_analog_rail_bias/example/example_1624/README.md) | [R7 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B19 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1625](../functional_block_analog_rail_bias/example/example_1625/README.md) | [R8 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B20 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1626](../functional_block_analog_rail_bias/example/example_1626/README.md) | [R9 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B21 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1627](../functional_block_analog_rail_bias/example/example_1627/README.md) | R2 R2 (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0839](../functional_block_configuration_strap/example/example_0839/README.md) | SJ2 VPRG (unmatched) |
| [B23 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0840](../functional_block_configuration_strap/example/example_0840/README.md) | SJ1 XERR (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0050](../functional_block_connector_arduino/example/example_0050/README.md) | U1 ARDUINO_SHIELDNOLABELS (unmatched) |
| [B25 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0347](../functional_block_connector_contact/example/example_0347/README.md) | JP20 JST (unmatched) |
| [B26 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0348](../functional_block_connector_contact/example/example_0348/README.md) | JP19 SCREW (unmatched) |
| [B27 · Control contacts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2398](../functional_block_connector_header/example/example_2398/README.md) | [JP9 M07](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B28 · PWM outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2399](../functional_block_connector_header/example/example_2399/README.md) | [J9 OUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B29 · PWM outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2400](../functional_block_connector_header/example/example_2400/README.md) | [JP0 OUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B30 · PWM outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2401](../functional_block_connector_header/example/example_2401/README.md) | [JP1 OUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B31 · PWM outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2402](../functional_block_connector_header/example/example_2402/README.md) | [JP10 OUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B32 · PWM outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2403](../functional_block_connector_header/example/example_2403/README.md) | [JP11 OUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B33 · PWM outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2404](../functional_block_connector_header/example/example_2404/README.md) | [JP12 OUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B34 · PWM outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2405](../functional_block_connector_header/example/example_2405/README.md) | [JP13 OUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B35 · PWM outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2406](../functional_block_connector_header/example/example_2406/README.md) | [JP14 OUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B36 · PWM outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2407](../functional_block_connector_header/example/example_2407/README.md) | [JP15 OUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B37 · PWM outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2408](../functional_block_connector_header/example/example_2408/README.md) | [JP2 OUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B38 · PWM outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2409](../functional_block_connector_header/example/example_2409/README.md) | [JP3 OUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B39 · PWM outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2410](../functional_block_connector_header/example/example_2410/README.md) | [JP4 OUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B40 · PWM outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2411](../functional_block_connector_header/example/example_2411/README.md) | [JP5 OUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B41 · PWM outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2412](../functional_block_connector_header/example/example_2412/README.md) | [JP6 OUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B42 · PWM outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2413](../functional_block_connector_header/example/example_2413/README.md) | [JP7 OUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B43 · PWM outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2414](../functional_block_connector_header/example/example_2414/README.md) | [JP8 OUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B44 · Input supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2415](../functional_block_connector_header/example/example_2415/README.md) | [JP21 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B45 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97870e&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0615](../functional_block_input_switch/example/example_0615/README.md) | S1 DPDT (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J9 carries OUT9. JP9 carries SOUT and clocks. Check S1 before using VCC.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

47 blocks · 177 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B24) | Arduino PWM control | SIN and SCLK feed the serial path alongside BLANK, GSCLK and XLAT. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B27) | Control contacts | SOUT, GSCLK, SCLK, XLAT and BLANK reach U3. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B28) | PWM outputs | OUT9 reaches U3 and R15 alongside VCC and ground. |
| [JP0](oomp_normalized/presentation/functional_blocks.html#B29) | PWM outputs | OUT0 reaches U3 and R6 alongside VCC and ground. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B30) | PWM outputs | OUT1 reaches U3 and R7 alongside VCC and ground. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B31) | PWM outputs | OUT10 reaches U3 and R16 alongside VCC and ground. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B32) | PWM outputs | OUT11 reaches U3 and R17 alongside VCC and ground. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B33) | PWM outputs | OUT12 reaches U3 and R18 alongside VCC and ground. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B34) | PWM outputs | OUT13 reaches U3 and R19 alongside VCC and ground. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B35) | PWM outputs | OUT14 reaches U3 and R20 alongside VCC and ground. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B36) | PWM outputs | OUT15 reaches U3 and R21 alongside VCC and ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B37) | PWM outputs | OUT2 reaches U3 and R8 alongside VCC and ground. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B38) | PWM outputs | OUT3 reaches U3 and R9 alongside VCC and ground. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B39) | PWM outputs | OUT4 reaches U3 and R10 alongside VCC and ground. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B40) | PWM outputs | OUT5 reaches U3 and R11 alongside VCC and ground. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B41) | PWM outputs | OUT6 reaches U3 and R12 alongside VCC and ground. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B42) | PWM outputs | OUT7 reaches U3 and R13 alongside VCC and ground. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B43) | PWM outputs | OUT8 reaches U3 and R14 alongside VCC and ground. |
| [JP21](oomp_normalized/presentation/functional_blocks.html#B44) | Input supply | VIN reaches S1 with a ground contact. |
<!-- catalogue-blocks:end -->
