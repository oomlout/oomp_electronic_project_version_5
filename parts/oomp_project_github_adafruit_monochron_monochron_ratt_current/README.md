# pcb/ratt

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_monochron_monochron_ratt_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_monochron_monochron_ratt_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **4 of 36 eligible references (11.1%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 33 footprints. The last render placed 3 component models. Check model coverage for R8, R5, TM1, IC1, BAT0, S1, R1, U$1, R3, R7, R2'0, IC2, R2, D1, R4, IC3, SW1, Q1, R10, IC2'0, S3, S2, R6, LED1, R9, C5, C1, ISP0.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| IC3 | 1 | [`electronic_ic_clock_management_real_time_clock_calendar_dip_8_maxim_integrated_ds1307n_plus`](https://oom.lt/electronic_ic_clock_management_real_time_clock_calendar_dip_8_maxim_integrated_ds1307n_plus) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_14_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT0 | CR1220 | CR1220-THM | No supported OOMP component family could be inferred. |
| C1 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C2 | 10uF/25V | E2,5-6E | Component family was inferred, but package size was not. |
| C3 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C4 | 100/6VuF | E2,5-6E | Component family was inferred, but package size was not. |
| C5 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| D1 | 1N4004 | DO41-10 | Component family was inferred, but package size was not. |
| IC1 | ATMEGA168-20P | DIL28-3 | No supported OOMP component family could be inferred. |
| IC2 | 78L05Z | TO92 | No supported OOMP component family could be inferred. |
| IC2'0 | 7805T | TO220H | No supported OOMP component family could be inferred. |
| ISP0 | ISP | 2X03 | No supported OOMP component family could be inferred. |
| J1 | 2.1MMJACK | PJ-102A | No supported OOMP component family could be inferred. |
| LED1 | Red | LED3MM | Component family was inferred, but package size was not. |
| Q1 | 32.768 | TC38H | Component family was inferred, but package size was not. |
| R1 | 1k | 0207_10 | Component family was inferred, but package size was not. |
| R2 | 100 | 0207_10 | Component family was inferred, but package size was not. |
| R2'0 | 100 | 0207_10 | Component family was inferred, but package size was not. |
| R3 | 1K | 0207_10 | Component family was inferred, but package size was not. |
| R4 | 1K | 0207_10 | Component family was inferred, but package size was not. |
| R5 | 1K | 0207_10 | Component family was inferred, but package size was not. |
| R6 | 1K | 0207_10 | Component family was inferred, but package size was not. |
| R7 | 1K | 0207_10 | Component family was inferred, but package size was not. |
| R8 | 2.2k | 0207_10 | Component family was inferred, but package size was not. |
| R9 | 2.2k | 0207_10 | Component family was inferred, but package size was not. |
| R10 | 10K | 0207_10 | Component family was inferred, but package size was not. |
| S1 | 31-XX | B3F-31XX | No supported OOMP component family could be inferred. |
| S2 | 31-XX | B3F-31XX | No supported OOMP component family could be inferred. |
| S3 | 31-XX | B3F-31XX | No supported OOMP component family could be inferred. |
| SP1 | SPEAKER/PS12 | PS12 | No supported OOMP component family could be inferred. |
| SW1 | OS102011MA1Q | OS102011MA1Q | No supported OOMP component family could be inferred. |
| TM1 | 10K | CA6H | No supported OOMP component family could be inferred. |
| U$1 | TS12864A | TS12864 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **978 DRC violations** (810 errors and 168 warnings) and **54 unconnected items**. 28 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/monochron)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_monochron_monochron_ratt_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [example_0007](../board_pattern_display/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Monochron Ratt modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0207/README.md) · [SPI](../interface_digital_spi/example/example_0080/README.md) · [UART](../interface_digital_uart/example/example_0103/README.md) · [In-system programming](../interface_programming_isp/example/example_0005/README.md) |
| [Connector standard](../connector_standard/README.md) | [AVR ISP](../connector_standard_programming_avr_isp/example/example_0005/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0089/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0152/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0178/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0156/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0065/README.md) |

**Still to verify** · split or absent net GND at BAT0.- &#124; split or absent net Net-(BAT0-+1) at BAT0.+2 &#124; unexpected copper BAT0.+1 &#124; split or absent net +9V at C1.1 &#124; missing pad C2.+ &#124; split or absent net +9V at C2.+ &#124; missing pad C2.- &#124; split or absent net GND at C2.- &#124; missing pad C3.2 &#124; split or absent net GND at C3.2 &#124; missing pad C3.1 &#124; split or absent net VCC at C3.1 &#124; missing pad C4.- &#124; split or absent net GND at C4.- &#124; missing pad C4.+ &#124; split or absent net VCC at C4.+ &#124; split or absent net Net-(C5-Pad1) at C5.1 &#124; split or absent net RST at C5.2 &#124; split or absent net Net-(D1-PadA) at D1.A &#124; split or absent net ALARM_SW at IC1.9 &#124; split or absent net DB0 at IC1.14 &#124; split or absent net DB1 at IC1.15 &#124; split or absent net DB2 at IC1.16 &#124; split or absent net DB4 at IC1.6 &#124; split or absent net DB5 at IC1.11 &#124; split or absent net DB6 at IC1.12 &#124; split or absent net DB7 at IC1.13 &#124; split or absent net GND at IC1.22 &#124; split or absent net GND at IC1.8 &#124; split or absent net LCD_CS0 at IC1.23 &#124; split or absent net LCD_RS at IC1.10 &#124; split or absent net MISO at IC1.18 &#124; split or absent net MOSI at IC1.17 &#124; split or absent net PC1 at IC1.24 &#124; split or absent net SCK at IC1.19 &#124; split or absent net SCL at IC1.28 &#124; split or absent net SDA at IC1.27 &#124; split or absent net SPK at IC1.26 &#124; split or absent net SWITCHES at IC1.25 &#124; split or absent net VCC at IC1.20 &#124; split or absent net VCC at IC1.21 &#124; split or absent net VCC at IC1.7 &#124; split or absent net +9V at IC2.3 &#124; split or absent net GND at IC2.2 &#124; split or absent net +9V at IC2'0.1 &#124; split or absent net GND at IC2'0.2 &#124; split or absent net VCC at IC2'0.3 &#124; split or absent net GND at IC3.4 &#124; split or absent net Net-(BAT0-+1) at IC3.3 &#124; split or absent net SCL at IC3.6 &#124; split or absent net SDA at IC3.5 &#124; split or absent net VCC at IC3.8 &#124; split or absent net GND at ISP0.6 &#124; split or absent net MOSI at ISP0.4 &#124; split or absent net RST at ISP0.5 &#124; split or absent net SCK at ISP0.3 &#124; split or absent net VCC at ISP0.2 &#124; missing pad J1.RING &#124; split or absent net GND at J1.RING &#124; missing pad J1.RING_SW &#124; split or absent net GND at J1.RING_SW &#124; missing pad J1.TIP &#124; split or absent net Net-(D1-PadA) at J1.TIP &#124; split or absent net GND at JP1.8 &#124; split or absent net LCD_CS1 at JP1.4 &#124; split or absent net PD3 at JP1.5 &#124; split or absent net RST at JP1.1 &#124; split or absent net RXD at JP1.2 &#124; split or absent net TXD at JP1.3 &#124; split or absent net VCC at JP1.7 &#124; split or absent net GND at JP2.8 &#124; split or absent net LCD_CS0 at JP2.9 &#124; split or absent net MISO at JP2.4 &#124; split or absent net MOSI at JP2.3 &#124; split or absent net PC1 at JP2.10 &#124; split or absent net SCK at JP2.5 &#124; split or absent net SCL at JP2.14 &#124; split or absent net SDA at JP2.13 &#124; split or absent net SPK at JP2.12 &#124; split or absent net SWITCHES at JP2.11 &#124; split or absent net VCC at JP2.6 &#124; split or absent net VCC at JP2.7 &#124; split or absent net GND at JP3.1 &#124; split or absent net Net-(C5-Pad1) at JP3.6 &#124; split or absent net TXD at JP3.5 &#124; unexpected copper JP3.2 &#124; split or absent net VCC at LED1.A &#124; split or absent net Net-(IC3-X1) at Q1.2 &#124; split or absent net Net-(IC3-X2) at Q1.1 &#124; split or absent net VCC at R2.1 &#124; split or absent net A at R2'0.2 &#124; split or absent net PD3 at R2'0.1 &#124; split or absent net VCC at R3.2 &#124; split or absent net Net-(S2-P) at R4.1 &#124; split or absent net SWITCHES at R4.2 &#124; split or absent net GND at R6.1 &#124; split or absent net Net-(S3-P) at R6.2 &#124; split or absent net ALARM_SW at R7.2 &#124; split or absent net VCC at R8.2 &#124; split or absent net VCC at R9.1 &#124; split or absent net RST at R10.2 &#124; split or absent net VCC at R10.1 &#124; split or absent net GND at S1.2 &#124; split or absent net SWITCHES at S1.1 &#124; split or absent net Net-(S2-P) at S2.1 &#124; split or absent net GND at S3.2 &#124; split or absent net Net-(S3-P) at S3.1 &#124; split or absent net GND at SP1.P$1 &#124; split or absent net ALARM_SW at SW1.2 &#124; split or absent net GND at SW1.1 &#124; unexpected copper SW1.MT2 &#124; split or absent net Net-(U$1-VO) at TM1.S &#124; split or absent net A at U$1.19 &#124; split or absent net DB0 at U$1.7 &#124; split or absent net DB1 at U$1.8 &#124; split or absent net DB2 at U$1.9 &#124; split or absent net DB3 at U$1.10 &#124; split or absent net DB4 at U$1.11 &#124; split or absent net DB5 at U$1.12 &#124; split or absent net DB6 at U$1.13 &#124; split or absent net DB7 at U$1.14 &#124; split or absent net GND at U$1.1 &#124; split or absent net GND at U$1.20 &#124; split or absent net LCD_CS0 at U$1.15 &#124; split or absent net LCD_CS1 at U$1.16 &#124; split or absent net LCD_RS at U$1.4 &#124; split or absent net MISO at U$1.6 &#124; split or absent net Net-(U$1-VO) at U$1.3 &#124; split or absent net SCK at U$1.5 &#124; split or absent net VCC at U$1.17 &#124; split or absent net VCC at U$1.2 &#124; split or absent net VEE at U$1.18 &#124; terminal difference GND &#91;('BAT0', '-'), ('C2', '-'), ('C3', '2'), ('C4', '-'), ('IC1', '22'), ('IC1', '8'), ('IC2', '2'), ("IC2'0", '2'), ('IC3', '4'), ('ISP0', '6'), ('J1', 'RING'), ('J1', 'RING_SW'), ('JP1', '8'), ('JP2', '8'), ('JP3', '1'), ('R6', '1'), ('S1', '1'), ('S1', '2'), ('S3', '2'), ('SP1', 'P$1'), ('SW1', '1'), ('U$1', '1'), ('U$1', '20')&#93; &#124; terminal difference Net-(BAT0-+1) &#91;('BAT0', '+2'), ('IC3', '3')&#93; &#124; terminal difference +9V &#91;('C1', '1'), ('C2', '+'), ('IC2', '3'), ("IC2'0", '1'), ('S2', '1')&#93; &#124; terminal difference VCC &#91;('C3', '1'), ('C4', '+'), ('IC1', '2'), ('IC1', '20'), ('IC1', '21'), ('IC1', '7'), ("IC2'0", '3'), ('IC3', '2'), ('IC3', '8'), ('ISP0', '1'), ('ISP0', '2'), ('JP1', '4'), ('JP1', '7'), ('JP2', '6'), ('JP2', '7'), ('JP3', '4'), ('LED1', 'A'), ('R10', '1'), ('R2', '1'), ("R2'0", '2'), ('R3', '2'), ('R8', '1'), ('R8', '2'), ('R9', '1'), ('SP1', 'P$2'), ('SW1', '2'), ('TM1', 'E'), ('U$1', '17'), ('U$1', '2')&#93; &#124; terminal difference Net-(C5-Pad1) &#91;('C5', '1'), ('JP3', '6')&#93; &#124; terminal difference RST &#91;('C5', '2'), ('ISP0', '5'), ('JP1', '1'), ('R10', '2')&#93; &#124; terminal difference Net-(D1-PadA) &#91;('D1', 'A'), ('J1', 'TIP')&#93; &#124; terminal difference ALARM_SW &#91;('IC1', '9'), ('R7', '2'), ('SW1', '2')&#93; &#124; terminal difference DB0 &#91;('IC1', '14'), ('U$1', '7')&#93; &#124; terminal difference DB1 &#91;('IC1', '15'), ('IC1', '4'), ('U$1', '8')&#93; &#124; terminal difference DB2 &#91;('IC1', '16'), ('JP1', '11'), ('U$1', '9')&#93; &#124; terminal difference DB4 &#91;('IC1', '6'), ('U$1', '11')&#93; &#124; terminal difference DB5 &#91;('IC1', '11'), ('JP2', '2'), ('U$1', '12')&#93; &#124; terminal difference DB6 &#91;('IC1', '12'), ('R3', '2'), ('U$1', '13')&#93; &#124; terminal difference DB7 &#91;('IC1', '13'), ('R3', '1'), ('U$1', '14')&#93; &#124; terminal difference LCD_CS0 &#91;('IC1', '23'), ('JP2', '9'), ('U$1', '15')&#93; &#124; terminal difference LCD_CS1 &#91;('JP1', '4'), ('JP2', '1'), ('U$1', '16')&#93; &#124; terminal difference LCD_RS &#91;('IC1', '10'), ('U$1', '4')&#93; &#124; terminal difference MISO &#91;('IC1', '18'), ('IC1', '2'), ('IC2', '1'), ('IC3', '2'), ('JP1', '4'), ('JP2', '4'), ('JP3', '4'), ("R2'0", '2'), ('R8', '1'), ('SP1', 'P$2'), ('SW1', '2'), ('TM1', 'E'), ('U$1', '6')&#93; &#124; terminal difference MOSI &#91;('IC1', '17'), ('IC1', '5'), ('ISP0', '4'), ('JP2', '3'), ('R5', '1')&#93; &#124; terminal difference PC1 &#91;('IC1', '24'), ('JP2', '10')&#93; &#124; terminal difference PD3 &#91;('JP1', '5'), ('R1', '1'), ("R2'0", '1'), ('R5', '1')&#93; &#124; terminal difference RXD &#91;('IC2', '1'), ('IC3', '2'), ('ISP0', '1'), ('JP1', '2'), ('JP1', '4'), ("R2'0", '2'), ('R8', '1'), ('SP1', 'P$2'), ('SW1', '2'), ('TM1', 'E')&#93; &#124; terminal difference SCK &#91;('IC1', '19'), ('ISP0', '3'), ('JP2', '5'), ('U$1', '5')&#93; &#124; terminal difference SCL &#91;('IC1', '28'), ('IC3', '6'), ('JP2', '14'), ('R6', '1')&#93; &#124; terminal difference SDA &#91;('IC1', '2'), ('IC1', '27'), ('IC2', '1'), ('IC3', '2'), ('IC3', '5'), ('ISP0', '1'), ('JP1', '4'), ('JP2', '13'), ('JP3', '4'), ("R2'0", '2'), ('SP1', 'P$2'), ('SW1', '2'), ('TM1', 'E')&#93; &#124; terminal difference SPK &#91;('IC1', '2'), ('IC1', '26'), ('IC2', '1'), ('IC3', '2'), ('ISP0', '1'), ('JP1', '4'), ('JP2', '12'), ('JP3', '4'), ("R2'0", '2'), ('R8', '1'), ('SW1', '2'), ('TM1', 'E')&#93; &#124; terminal difference SWITCHES &#91;('IC1', '25'), ('JP1', '13'), ('JP2', '11'), ('R4', '2'), ('S1', '1')&#93; &#124; terminal difference TXD &#91;('JP1', '3'), ('JP3', '5')&#93; &#124; terminal difference Net-(IC3-X1) &#91;("IC2'0", '1'), ('Q1', '2'), ('R7', '2')&#93; &#124; terminal difference Net-(IC3-X2) &#91;('IC1', '2'), ('IC2', '1'), ('ISP0', '1'), ('JP1', '4'), ('JP3', '4'), ('Q1', '1'), ("R2'0", '2'), ('R8', '1'), ('SP1', 'P$2'), ('SW1', '2'), ('TM1', 'E')&#93; &#124; terminal difference Net-(LED1-C) &#91;('Q1', '1')&#93; &#124; terminal difference DB3 &#91;('R5', '2'), ('U$1', '10')&#93; &#124; terminal difference A &#91;('JP3', '1'), ("R2'0", '2'), ('U$1', '19')&#93; &#124; terminal difference Net-(S2-P) &#91;('R1', '2'), ('R4', '1'), ('S2', '1')&#93; &#124; terminal difference Net-(S3-P) &#91;('IC1', '5'), ('R1', '1'), ('R6', '2'), ('S3', '1')&#93; &#124; terminal difference Net-(U$1-VO) &#91;('TM1', 'S'), ('U$1', '3')&#93; &#124; terminal difference VEE &#91;('IC1', '2'), ('IC2', '1'), ('IC3', '2'), ('ISP0', '1'), ('JP1', '4'), ('JP3', '4'), ("R2'0", '2'), ('R8', '1'), ('SP1', 'P$2'), ('SW1', '2'), ('U$1', '18')&#93; &#124; unmapped nets &#91;'A', 'DB6', 'DB7', 'LCD_CS1', 'N$148', 'N$149', 'N$15', 'N$39', 'N$4', 'SCL', 'SDA', 'SPK', 'VEE'&#93; &#124; Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. &#124; Restore a matching editable source pair. IC2 and IC2'0 both connect +9V to VCC through different regulator packages. Verify population.

[Activity](#circuit-1) | [Pullups · I²C](#circuit-2) | [Realtime](#circuit-3) | [Microcontroller](#circuit-4) | [Contrast](#circuit-5) | [Lcd](#circuit-6) | [Linear regulator](#circuit-7) | [Linear regulator](#circuit-8) | [Capacitor](#circuit-9) | [Diode](#circuit-10) | [Rail bias](#circuit-11) | [Resistor](#circuit-12) | [Speaker](#circuit-13) | [Coin cell](#circuit-14) | [Crystal](#circuit-15) | [GPIO header](#circuit-16) | [UART header](#circuit-17) | [ISP header](#circuit-18) | [Barrel](#circuit-19) | [Switch](#circuit-20) | [+9V rail bypass](#circuit-21) | [VCC rail bypass](#circuit-22)

<a name="circuit-1"></a>
### Activity · LED1 · Red

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0069](../functional_block_indicator_activity/example/example_0069/README.md) | LED1 Red (unmatched) · R7 1K (unmatched) |

<a name="circuit-2"></a>
### Pullups · I²C · R8 · 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0013](../functional_block_communication_i2c_pullups/example/example_0013/README.md) | R8 2.2k (unmatched) · R9 2.2k (unmatched) |

<a name="circuit-3"></a>
### Realtime · IC3 · DS1307

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Realtime · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [realtime](../../navigation/functional_block/clock/realtime/README.md) / [ds1307](../../navigation/functional_block/clock/realtime/ds1307/README.md) / [example_0003](../functional_block_clock_realtime_ds1307/example/example_0003/README.md) | [IC3 DS1307](https://oom.lt/electronic_ic_clock_management_real_time_clock_calendar_dip_8_maxim_integrated_ds1307n_plus) |

<a name="circuit-4"></a>
### Microcontroller · IC1 · ATMEGA168-20P

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microcontroller · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega168](../../navigation/functional_block/controller/microcontroller/atmega168/README.md) / [example_0002](../functional_block_controller_microcontroller_atmega168/example/example_0002/README.md) | IC1 ATMEGA168-20P (unmatched) |

<a name="circuit-5"></a>
### Contrast · TM1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Contrast · TM1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [contrast](../../navigation/functional_block/display/contrast/README.md) / [example_0001](../functional_block_display_contrast/example/example_0001/README.md) | TM1 10K (unmatched) |

<a name="circuit-6"></a>
### Lcd · U$1 · TS12864A

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Lcd · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [lcd](../../navigation/functional_block/display/lcd/README.md) / [example_0001](../functional_block_display_lcd/example/example_0001/README.md) | U$1 TS12864A (unmatched) |

<a name="circuit-7"></a>
### Linear regulator · IC2'0 · 7805T

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Linear regulator · IC2'0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [lm7805](../../navigation/functional_block/power_supply/linear_regulator/lm7805/README.md) / [example_0002](../functional_block_power_supply_linear_regulator_lm7805/example/example_0002/README.md) | IC2'0 7805T (unmatched) |

<a name="circuit-8"></a>
### Linear regulator · IC2 · 78L05Z

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Linear regulator · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [lm78l05](../../navigation/functional_block/power_supply/linear_regulator/lm78l05/README.md) / [example_0001](../functional_block_power_supply_linear_regulator_lm78l05/example/example_0001/README.md) | IC2 78L05Z (unmatched) |

<a name="circuit-9"></a>
### Capacitor · C5 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Capacitor · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0094](../functional_block_analog_capacitor/example/example_0094/README.md) | C5 0.1uF (unmatched) |

<a name="circuit-10"></a>
### Diode · D1 · 1N4004

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0075](../functional_block_analog_diode/example/example_0075/README.md) | D1 1N4004 (unmatched) |

