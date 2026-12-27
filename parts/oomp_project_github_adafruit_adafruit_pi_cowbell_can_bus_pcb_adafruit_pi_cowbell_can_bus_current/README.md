# Adafruit PiCowbell CAN Bus

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_cowbell_can_bus_pcb_adafruit_pi_cowbell_can_bus_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_cowbell_can_bus_pcb_adafruit_pi_cowbell_can_bus_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **18 of 26 eligible references (69.2%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 100 other references. The PCB contains 88 footprints. The last render placed 18 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C14 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C6 | 2 | [`electronic_capacitor_0603_47_pico_farad`](https://oom.lt/electronic_capacitor_0603_47_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7, C8 | 2 | [`electronic_capacitor_0603_15_pico_farad`](https://oom.lt/electronic_capacitor_0603_15_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C10, C11 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_20_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0603_120_ohm`](https://oom.lt/electronic_resistor_0603_120_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CAN0 | 3.5mm | TERMBLOCK_1X3-3.5MM | Component family was inferred, but package size was not. |
| CB1 | PICOWBELL_THM | PICOWBELL_THM | Component family was inferred, but package size was not. |
| D1 | PESD1CAN | SOT23 | Component family was inferred, but package size was not. |
| IC1 | TJA1051T/3 | SOIC8_150MIL | No supported OOMP component family could be inferred. |
| IC2 | MCP2515/ST | SSOP20 | No supported OOMP component family could be inferred. |
| SW1 | RKB2 | BTN_RKB2_4.6X2.8 | No supported OOMP component family could be inferred. |
| U1 | AP3602 | SOT23-6 | No supported OOMP component family could be inferred. |
| Y1 | 16MHz 9pF | CRYSTAL_3.2X2.5 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **301 DRC violations** (69 errors and 232 warnings) and **37 unconnected items**. 8 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-PiCowbell-CAN-Bus-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_cowbell_can_bus_pcb_adafruit_pi_cowbell_can_bus_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [can_bus](../../navigation/board_pattern/can_bus/README.md) / [spi](../../navigation/board_pattern/can_bus/spi/README.md) / [adafruit](../../navigation/board_pattern/can_bus/spi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Pi Cowbell CAN Bus modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Clock](#clock-blocks) | [Power supply](#power-supply-blocks) | [Protection](#protection-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · CAN termination](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [can](../../navigation/functional_block/communication/can/README.md) / [termination](../../navigation/functional_block/communication/can/termination/README.md) / [adafruit](../../navigation/functional_block/communication/can/termination/adafruit/README.md) / [adaf_411239](../../navigation/functional_block/communication/can/termination/adafruit/adaf_411239/README.md) | [R4 120](https://oom.lt/electronic_resistor_0603_120_ohm) · TERM0 SOLDERJUMPER_CLOSED (unmatched) |
| [B7 · Mcp2515](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [can](../../navigation/functional_block/communication/can/README.md) / [mcp2515](../../navigation/functional_block/communication/can/mcp2515/README.md) / [adafruit](../../navigation/functional_block/communication/can/mcp2515/adafruit/README.md) / [adaf_411239](../../navigation/functional_block/communication/can/mcp2515/adafruit/adaf_411239/README.md) | IC2 MCP2515/ST (unmatched) |
| [B8 · Transceiver](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [can](../../navigation/functional_block/communication/can/README.md) / [transceiver](../../navigation/functional_block/communication/can/transceiver/README.md) / [adafruit](../../navigation/functional_block/communication/can/transceiver/adafruit/README.md) / [adaf_411239](../../navigation/functional_block/communication/can/transceiver/adafruit/adaf_411239/README.md) | IC1 TJA1051T/3 (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Crystal network](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal_network](../../navigation/functional_block/clock/crystal_network/README.md) / [adafruit](../../navigation/functional_block/clock/crystal_network/adafruit/README.md) / [adaf_411239](../../navigation/functional_block/clock/crystal_network/adafruit/adaf_411239/README.md) | Y1 16MHz 9pF (unmatched) · [C7 15pF](https://oom.lt/electronic_capacitor_0603_15_pico_farad) · [C8 15pF](https://oom.lt/electronic_capacitor_0603_15_pico_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · CAN supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [charge_pump](../../navigation/functional_block/power_supply/charge_pump/README.md) / [adafruit](../../navigation/functional_block/power_supply/charge_pump/adafruit/README.md) / [adaf_411239](../../navigation/functional_block/power_supply/charge_pump/adafruit/adaf_411239/README.md) | U1 AP3602 (unmatched) · [C3 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_411239](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_411239/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_411239_b20](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_411239_b20/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B21 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_411239_b21](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_411239_b21/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B22 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_411239_b22](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_411239_b22/README.md) | [C14 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B23 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_411239_b23](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_411239_b23/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · CAN protection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [can](../../navigation/functional_block/protection/can/README.md) / [adafruit](../../navigation/functional_block/protection/can/adafruit/README.md) / [adaf_411239](../../navigation/functional_block/protection/can/adafruit/adaf_411239/README.md) | D1 PESD1CAN (unmatched) · [C5 47pF](https://oom.lt/electronic_capacitor_0603_47_pico_farad) · [C6 47pF](https://oom.lt/electronic_capacitor_0603_47_pico_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_411239](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_411239/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_411239_b6](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_411239_b6/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_411239](../../navigation/functional_block/configuration/strap/adafruit/adaf_411239/README.md) | SJ1 SOLDERJUMPER_CLOSED (unmatched) |
| [B10 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_411239_b10](../../navigation/functional_block/configuration/strap/adafruit/adaf_411239_b10/README.md) | SJ5 SOLDERJUMPER_CLOSED (unmatched) |
| [B11 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_411239_b11](../../navigation/functional_block/configuration/strap/adafruit/adaf_411239_b11/README.md) | SJ6 SOLDERJUMPER_CLOSED (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Can](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [can](../../navigation/functional_block/connector/can/README.md) / [adafruit](../../navigation/functional_block/connector/can/adafruit/README.md) / [adaf_411239](../../navigation/functional_block/connector/can/adafruit/adaf_411239/README.md) | CAN0 3.5mm (unmatched) |
| [B13 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_411239](../../navigation/functional_block/connector/header/adafruit/adaf_411239/README.md) | [JP1 HEADER-1X20_70MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B14 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_411239_b14](../../navigation/functional_block/connector/header/adafruit/adaf_411239_b14/README.md) | [JP2 HEADER-1X20_70MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B15 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_411239_b15](../../navigation/functional_block/connector/header/adafruit/adaf_411239_b15/README.md) | [JP5 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B16 · Stemma qt](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_411239](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_411239/README.md) | [CONN1 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B17 · Pico](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [pico](../../navigation/functional_block/connector/pico/README.md) / [adafruit](../../navigation/functional_block/connector/pico/adafruit/README.md) / [adaf_411239](../../navigation/functional_block/connector/pico/adafruit/adaf_411239/README.md) | CB1 PICOWBELL_THM (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_411239](../../navigation/functional_block/input/switch/adafruit/adaf_411239/README.md) | SW1 RKB2 (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [adafruit](../../navigation/functional_block/programming/reset_bias/adafruit/README.md) / [adaf_411239](../../navigation/functional_block/programming/reset_bias/adafruit/adaf_411239/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=411239&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_411239](../../navigation/functional_block/test/contact/adafruit/adaf_411239/README.md) | TP1 TESTPOINTROUND1.5MM (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC2 TXCAN feeds IC1 TXD. RXD returns to RXCAN. TERM links R4 across the bus. Confirm IC1 fitted type given TJA1051 value and TCAN1051V symbol.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

25 blocks · 171 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

IC1 value TJA1051T/3 conflicts with TCAN1051V symbol. Check assembly record.
<!-- catalogue-blocks:end -->
