# Adafruit FONA SIM5320 3G Breakout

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

OOMP matched **31 of 48 eligible references (64.6%)**. Those matches cover 16 distinct catalogue entries. The matcher excluded 76 other references. The PCB contains 60 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C9, C11 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C7 | 2 | [`electronic_capacitor_1210_100_micro_farad`](https://oom.lt/electronic_capacitor_1210_100_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C6, C10 | 4 | [`electronic_capacitor_0805_33_pico_farad`](https://oom.lt/electronic_capacitor_0805_33_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C8 | 2 | [`electronic_capacitor_0805_10_pico_farad`](https://oom.lt/electronic_capacitor_0805_10_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CHRG0 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3, D4, D5, D6 | 4 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| DONE0, PWRSTAT0 | 2 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_18_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_18_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| NETSTAT0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q2 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4, R5 | 3 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R6 | 2 | [`electronic_resistor_0805_2000_ohm`](https://oom.lt/electronic_resistor_0805_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$33, U$34 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C14 | 33pF | RESPACK_4X0603 | Capacitor network requires a verified array identity and topology. |
| C15 | 10pF | RESPACK_4X0603 | Capacitor network requires a verified array identity and topology. |
| C16 | 33pF | RESPACK_4X0603 | Capacitor network requires a verified array identity and topology. |
| C17 | 10pF | RESPACK_4X0603 | Capacitor network requires a verified array identity and topology. |
| CN2 | JSTPH | JSTPH2 | Component family was inferred, but package size was not. |
| D1 | MMSZ5231BT1G | SOD-123 | Component family was inferred, but package size was not. |
| D2 | SMF05C | SOT363 | Component family was inferred, but package size was not. |
| IC1 | 74VHCT125PW | TSSOP14 | No supported OOMP component family could be inferred. |
| L2 | 33nH | _0805MP | The exact normalized component is not present in the OOMP parts directory. |
| SW1 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| U1 | SIM5320 | SIM5320 | No supported OOMP component family could be inferred. |
| U2 | MCP73831T-2ACI/OT | SOT23-5 | No supported OOMP component family could be inferred. |
| X1 | uFL | SMA_EDGELAUNCH_UFL | No supported OOMP component family could be inferred. |
| X2 | MicroB | 4UCONN_20329 | No supported OOMP component family could be inferred. |
| X3 | uFL | U.FL | No supported OOMP component family could be inferred. |
| X4 | 4UCONN_18510 | 4UCONN_18510 | No supported OOMP component family could be inferred. |
| X6 | SIM_LOCKAMPHENOL | C707_10M006_512_2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-FONA-SIMCOM-3G-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_fona_simcom_3_g_breakout_pcb_adafruit_fona_sim5320_3_g_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [cellular](../../navigation/board_pattern/interface/cellular/README.md) / [adafruit](../../navigation/board_pattern/interface/cellular/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit FONA SIM5320 3 G Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Battery](#battery-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Level translation](#level-translation-blocks) | [Power supply](#power-supply-blocks) | [Test](#test-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · SIM5320 modem](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [cellular](../../navigation/functional_block/communication/cellular/README.md) / [sim5320](../../navigation/functional_block/communication/cellular/sim5320/README.md) / [adafruit](../../navigation/functional_block/communication/cellular/sim5320/adafruit/README.md) / [adaf_6963e5](../../navigation/functional_block/communication/cellular/sim5320/adafruit/adaf_6963e5/README.md) | U1 SIM5320 (unmatched) · X6 SIM_LOCKAMPHENOL (unmatched) · D2 SMF05C (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_6963e5](../../navigation/functional_block/indicator/activity/adafruit/adaf_6963e5/README.md) | [DONE0 GREEN](https://oom.lt/electronic_led_0805_green) · [R2 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_6963e5_b3](../../navigation/functional_block/indicator/activity/adafruit/adaf_6963e5_b3/README.md) | [PWRSTAT0 GREEN](https://oom.lt/electronic_led_0805_green) · [R4 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_6963e5_b4](../../navigation/functional_block/indicator/activity/adafruit/adaf_6963e5_b4/README.md) | [CHRG0 ORANGE](https://oom.lt/electronic_led_0805) · [R1 470](https://oom.lt/electronic_resistor_0805_470_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_6963e5_b5](../../navigation/functional_block/indicator/activity/adafruit/adaf_6963e5_b5/README.md) | [NETSTAT0 RED](https://oom.lt/electronic_led_0805_red) · [R5 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_6963e5](../../navigation/functional_block/analog/capacitor/adafruit/adaf_6963e5/README.md) | C15 10pF (unmatched) |
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_6963e5_b7](../../navigation/functional_block/analog/capacitor/adafruit/adaf_6963e5_b7/README.md) | C17 10pF (unmatched) |
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_6963e5_b8](../../navigation/functional_block/analog/capacitor/adafruit/adaf_6963e5_b8/README.md) | [C8 10pF](https://oom.lt/electronic_capacitor_0805_10_pico_farad) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_6963e5_b9](../../navigation/functional_block/analog/capacitor/adafruit/adaf_6963e5_b9/README.md) | [C11 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_6963e5_b10](../../navigation/functional_block/analog/capacitor/adafruit/adaf_6963e5_b10/README.md) | [C9 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B11 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_6963e5_b11](../../navigation/functional_block/analog/capacitor/adafruit/adaf_6963e5_b11/README.md) | [C10 33pF](https://oom.lt/electronic_capacitor_0805_33_pico_farad) |
| [B12 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_6963e5_b12](../../navigation/functional_block/analog/capacitor/adafruit/adaf_6963e5_b12/README.md) | C14 33pF (unmatched) |
| [B13 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_6963e5_b13](../../navigation/functional_block/analog/capacitor/adafruit/adaf_6963e5_b13/README.md) | C16 33pF (unmatched) |
| [B14 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_6963e5_b14](../../navigation/functional_block/analog/capacitor/adafruit/adaf_6963e5_b14/README.md) | [C4 33pF](https://oom.lt/electronic_capacitor_0805_33_pico_farad) |
| [B15 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_6963e5](../../navigation/functional_block/analog/diode/adafruit/adaf_6963e5/README.md) | [D3 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B16 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_6963e5_b16](../../navigation/functional_block/analog/diode/adafruit/adaf_6963e5_b16/README.md) | [D4 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B17 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_6963e5_b17](../../navigation/functional_block/analog/diode/adafruit/adaf_6963e5_b17/README.md) | [D5 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B18 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_6963e5_b18](../../navigation/functional_block/analog/diode/adafruit/adaf_6963e5_b18/README.md) | [D6 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B19 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_6963e5_b19](../../navigation/functional_block/analog/diode/adafruit/adaf_6963e5_b19/README.md) | [D1 MMSZ5231BT1G](https://oom.lt/electronic_diode_zener_sod_123) (candidate) |
| [B20 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_6963e5](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_6963e5/README.md) | [R3 2K](https://oom.lt/electronic_resistor_0805_2000_ohm) |
| [B21 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_6963e5_b21](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_6963e5_b21/README.md) | [R6 2K](https://oom.lt/electronic_resistor_0805_2000_ohm) |
| [B22 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_6963e5](../../navigation/functional_block/analog/resistor/adafruit/adaf_6963e5/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B23 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [adafruit](../../navigation/functional_block/analog/transistor/adafruit/README.md) / [adaf_6963e5](../../navigation/functional_block/analog/transistor/adafruit/adaf_6963e5/README.md) | [Q2 bss138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Charger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [adafruit](../../navigation/functional_block/battery/charger/adafruit/README.md) / [adaf_6963e5](../../navigation/functional_block/battery/charger/adafruit/adaf_6963e5/README.md) | U2 MCP73831T-2ACI/OT (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_6963e5](../../navigation/functional_block/configuration/strap/adafruit/adaf_6963e5/README.md) | GPSBIAS0 SOLDERJUMPER (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Antenna](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [antenna](../../navigation/functional_block/connector/antenna/README.md) / [adafruit](../../navigation/functional_block/connector/antenna/adafruit/README.md) / [adaf_6963e5](../../navigation/functional_block/connector/antenna/adafruit/adaf_6963e5/README.md) | X1 uFL (unmatched) |
| [B27 · Antenna](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [antenna](../../navigation/functional_block/connector/antenna/README.md) / [adafruit](../../navigation/functional_block/connector/antenna/adafruit/README.md) / [adaf_6963e5_b27](../../navigation/functional_block/connector/antenna/adafruit/adaf_6963e5_b27/README.md) | X3 uFL (unmatched) |
| [B28 · Audio](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [adafruit](../../navigation/functional_block/connector/audio/adafruit/README.md) / [adaf_6963e5](../../navigation/functional_block/connector/audio/adafruit/adaf_6963e5/README.md) | X4 4UCONN_18510 (unmatched) |
| [B29 · Cellular control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_6963e5](../../navigation/functional_block/connector/header/adafruit/adaf_6963e5/README.md) | [JP1 HEADER-1X18](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_18_pin) |
| [B30 · Modem bus](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_6963e5_b30](../../navigation/functional_block/connector/header/adafruit/adaf_6963e5_b30/README.md) | [JP2 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B31 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_6963e5](../../navigation/functional_block/connector/jst/adafruit/adaf_6963e5/README.md) | CN2 JSTPH (unmatched) |
| [B32 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_6963e5](../../navigation/functional_block/connector/usb/adafruit/adaf_6963e5/README.md) | X2 MicroB (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B33 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_6963e5](../../navigation/functional_block/input/switch/adafruit/adaf_6963e5/README.md) | SW1 KMR2 (unmatched) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B34 · 74vhct125](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74vhct125](../../navigation/functional_block/level_translation/integrated/74vhct125/README.md) / [adafruit](../../navigation/functional_block/level_translation/integrated/74vhct125/adafruit/README.md) / [adaf_6963e5](../../navigation/functional_block/level_translation/integrated/74vhct125/adafruit/adaf_6963e5/README.md) | IC1 74VHCT125PW (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B35 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6963e5](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6963e5/README.md) | [C2 100uF](https://oom.lt/electronic_capacitor_1210_100_micro_farad) |
| [B36 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6963e5](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6963e5/README.md) | [C7 100uF](https://oom.lt/electronic_capacitor_1210_100_micro_farad) |
| [B37 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6963e5_b37](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6963e5_b37/README.md) | [C5 10pF](https://oom.lt/electronic_capacitor_0805_10_pico_farad) |
| [B38 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6963e5_b38](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6963e5_b38/README.md) | [C1 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B39 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6963e5_b39](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6963e5_b39/README.md) | [C3 33pF](https://oom.lt/electronic_capacitor_0805_33_pico_farad) |
| [B40 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6963e5_b39](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6963e5_b39/README.md) | [C6 33pF](https://oom.lt/electronic_capacitor_0805_33_pico_farad) |
| [B41 · Inductor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [inductor](../../navigation/functional_block/power_supply/inductor/README.md) / [adafruit](../../navigation/functional_block/power_supply/inductor/adafruit/README.md) / [adaf_6963e5](../../navigation/functional_block/power_supply/inductor/adafruit/adaf_6963e5/README.md) | [L2 33nH](https://oom.lt/electronic_inductor_0805_33_nano_henry) (candidate) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B42 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_6963e5](../../navigation/functional_block/test/contact/adafruit/adaf_6963e5/README.md) | TP1 TPTP11R (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

X2 connects DM and DP to U1. Q2 links UART_RTS to RTS_5V. Check the direct RESET_5V path before driving it.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

42 blocks · 254 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B29) | Cellular control | TXD, RI and status use IC1. RXD uses D4. RTS uses Q2. The microphone and speaker pairs reach U1. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B30) | Modem bus | I2C_SCL and I2C_SDA reach U1 directly. Check pull-ups and logic levels externally. |
<!-- catalogue-blocks:end -->