<a name="circuit-11"></a>
### Rail bias · 2 × 1K · 100 + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0153](../functional_block_analog_rail_bias/example/example_0153/README.md) | R2 100 (unmatched) |
| [B12 · Rail bias · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0154](../functional_block_analog_rail_bias/example/example_0154/README.md) | R10 10K (unmatched) |
| [B13 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0155](../functional_block_analog_rail_bias/example/example_0155/README.md) | R3 1K (unmatched) |
| [B14 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0156](../functional_block_analog_rail_bias/example/example_0156/README.md) | R6 1K (unmatched) |

<a name="circuit-12"></a>
### Resistor · 2 × 1K · 100 + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Resistor · R2'0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0105](../functional_block_analog_resistor/example/example_0105/README.md) | R2'0 100 (unmatched) |
| [B16 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0106](../functional_block_analog_resistor/example/example_0106/README.md) | R4 1K (unmatched) |
| [B17 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0107](../functional_block_analog_resistor/example/example_0107/README.md) | R5 1K (unmatched) |
| [B18 · Resistor · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0108](../functional_block_analog_resistor/example/example_0108/README.md) | R1 1k (unmatched) |

<a name="circuit-13"></a>
### Speaker · SP1 · SPEAKER/PS12

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Speaker · SP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [speaker](../../navigation/functional_block/audio/speaker/README.md) / [example_0001](../functional_block_audio_speaker/example/example_0001/README.md) | SP1 SPEAKER/PS12 (unmatched) |

