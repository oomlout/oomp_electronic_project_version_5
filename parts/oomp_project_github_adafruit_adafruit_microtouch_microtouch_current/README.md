# PCB/microtouch

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_microtouch_microtouch_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_microtouch_microtouch_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **24 of 38 eligible references (63.2%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 38 other references. The PCB contains 42 footprints. The last render placed 23 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_18_pico_farad`](https://oom.lt/electronic_capacitor_0805_18_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C5, C6, C8 | 4 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2, R8, R9, R10, R11 | 6 | [`electronic_resistor_0805_22_ohm`](https://oom.lt/electronic_resistor_0805_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4, R14, R15, R16 | 5 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R7 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6, R12, R13 | 3 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R17 | 1 | [`electronic_resistor_0805_4700_ohm`](https://oom.lt/electronic_resistor_0805_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| ACCELEROMERTER0 | MMA7455 | LGA | No supported OOMP component family could be inferred. |
| C4 | 10uF | A_3216-18R | The exact normalized component is not present in the OOMP parts directory. |
| ISP0 | ISP | MA03-2 | No supported OOMP component family could be inferred. |
| JP1 | BATT | JSTPH2 | No supported OOMP component family could be inferred. |
| LDO0 | LP298XS | SOT23-5L | No supported OOMP component family could be inferred. |
| LIPO0 | MCP73811/2 | SOT23-5L | No supported OOMP component family could be inferred. |
| Q1 | PN2222 | SOT23-BEC | Component family was inferred, but package size was not. |
| RESET/BOOT0 | EVQQ2 | EVQ-Q2 | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | MICROSD | MICRO-SD-SOCKET-PP | No supported OOMP component family could be inferred. |
| U2 | KSSMINISWITCH | KSSMINI | No supported OOMP component family could be inferred. |
| U$1 | ATMEGA32U4 | TQFP44 | No supported OOMP component family could be inferred. |
| U$2 | LCD37 | LCD371MM | No supported OOMP component family could be inferred. |
| X1 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |
| X2 | 16Mhz | NX5032 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **118 DRC violations** (63 errors and 55 warnings) and **31 unconnected items**. 15 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit_Microtouch)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_microtouch_microtouch_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [controller](../../navigation/board_pattern/controller/README.md) / [touchscreen](../../navigation/board_pattern/controller/touchscreen/README.md) / [adafruit](../../navigation/board_pattern/controller/touchscreen/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Microtouch modules">](oomp_normalized/presentation/module_square.svg)

[Battery](#battery-blocks) | [Clock](#clock-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Display](#display-blocks) | [Power supply](#power-supply-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Memory](#memory-blocks) | [Programming](#programming-blocks)

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charge control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [adafruit](../../navigation/functional_block/battery/charger/adafruit/README.md) / [adaf_ea755f](../../navigation/functional_block/battery/charger/adafruit/adaf_ea755f/README.md) | LIPO0 MCP73811/2 (unmatched) · [R17 4.7K](https://oom.lt/electronic_resistor_0805_4700_ohm) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Crystal load](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [adafruit](../../navigation/functional_block/clock/crystal/adafruit/README.md) / [adaf_ea755f](../../navigation/functional_block/clock/crystal/adafruit/adaf_ea755f/README.md) | X2 16Mhz (unmatched) · [C1 18pf](https://oom.lt/electronic_capacitor_0805_18_pico_farad) · [C2 18pf](https://oom.lt/electronic_capacitor_0805_18_pico_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_ea755f](../../navigation/functional_block/indicator/activity/adafruit/adaf_ea755f/README.md) | [LED1 RED](https://oom.lt/electronic_led_0805_red) · [R5 1k](https://oom.lt/electronic_resistor_0805_1000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · ATMEGA32U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega32u4](../../navigation/functional_block/controller/microcontroller/atmega32u4/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/atmega32u4/adafruit/README.md) / [adaf_ea755f](../../navigation/functional_block/controller/microcontroller/atmega32u4/adafruit/adaf_ea755f/README.md) | U$1 ATMEGA32U4 (unmatched) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · LCD37](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [adafruit](../../navigation/functional_block/display/panel/adafruit/README.md) / [adaf_ea755f](../../navigation/functional_block/display/panel/adafruit/adaf_ea755f/README.md) | U$2 LCD37 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · LP298XS](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [lp298](../../navigation/functional_block/power_supply/linear_regulator/lp298/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/lp298/adafruit/README.md) / [adaf_ea755f](../../navigation/functional_block/power_supply/linear_regulator/lp298/adafruit/adaf_ea755f/README.md) | LDO0 LP298XS (unmatched) · [C4 10uF](https://oom.lt/electronic_capacitor_3216_10_micro_farad) (candidate) · [C3 1uf](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B30 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_ea755f](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_ea755f/README.md) | [C6 1uf](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · MMA7455](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [mma7455](../../navigation/functional_block/sensor/motion/mma7455/README.md) / [adafruit](../../navigation/functional_block/sensor/motion/mma7455/adafruit/README.md) / [adaf_ea755f](../../navigation/functional_block/sensor/motion/mma7455/adafruit/adaf_ea755f/README.md) | ACCELEROMERTER0 MMA7455 (unmatched) · [C5 1uf](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_ea755f](../../navigation/functional_block/analog/capacitor/adafruit/adaf_ea755f/README.md) | [C8 1uf](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_ea755f](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_ea755f/README.md) | [R13 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_ea755f_b10](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_ea755f_b10/README.md) | [R6 100k](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_ea755f_b11](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_ea755f_b11/README.md) | [R14 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_ea755f_b12](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_ea755f_b12/README.md) | [R16 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B13 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_ea755f_b13](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_ea755f_b13/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B14 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_ea755f_b14](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_ea755f_b14/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B15 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_ea755f](../../navigation/functional_block/analog/resistor/adafruit/adaf_ea755f/README.md) | [R12 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B16 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_ea755f_b16](../../navigation/functional_block/analog/resistor/adafruit/adaf_ea755f_b16/README.md) | [R7 1k](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B17 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_ea755f_b17](../../navigation/functional_block/analog/resistor/adafruit/adaf_ea755f_b17/README.md) | [R1 22](https://oom.lt/electronic_resistor_0805_22_ohm) |
| [B18 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_ea755f_b18](../../navigation/functional_block/analog/resistor/adafruit/adaf_ea755f_b18/README.md) | [R10 22](https://oom.lt/electronic_resistor_0805_22_ohm) |
| [B19 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_ea755f_b19](../../navigation/functional_block/analog/resistor/adafruit/adaf_ea755f_b19/README.md) | [R11 22](https://oom.lt/electronic_resistor_0805_22_ohm) |
| [B20 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_ea755f_b20](../../navigation/functional_block/analog/resistor/adafruit/adaf_ea755f_b20/README.md) | [R2 22](https://oom.lt/electronic_resistor_0805_22_ohm) |
| [B21 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_ea755f_b21](../../navigation/functional_block/analog/resistor/adafruit/adaf_ea755f_b21/README.md) | [R8 22](https://oom.lt/electronic_resistor_0805_22_ohm) |
| [B22 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_ea755f_b22](../../navigation/functional_block/analog/resistor/adafruit/adaf_ea755f_b22/README.md) | [R9 22](https://oom.lt/electronic_resistor_0805_22_ohm) |
| [B23 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [adafruit](../../navigation/functional_block/analog/transistor/adafruit/README.md) / [adaf_ea755f](../../navigation/functional_block/analog/transistor/adafruit/adaf_ea755f/README.md) | Q1 PN2222 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_ea755f](../../navigation/functional_block/connector/contact/adafruit/adaf_ea755f/README.md) | JP1 BATT (unmatched) |
| [B25 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [isp](../../navigation/functional_block/connector/header/isp/README.md) / [adafruit](../../navigation/functional_block/connector/header/isp/adafruit/README.md) / [adaf_ea755f](../../navigation/functional_block/connector/header/isp/adafruit/adaf_ea755f/README.md) | ISP0 ISP (unmatched) |
| [B26 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_ea755f](../../navigation/functional_block/connector/usb/adafruit/adaf_ea755f/README.md) | X1 USBSMD (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_ea755f](../../navigation/functional_block/input/switch/adafruit/adaf_ea755f/README.md) | RESET/BOOT0 EVQQ2 (unmatched) |
| [B28 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_ea755f_b28](../../navigation/functional_block/input/switch/adafruit/adaf_ea755f_b28/README.md) | U2 KSSMINISWITCH (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B29 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [adafruit](../../navigation/functional_block/memory/removable/adafruit/README.md) / [adaf_ea755f](../../navigation/functional_block/memory/removable/adafruit/adaf_ea755f/README.md) | U1 MICROSD (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [adafruit](../../navigation/functional_block/programming/reset_bias/adafruit/README.md) / [adaf_ea755f](../../navigation/functional_block/programming/reset_bias/adafruit/adaf_ea755f/README.md) | [R15 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Binary source. Converted USB, display, accelerometer and card paths are visible. Verify original pin and jumper assignments.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

31 blocks · 191 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [ISP0](oomp_normalized/presentation/functional_blocks.html#B25) | AVR programming | MISO, MOSI, SCLK and RESET accompany VCC and ground in the converted netlist. |
<!-- catalogue-blocks:end -->
