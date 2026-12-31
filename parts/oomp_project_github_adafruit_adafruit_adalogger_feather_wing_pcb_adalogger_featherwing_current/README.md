# adalogger featherwing

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_adalogger_feather_wing_pcb_adalogger_featherwing_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_adalogger_feather_wing_pcb_adalogger_featherwing_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **13 of 17 eligible references (76.5%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 24 footprints. The last render placed 8 component models. Check model coverage for B1, MS1, SW1, JP3, X4, Y1, SDCS0, INT1, IC1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IC1 | 1 | [`electronic_ic_clock_management_real_time_clock_calendar_soic_8_nxp_pcf8523t_1_118`](https://oom.lt/electronic_ic_clock_management_real_time_clock_calendar_soic_8_nxp_pcf8523t_1_118) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| INT1, JP3, SDCS0 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_11_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| SW1 | 1 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, probable geometry. Representative family only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | cr1220 | CR1220-2 | No supported OOMP component family could be inferred. |
| MS1 | FEATHERWING_NODIM | FEATHERWING_NODIM | No supported OOMP component family could be inferred. |
| X4 | microsd | MICROSD | No supported OOMP component family could be inferred. |
| Y1 | 32khz | CRYSTAL_8X3.8 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **133 DRC violations** (41 errors and 92 warnings) and **14 unconnected items**. 6 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Adalogger-FeatherWing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f0b62) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_adalogger_feather_wing_pcb_adalogger_featherwing_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [data_logger](../../navigation/board_pattern/data_logger/README.md) / [rtc](../../navigation/board_pattern/data_logger/rtc/README.md) / [example_0005](../board_pattern_data_logger_rtc/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="adalogger featherwing modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0329/README.md) · [SPI](../interface_digital_spi/example/example_0145/README.md) · [UART](../interface_digital_uart/example/example_0170/README.md) |
| [Form factor](../form_factor/README.md) | [FeatherWing](../form_factor_feather_wing/example/example_0011/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0147/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0288/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0105/README.md) |

[Realtime](#circuit-1) | [Pullups · I²C](#circuit-2) | [Coin cell](#circuit-3) | [Chip select](#circuit-4) | [Pullup](#circuit-5) | [GPIO header](#circuit-6) | [Data only header](#circuit-7) | [Power header](#circuit-8) | [Power and data header](#circuit-9) | [Removable](#circuit-10) | [+3V3 rail bypass](#circuit-11) | [Reset](#circuit-12)

<a name="circuit-1"></a>
### Realtime · IC1 · PCF8523T

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Realtime · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f0b62&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [realtime](../../navigation/functional_block/clock/realtime/README.md) / [pcf8523](../../navigation/functional_block/clock/realtime/pcf8523/README.md) / [example_0004](../functional_block_clock_realtime_pcf8523/example/example_0004/README.md)<br>↳ Local bypass · C1 10uF · Net-(IC1-VDD) to GND | [IC1 PCF8523T](https://oom.lt/electronic_ic_clock_management_real_time_clock_calendar_soic_8_nxp_pcf8523t_1_118) · [R4 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · Y1 32khz (unmatched) |

<a name="circuit-2"></a>
### Pullups · I²C · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f0b62&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0027](../functional_block_communication_i2c_pullups/example/example_0027/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### Coin cell · B1 · cr1220

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Coin cell · B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f0b62&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [example_0008](../functional_block_battery_coin_cell/example/example_0008/README.md) | B1 cr1220 (unmatched) |

<a name="circuit-4"></a>
### Chip select · SJ1 · SOLDERJUMPER_CLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Chip select · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f0b62&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [chip_select](../../navigation/functional_block/configuration/chip_select/README.md) / [example_0009](../functional_block_configuration_chip_select/example/example_0009/README.md) | SJ1 SOLDERJUMPER_CLOSED (unmatched) |

<a name="circuit-5"></a>
### Pullup · R3 · 100K

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Pullup · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f0b62&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0014](../functional_block_configuration_pullup/example/example_0014/README.md) | [R3 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-6"></a>
### GPIO header · 11 pads · 2.54 mm · 16 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f0b62&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0423](../functional_block_connector_header/example/example_0423/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 HEADER-1X11](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B7 · GPIO header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f0b62&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0425](../functional_block_connector_header/example/example_0425/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP2 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |

<a name="circuit-7"></a>
### Data only header · 2 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Data only header · INT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f0b62&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0426](../functional_block_connector_header/example/example_0426/README.md)<br>INT1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [INT1 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B10 · Data only header · SDCS0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f0b62&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0424](../functional_block_connector_header/example/example_0424/README.md)<br>SDCS0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [SDCS0 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-8"></a>
### Power header · JP3 · 1 pads

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Power header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f0b62&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0039](../functional_block_connector_header/example/example_0039/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | [JP3 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-9"></a>
### Power and data header · MS1 · 30 pads

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Power and data header · MS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f0b62&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [feather](../../navigation/functional_block/connector/header/feather/README.md) / [example_0008](../functional_block_connector_header_feather/example/example_0008/README.md)<br>MS1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) | MS1 FEATHERWING_NODIM (unmatched) |

<a name="circuit-10"></a>
### Removable · X4 · microsd

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Removable · X4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f0b62&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [microsd](../../navigation/functional_block/memory/removable/microsd/README.md) / [spi](../../navigation/functional_block/memory/removable/microsd/spi/README.md) / [example_0002](../functional_block_memory_removable_microsd_spi/example/example_0002/README.md) | X4 microsd (unmatched) |

<a name="circuit-11"></a>
### +3V3 rail bypass · C2 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · +3V3 rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f0b62&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0577](../functional_block_power_supply_bypass/example/example_0577/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-12"></a>
### Reset · SW1 · KMR2

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Reset · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f0b62&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0059](../functional_block_programming_reset/example/example_0059/README.md) | [SW1 KMR2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

PCF8523 backup takes CR1220 separately from VBAT. SJ1 links GPIO10 to SD_CS. Card detect has no assigned signal.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 100 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B6) | RTC and select | SCL and SDA reach IC1. CS may reach SD_CS via SJ1. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B7) | Feather I/O | SPI, RX, TX and analog contacts pass directly to MS1 along with reset and power. |
| [INT1](oomp_normalized/presentation/functional_blocks.html#B8) | RTC alert | IC1 INT1/CLK reaches this pad. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B9) | Host battery | VBAT goes directly to MS1. |
| [SDCS0](oomp_normalized/presentation/functional_blocks.html#B10) | Card select | SD_CS goes to X4 and R3. SJ1 may link it to GPIO10. |
| [MS1](oomp_normalized/presentation/functional_blocks.html#B11) | Feather host | I²C reaches IC1. SPI reaches X4 with selectable CS. RX and TX pass through JP2. |
<!-- catalogue-blocks:end -->