<a name="circuit-14"></a>
### Coin cell · BAT0 · CR1220

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Coin cell · BAT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [example_0005](../functional_block_battery_coin_cell/example/example_0005/README.md) | BAT0 CR1220 (unmatched) |

<a name="circuit-15"></a>
### Crystal · Q1 · 32.768

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Crystal · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0020](../functional_block_clock_crystal/example/example_0020/README.md) | Q1 32.768 (unmatched) |

<a name="circuit-16"></a>
### GPIO header · 2 × 14 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B22 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0285](../functional_block_connector_header/example/example_0285/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 BRK1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B23 · GPIO header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0286](../functional_block_connector_header/example/example_0286/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP2 BRK2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |

<a name="circuit-17"></a>
### UART header · JP3 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B24 · UART header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0287](../functional_block_connector_header/example/example_0287/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP3 FTDI](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-18"></a>
### ISP header · ISP0 · 2 × 3 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B25 · ISP header · ISP0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0288](../functional_block_connector_header/example/example_0288/README.md)<br>ISP0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [isp](../../navigation/functional_block/connector/isp/README.md) / [header](../../navigation/functional_block/connector/isp/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/isp/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | ISP0 ISP (unmatched) |

<a name="circuit-19"></a>
### Barrel · J1 · 2.1MMJACK

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Barrel · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [barrel](../../navigation/functional_block/connector/power/barrel/README.md) / [example_0001](../functional_block_connector_power_barrel/example/example_0001/README.md) | J1 2.1MMJACK (unmatched) |

<a name="circuit-20"></a>
### Switch · 3 × 31-XX · OS102011MA1Q

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0099](../functional_block_input_switch/example/example_0099/README.md) | S1 31-XX (unmatched) |
| [B28 · Switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0100](../functional_block_input_switch/example/example_0100/README.md) | S2 31-XX (unmatched) |
| [B29 · Switch · S3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0101](../functional_block_input_switch/example/example_0101/README.md) | S3 31-XX (unmatched) |
| [B30 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0102](../functional_block_input_switch/example/example_0102/README.md) | SW1 OS102011MA1Q (unmatched) |

<a name="circuit-21"></a>
### +9V rail bypass · 0.1uF · 10uF/25V

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B31 · +9V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0261](../functional_block_power_supply_bypass/example/example_0261/README.md) | C1 0.1uF (unmatched) |
| [B34 · +9V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0264](../functional_block_power_supply_bypass/example/example_0264/README.md) | C2 10uF/25V (unmatched) |

<a name="circuit-22"></a>
### VCC rail bypass · 0.1uF · 100/6VuF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B32 · VCC rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0262](../functional_block_power_supply_bypass/example/example_0262/README.md) | C3 0.1uF (unmatched) |
| [B33 · VCC rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31474c&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0263](../functional_block_power_supply_bypass/example/example_0263/README.md) | C4 100/6VuF (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Binary originals. Export and copper disagree. Verify the two regulator sites. The LCD shares programming lines.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

34 blocks · 162 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

split or absent net GND at BAT0.- | split or absent net Net-(BAT0-+1) at BAT0.+2 | unexpected copper BAT0.+1 | split or absent net +9V at C1.1 | missing pad C2.+ | split or absent net +9V at C2.+ | missing pad C2.- | split or absent net GND at C2.- | missing pad C3.2 | split or absent net GND at C3.2 | missing pad C3.1 | split or absent net VCC at C3.1 | missing pad C4.- | split or absent net GND at C4.- | missing pad C4.+ | split or absent net VCC at C4.+ | split or absent net Net-(C5-Pad1) at C5.1 | split or absent net RST at C5.2 | split or absent net Net-(D1-PadA) at D1.A | split or absent net ALARM_SW at IC1.9 | split or absent net DB0 at IC1.14 | split or absent net DB1 at IC1.15 | split or absent net DB2 at IC1.16 | split or absent net DB4 at IC1.6 | split or absent net DB5 at IC1.11 | split or absent net DB6 at IC1.12 | split or absent net DB7 at IC1.13 | split or absent net GND at IC1.22 | split or absent net GND at IC1.8 | split or absent net LCD_CS0 at IC1.23 | split or absent net LCD_RS at IC1.10 | split or absent net MISO at IC1.18 | split or absent net MOSI at IC1.17 | split or absent net PC1 at IC1.24 | split or absent net SCK at IC1.19 | split or absent net SCL at IC1.28 | split or absent net SDA at IC1.27 | split or absent net SPK at IC1.26 | split or absent net SWITCHES at IC1.25 | split or absent net VCC at IC1.20 | split or absent net VCC at IC1.21 | split or absent net VCC at IC1.7 | split or absent net +9V at IC2.3 | split or absent net GND at IC2.2 | split or absent net +9V at IC2'0.1 | split or absent net GND at IC2'0.2 | split or absent net VCC at IC2'0.3 | split or absent net GND at IC3.4 | split or absent net Net-(BAT0-+1) at IC3.3 | split or absent net SCL at IC3.6 | split or absent net SDA at IC3.5 | split or absent net VCC at IC3.8 | split or absent net GND at ISP0.6 | split or absent net MOSI at ISP0.4 | split or absent net RST at ISP0.5 | split or absent net SCK at ISP0.3 | split or absent net VCC at ISP0.2 | missing pad J1.RING | split or absent net GND at J1.RING | missing pad J1.RING_SW | split or absent net GND at J1.RING_SW | missing pad J1.TIP | split or absent net Net-(D1-PadA) at J1.TIP | split or absent net GND at JP1.8 | split or absent net LCD_CS1 at JP1.4 | split or absent net PD3 at JP1.5 | split or absent net RST at JP1.1 | split or absent net RXD at JP1.2 | split or absent net TXD at JP1.3 | split or absent net VCC at JP1.7 | split or absent net GND at JP2.8 | split or absent net LCD_CS0 at JP2.9 | split or absent net MISO at JP2.4 | split or absent net MOSI at JP2.3 | split or absent net PC1 at JP2.10 | split or absent net SCK at JP2.5 | split or absent net SCL at JP2.14 | split or absent net SDA at JP2.13 | split or absent net SPK at JP2.12 | split or absent net SWITCHES at JP2.11 | split or absent net VCC at JP2.6 | split or absent net VCC at JP2.7 | split or absent net GND at JP3.1 | split or absent net Net-(C5-Pad1) at JP3.6 | split or absent net TXD at JP3.5 | unexpected copper JP3.2 | split or absent net VCC at LED1.A | split or absent net Net-(IC3-X1) at Q1.2 | split or absent net Net-(IC3-X2) at Q1.1 | split or absent net VCC at R2.1 | split or absent net A at R2'0.2 | split or absent net PD3 at R2'0.1 | split or absent net VCC at R3.2 | split or absent net Net-(S2-P) at R4.1 | split or absent net SWITCHES at R4.2 | split or absent net GND at R6.1 | split or absent net Net-(S3-P) at R6.2 | split or absent net ALARM_SW at R7.2 | split or absent net VCC at R8.2 | split or absent net VCC at R9.1 | split or absent net RST at R10.2 | split or absent net VCC at R10.1 | split or absent net GND at S1.2 | split or absent net SWITCHES at S1.1 | split or absent net Net-(S2-P) at S2.1 | split or absent net GND at S3.2 | split or absent net Net-(S3-P) at S3.1 | split or absent net GND at SP1.P$1 | split or absent net ALARM_SW at SW1.2 | split or absent net GND at SW1.1 | unexpected copper SW1.MT2 | split or absent net Net-(U$1-VO) at TM1.S | split or absent net A at U$1.19 | split or absent net DB0 at U$1.7 | split or absent net DB1 at U$1.8 | split or absent net DB2 at U$1.9 | split or absent net DB3 at U$1.10 | split or absent net DB4 at U$1.11 | split or absent net DB5 at U$1.12 | split or absent net DB6 at U$1.13 | split or absent net DB7 at U$1.14 | split or absent net GND at U$1.1 | split or absent net GND at U$1.20 | split or absent net LCD_CS0 at U$1.15 | split or absent net LCD_CS1 at U$1.16 | split or absent net LCD_RS at U$1.4 | split or absent net MISO at U$1.6 | split or absent net Net-(U$1-VO) at U$1.3 | split or absent net SCK at U$1.5 | split or absent net VCC at U$1.17 | split or absent net VCC at U$1.2 | split or absent net VEE at U$1.18 | terminal difference GND [('BAT0', '-'), ('C2', '-'), ('C3', '2'), ('C4', '-'), ('IC1', '22'), ('IC1', '8'), ('IC2', '2'), ("IC2'0", '2'), ('IC3', '4'), ('ISP0', '6'), ('J1', 'RING'), ('J1', 'RING_SW'), ('JP1', '8'), ('JP2', '8'), ('JP3', '1'), ('R6', '1'), ('S1', '1'), ('S1', '2'), ('S3', '2'), ('SP1', 'P$1'), ('SW1', '1'), ('U$1', '1'), ('U$1', '20')] | terminal difference Net-(BAT0-+1) [('BAT0', '+2'), ('IC3', '3')] | terminal difference +9V [('C1', '1'), ('C2', '+'), ('IC2', '3'), ("IC2'0", '1'), ('S2', '1')] | terminal difference VCC [('C3', '1'), ('C4', '+'), ('IC1', '2'), ('IC1', '20'), ('IC1', '21'), ('IC1', '7'), ("IC2'0", '3'), ('IC3', '2'), ('IC3', '8'), ('ISP0', '1'), ('ISP0', '2'), ('JP1', '4'), ('JP1', '7'), ('JP2', '6'), ('JP2', '7'), ('JP3', '4'), ('LED1', 'A'), ('R10', '1'), ('R2', '1'), ("R2'0", '2'), ('R3', '2'), ('R8', '1'), ('R8', '2'), ('R9', '1'), ('SP1', 'P$2'), ('SW1', '2'), ('TM1', 'E'), ('U$1', '17'), ('U$1', '2')] | terminal difference Net-(C5-Pad1) [('C5', '1'), ('JP3', '6')] | terminal difference RST [('C5', '2'), ('ISP0', '5'), ('JP1', '1'), ('R10', '2')] | terminal difference Net-(D1-PadA) [('D1', 'A'), ('J1', 'TIP')] | terminal difference ALARM_SW [('IC1', '9'), ('R7', '2'), ('SW1', '2')] | terminal difference DB0 [('IC1', '14'), ('U$1', '7')] | terminal difference DB1 [('IC1', '15'), ('IC1', '4'), ('U$1', '8')] | terminal difference DB2 [('IC1', '16'), ('JP1', '11'), ('U$1', '9')] | terminal difference DB4 [('IC1', '6'), ('U$1', '11')] | terminal difference DB5 [('IC1', '11'), ('JP2', '2'), ('U$1', '12')] | terminal difference DB6 [('IC1', '12'), ('R3', '2'), ('U$1', '13')] | terminal difference DB7 [('IC1', '13'), ('R3', '1'), ('U$1', '14')] | terminal difference LCD_CS0 [('IC1', '23'), ('JP2', '9'), ('U$1', '15')] | terminal difference LCD_CS1 [('JP1', '4'), ('JP2', '1'), ('U$1', '16')] | terminal difference LCD_RS [('IC1', '10'), ('U$1', '4')] | terminal difference MISO [('IC1', '18'), ('IC1', '2'), ('IC2', '1'), ('IC3', '2'), ('JP1', '4'), ('JP2', '4'), ('JP3', '4'), ("R2'0", '2'), ('R8', '1'), ('SP1', 'P$2'), ('SW1', '2'), ('TM1', 'E'), ('U$1', '6')] | terminal difference MOSI [('IC1', '17'), ('IC1', '5'), ('ISP0', '4'), ('JP2', '3'), ('R5', '1')] | terminal difference PC1 [('IC1', '24'), ('JP2', '10')] | terminal difference PD3 [('JP1', '5'), ('R1', '1'), ("R2'0", '1'), ('R5', '1')] | terminal difference RXD [('IC2', '1'), ('IC3', '2'), ('ISP0', '1'), ('JP1', '2'), ('JP1', '4'), ("R2'0", '2'), ('R8', '1'), ('SP1', 'P$2'), ('SW1', '2'), ('TM1', 'E')] | terminal difference SCK [('IC1', '19'), ('ISP0', '3'), ('JP2', '5'), ('U$1', '5')] | terminal difference SCL [('IC1', '28'), ('IC3', '6'), ('JP2', '14'), ('R6', '1')] | terminal difference SDA [('IC1', '2'), ('IC1', '27'), ('IC2', '1'), ('IC3', '2'), ('IC3', '5'), ('ISP0', '1'), ('JP1', '4'), ('JP2', '13'), ('JP3', '4'), ("R2'0", '2'), ('SP1', 'P$2'), ('SW1', '2'), ('TM1', 'E')] | terminal difference SPK [('IC1', '2'), ('IC1', '26'), ('IC2', '1'), ('IC3', '2'), ('ISP0', '1'), ('JP1', '4'), ('JP2', '12'), ('JP3', '4'), ("R2'0", '2'), ('R8', '1'), ('SW1', '2'), ('TM1', 'E')] | terminal difference SWITCHES [('IC1', '25'), ('JP1', '13'), ('JP2', '11'), ('R4', '2'), ('S1', '1')] | terminal difference TXD [('JP1', '3'), ('JP3', '5')] | terminal difference Net-(IC3-X1) [("IC2'0", '1'), ('Q1', '2'), ('R7', '2')] | terminal difference Net-(IC3-X2) [('IC1', '2'), ('IC2', '1'), ('ISP0', '1'), ('JP1', '4'), ('JP3', '4'), ('Q1', '1'), ("R2'0", '2'), ('R8', '1'), ('SP1', 'P$2'), ('SW1', '2'), ('TM1', 'E')] | terminal difference Net-(LED1-C) [('Q1', '1')] | terminal difference DB3 [('R5', '2'), ('U$1', '10')] | terminal difference A [('JP3', '1'), ("R2'0", '2'), ('U$1', '19')] | terminal difference Net-(S2-P) [('R1', '2'), ('R4', '1'), ('S2', '1')] | terminal difference Net-(S3-P) [('IC1', '5'), ('R1', '1'), ('R6', '2'), ('S3', '1')] | terminal difference Net-(U$1-VO) [('TM1', 'S'), ('U$1', '3')] | terminal difference VEE [('IC1', '2'), ('IC2', '1'), ('IC3', '2'), ('ISP0', '1'), ('JP1', '4'), ('JP3', '4'), ("R2'0", '2'), ('R8', '1'), ('SP1', 'P$2'), ('SW1', '2'), ('U$1', '18')] | unmapped nets ['A', 'DB6', 'DB7', 'LCD_CS1', 'N$148', 'N$149', 'N$15', 'N$39', 'N$4', 'SCL', 'SDA', 'SPK', 'VEE'] | Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | Restore a matching editable source pair. IC2 and IC2'0 both connect +9V to VCC through different regulator packages. Verify population.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B22) | LCD and serial | Export shows RXD, TXD, RST, DB0, DB4 to DB7, LCD_CS1 and LCD_RS with alarm and PD3. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B23) | LCD and buses | Export shows SDA and SCL at IC3. LCD shares MISO and SCK. R1 links MOSI to DB3. DB1, DB2 and LCD_CS0 also reach this row. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B24) | FTDI serial | Export shows RXD, TXD, ground and pin 6 coupled through C5 to reset. Pins 2 and 3 are open. |
| [ISP0](oomp_normalized/presentation/functional_blocks.html#B25) | AVR programming | SCK, MISO, MOSI and reset reach the AVR with supply and ground in the exported schematic. |
<!-- catalogue-blocks:end -->
